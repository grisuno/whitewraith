#ifndef _GNU_SOURCE
#define _GNU_SOURCE
#endif

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "cvm.h"
#ifdef CVM_JIT
#include "cvm_jit.h"
#endif
#include "ww_slot.h"

static struct ww_slot g_slots[WW_MAX_SLOTS];

static int hexval(int c)
{
    if (c >= '0' && c <= '9')
        return c - '0';
    if (c >= 'a' && c <= 'f')
        return c - 'a' + 10;
    if (c >= 'A' && c <= 'F')
        return c - 'A' + 10;
    return -1;
}

static uint8_t *hex_decode(const char *hex, size_t *out_len)
{
    size_t n = strlen(hex);
    uint8_t *buf;
    if (n & 1)
        return NULL;
    buf = malloc(n / 2 ? n / 2 : 1);
    if (!buf)
        return NULL;
    for (size_t i = 0; i < n / 2; i++) {
        int hi = hexval(hex[i * 2]), lo = hexval(hex[i * 2 + 1]);
        if (hi < 0 || lo < 0) {
            free(buf);
            return NULL;
        }
        buf[i] = (uint8_t)((hi << 4) | lo);
    }
    *out_len = n / 2;
    return buf;
}

static void cmd_load(char *args)
{
    char *name = strtok(args, " ");
    char *hex = strtok(NULL, " ");
    uint8_t *buf;
    size_t len = 0;
    char err[256] = "";
    if (!name || !hex) {
        printf("err load needs <slot> <hex>\n");
        return;
    }
    buf = hex_decode(hex, &len);
    if (!buf) {
        printf("err bad hex\n");
        return;
    }
    if (ww_slot_load(g_slots, WW_MAX_SLOTS, name, buf, len, err, sizeof(err)) != 0) {
        memset(buf, 0, len);
        free(buf);
        printf("err %s\n", err);
        return;
    }
    memset(buf, 0, len);
    free(buf);
    {
        struct ww_slot *s = ww_slot_find(g_slots, WW_MAX_SLOTS, name);
        const char *entry = "?";
        if (s && s->vm && s->vm->funcs && s->vm->string_pool &&
            s->vm->entry_func < s->vm->num_funcs &&
            s->vm->funcs[s->vm->entry_func].name_off < s->vm->string_pool_size)
            entry = s->vm->string_pool + s->vm->funcs[s->vm->entry_func].name_off;
        printf("ok load %s funcs=%zu entry=%s\n", name, s ? s->vm->num_funcs : 0, entry);
    }
}

static void cmd_call(char *args)
{
    char *name = strtok(args, " ");
    char *fn = strtok(NULL, " ");
    uint64_t vals[16];
    int nargs = 0;
    int64_t ret = 0;
    char err[256] = "";
    char *tok;
    if (!name || !fn) {
        printf("err call needs <slot> <func|entry|index> [args]\n");
        return;
    }
    while ((tok = strtok(NULL, " ")) && nargs < 16)
        vals[nargs++] = strtoull(tok, NULL, 0);
    if (ww_slot_call(g_slots, WW_MAX_SLOTS, name, fn, nargs, vals, &ret, err, sizeof(err)) != 0) {
        printf("err %s\n", err);
        return;
    }
    printf("ok call %s %s ret=%lld\n", name, fn, (long long)ret);
}

static void cmd_jit(char *args)
{
    char *name = strtok(args, " ");
    char *on = strtok(NULL, " ");
    struct ww_slot *s = name ? ww_slot_find(g_slots, WW_MAX_SLOTS, name) : NULL;
    if (!s || !on) {
        printf("err jit needs <slot> on|off\n");
        return;
    }
    s->jit = !strcmp(on, "on");
#ifdef CVM_JIT
    if (s->jit && !s->vm->jit)
        s->vm->jit = cvm_jit_create();
#endif
    printf("ok jit %d\n", s->jit);
}

int main(void)
{
    char *line = NULL;
    size_t cap = 0;
    ssize_t n;
    setvbuf(stdout, NULL, _IOLBF, 0);
    printf("ok host ready\n");
    while ((n = getline(&line, &cap, stdin)) > 0) {
        char *cmd, *rest;
        while (n && (line[n - 1] == '\n' || line[n - 1] == '\r'))
            line[--n] = 0;
        cmd = strtok(line, " ");
        if (!cmd)
            continue;
        rest = cmd + strlen(cmd) + 1;
        if (rest > line + n)
            rest = line + n;
        while (*rest == ' ')
            rest++;
        if (!strcmp(cmd, "load"))
            cmd_load(rest);
        else if (!strcmp(cmd, "call"))
            cmd_call(rest);
        else if (!strcmp(cmd, "list"))
            ww_slot_list(g_slots, WW_MAX_SLOTS, stdout), printf("ok list\n");
        else if (!strcmp(cmd, "drop")) {
            char *a = strtok(rest, " ");
            printf(a && ww_slot_drop(g_slots, WW_MAX_SLOTS, a) == 0 ? "ok drop\n" : "err no such slot\n");
        } else if (!strcmp(cmd, "jit"))
            cmd_jit(rest);
        else if (!strcmp(cmd, "exit")) {
            printf("ok bye\n");
            break;
        } else
            printf("err unknown command\n");
    }
    ww_slot_destroy_all(g_slots, WW_MAX_SLOTS);
    free(line);
    return 0;
}
