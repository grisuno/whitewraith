#ifndef _GNU_SOURCE
#define _GNU_SOURCE
#endif

#include "ww_slot.h"

#ifdef CVM_JIT
#include "cvm_jit.h"
#endif

#include <stdlib.h>
#include <string.h>

static const char *func_name(CvmState *vm, uint32_t idx)
{
    uint32_t off;
    if (idx >= vm->num_funcs)
        return "?";
    off = vm->funcs[idx].name_off;
    if (!vm->string_pool || off >= vm->string_pool_size)
        return "?";
    return vm->string_pool + off;
}

static int resolve_func(CvmState *vm, const char *name, uint32_t *out)
{
    char *end = NULL;
    long n;
    if (!strcmp(name, "entry")) {
        *out = vm->entry_func;
        return 1;
    }
    n = strtol(name, &end, 10);
    if (end && *end == 0 && n >= 0) {
        *out = (uint32_t)n;
        return 1;
    }
    for (uint32_t i = 0; i < vm->num_funcs; i++)
        if (!strcmp(func_name(vm, i), name)) {
            *out = i;
            return 1;
        }
    return 0;
}

static uint64_t data_r64(CvmState *vm, size_t off)
{
    uint64_t v = 0;
    if (off + 8 <= vm->globals_size)
        memcpy(&v, vm->globals + off, 8);
    return v;
}

static void data_w64(CvmState *vm, size_t off, uint64_t v)
{
    if (off + 8 <= vm->globals_size)
        memcpy(vm->globals + off, &v, 8);
}

static void ensure_guest_stack(CvmState *vm)
{
    uint64_t stack_base = data_r64(vm, CVM_DATA_STACK_BASE);
    if (stack_base < CVM_MODULE_HEADER_SIZE)
        stack_base = CVM_DATA_STACK_BASE;
    if (vm->globals_size >= stack_base + 8) {
        uint64_t stack_size = data_r64(vm, CVM_DATA_STACK_SIZE);
        if (stack_size > 0 && stack_size <= vm->globals_size - stack_base) {
            uint64_t rsp = data_r64(vm, CVM_DATA_RSP);
            uint64_t top = (uint64_t)(uintptr_t)(vm->globals + stack_base) + stack_size;
            if (rsp == 0 || rsp > top || rsp + 8 < top - stack_size) {
                rsp = top - 8;
                *(uint64_t *)(uintptr_t)(top - 8) = 0;
                data_w64(vm, CVM_DATA_RSP, rsp);
                data_w64(vm, CVM_DATA_RBP, rsp);
                data_w64(vm, CVM_DATA_ARGC, 0);
                data_w64(vm, CVM_DATA_ARGV, 0);
            }
        }
    }
}

static void reset_frames(CvmState *vm)
{
    while (vm->frame_count) {
        vm->frame_count--;
        free(vm->frames[vm->frame_count].slots);
        vm->frames[vm->frame_count].slots = NULL;
    }
}

static int call_func(CvmState *vm, uint32_t idx, int argc, uint64_t *args, int64_t *ret)
{
    CvmFrame *f;
    size_t cap;
    int rc = CVM_OK;

    if (idx >= vm->num_funcs)
        return CVM_ERR_BAD_FUNC;
    reset_frames(vm);
    ensure_guest_stack(vm);
    vm->sp = 0;
    if (vm->frame_count >= vm->max_frames)
        return CVM_ERR_FRAME_OVER;
    cap = vm->funcs[idx].num_locals > 16 ? vm->funcs[idx].num_locals : 16;
    f = &vm->frames[vm->frame_count];
    f->slots = calloc(cap, sizeof(uint64_t));
    if (!f->slots)
        return CVM_ERR_HEAP_OVER;
    f->capacity = cap;
    f->return_ip = 0;
    f->func_idx = idx;
    vm->frame_count++;
    for (int i = 0; i < argc && (size_t)i < cap; i++)
        f->slots[i] = args[i];
    vm->ip = vm->funcs[idx].code_off;
    vm->running = 1;
    vm->exit_code = 0;
    while (vm->running) {
        rc = cvm_step(vm);
        if (rc)
            break;
    }
    *ret = vm->exit_code;
    reset_frames(vm);
    return rc;
}

