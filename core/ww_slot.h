#ifndef WW_SLOT_H
#define WW_SLOT_H

#include <stddef.h>
#include <stdint.h>
#include <stdio.h>

#include "cvm.h"

#define WW_MAX_SLOTS 8

struct ww_slot {
    char name[32];
    CvmState *vm;
    int jit;
};

struct ww_slot *ww_slot_find(struct ww_slot *slots, int max, const char *name);
int ww_slot_load(struct ww_slot *slots, int max, const char *name, const uint8_t *data,
                 size_t len, char *err, size_t errlen);
int ww_slot_call(struct ww_slot *slots, int max, const char *name, const char *func, int argc,
                 uint64_t *args, int64_t *ret, char *err, size_t errlen);
int ww_slot_drop(struct ww_slot *slots, int max, const char *name);
void ww_slot_destroy_all(struct ww_slot *slots, int max);
int ww_slot_list(struct ww_slot *slots, int max, FILE *out);

#endif