struct ww_slot *ww_slot_find(struct ww_slot *slots, int max, const char *name)
{
    for (int i = 0; i < max; i++)
        if (slots[i].vm && strcmp(slots[i].name, name) == 0)
            return &slots[i];
    return NULL;
}

static struct ww_slot *free_slot(struct ww_slot *slots, int max)
{
    for (int i = 0; i < max; i++)
        if (!slots[i].vm)
            return &slots[i];
    return NULL;
}

int ww_slot_load(struct ww_slot *slots, int max, const char *name, const uint8_t *data,
                 size_t len, char *err, size_t errlen)
{
    struct ww_slot *s = ww_slot_find(slots, max, name);
    int rc;
    if (!s)
        s = free_slot(slots, max);
    if (!s) {
        snprintf(err, errlen, "no free slot");
        return -1;
    }
    if (!s->vm) {
        CvmConfig cfg = cvm_config_default();
        s->vm = cvm_create(&cfg);
        if (!s->vm) {
            snprintf(err, errlen, "cvm_create failed");
            return -1;
        }
        snprintf(s->name, sizeof(s->name), "%s", name);
    }
    rc = cvm_load_module(s->vm, data, len);
    if (rc != CVM_OK) {
        snprintf(err, errlen, "load rc=%d (%s)", rc, cvm_strerror(rc));
        return -1;
    }
    return 0;
}

int ww_slot_call(struct ww_slot *slots, int max, const char *name, const char *func, int argc,
                 uint64_t *args, int64_t *ret, char *err, size_t errlen)
{
    struct ww_slot *s = ww_slot_find(slots, max, name);
    uint32_t idx;
    if (!s) {
        snprintf(err, errlen, "no such slot %s", name);
        return -1;
    }
    if (!resolve_func(s->vm, func, &idx)) {
        snprintf(err, errlen, "unknown function %s", func);
        return -1;
    }
    if (idx == s->vm->entry_func) {
        char *argv[64];
        int nargs = 0;
        int rc;
        for (int i = 0; i < argc && nargs < 63; i++)
            argv[nargs++] = (char *)(uintptr_t)args[i];
        argv[nargs] = NULL;
        rc = cvm_set_args(s->vm, nargs, argv);
        if (rc != CVM_OK) {
            snprintf(err, errlen, "args rc=%d", rc);
            return -1;
        }
        s->vm->entry_func = idx;
        if (s->jit)
            rc = cvm_jit_run(s->vm);
        else
            rc = cvm_run(s->vm);
        *ret = s->vm->exit_code;
        if (rc != CVM_OK) {
            snprintf(err, errlen, "call rc=%d (%s)", rc, cvm_strerror(rc));
            return -1;
        }
        return 0;
    }
    {
        int rc = call_func(s->vm, idx, argc, args, ret);
        if (rc != CVM_OK) {
            snprintf(err, errlen, "call rc=%d (%s)", rc, cvm_strerror(rc));
            return -1;
        }
    }
    return 0;
}

int ww_slot_drop(struct ww_slot *slots, int max, const char *name)
{
    struct ww_slot *s = ww_slot_find(slots, max, name);
    if (!s)
        return -1;
    cvm_destroy(s->vm);
    memset(s, 0, sizeof(*s));
    return 0;
}

void ww_slot_destroy_all(struct ww_slot *slots, int max)
{
    for (int i = 0; i < max; i++)
        if (slots[i].vm) {
            cvm_destroy(slots[i].vm);
            memset(&slots[i], 0, sizeof(slots[i]));
        }
}

int ww_slot_list(struct ww_slot *slots, int max, FILE *out)
{
    int count = 0;
    for (int i = 0; i < max; i++) {
        if (!slots[i].vm)
            continue;
        count++;
        fprintf(out, "slot %s jit=%d funcs=%zu entry=%s\n", slots[i].name, slots[i].jit,
                slots[i].vm->num_funcs, func_name(slots[i].vm, slots[i].vm->entry_func));
        for (uint32_t k = 0; k < slots[i].vm->num_funcs; k++)
            fprintf(out, "  func %u %s argc=%u locals=%u\n", k, func_name(slots[i].vm, k),
                    slots[i].vm->funcs[k].argc, slots[i].vm->funcs[k].num_locals);
    }
    return count;
}
