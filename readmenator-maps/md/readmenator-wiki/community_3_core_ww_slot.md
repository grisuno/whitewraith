# core: ww_slot

*Community 3 | 3 files | cohesion 0.67*

## Definition

This community groups 3 file(s) rooted at `core` with dominant language c (cohesion 0.67). Central symbols: `WW_MAX_SLOTS`, `WW_SLOT_H`, `_GNU_SOURCE`, `call_func`, `cmd_call`, `cmd_jit`, `cmd_load`, `data_r64`. Core file: `core/ww_slot.c` (15 symbols).

## Files

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `core/ww_host.c` | c | utility | 7 | no |
| `core/ww_slot.c` | c | utility | 15 | no |
| `core/ww_slot.h` | h | utility | 9 | no |

## Key Symbols

- `_GNU_SOURCE` (macro, `core/ww_host.c:2`) `#define _GNU_SOURCE`
- `hexval` (function, `core/ww_host.c:18`) `static int hexval(int c)`
- `hex_decode` (function, `core/ww_host.c:29`) `static uint8_t *hex_decode(const char *hex, size_t *out_len)`
- `cmd_load` (function, `core/ww_host.c:50`) `static void cmd_load(char *args)`
- `cmd_call` (function, `core/ww_host.c:81`) `static void cmd_call(char *args)`
- `cmd_jit` (function, `core/ww_host.c:103`) `static void cmd_jit(char *args)`
- `main` (function, `core/ww_host.c:120`) `int main(void)`
- `_GNU_SOURCE` (macro, `core/ww_slot.c:2`) `#define _GNU_SOURCE`
- `func_name` (function, `core/ww_slot.c:14`) `static const char *func_name(CvmState *vm, uint32_t idx)`
- `resolve_func` (function, `core/ww_slot.c:25`) `static int resolve_func(CvmState *vm, const char *name, uint32_t *out)`
- `data_r64` (function, `core/ww_slot.c:46`) `static uint64_t data_r64(CvmState *vm, size_t off)`
- `data_w64` (function, `core/ww_slot.c:54`) `static void data_w64(CvmState *vm, size_t off, uint64_t v)`
- `ensure_guest_stack` (function, `core/ww_slot.c:60`) `static void ensure_guest_stack(CvmState *vm)`
- `reset_frames` (function, `core/ww_slot.c:82`) `static void reset_frames(CvmState *vm)`
- `call_func` (function, `core/ww_slot.c:91`) `static int call_func(CvmState *vm, uint32_t idx, int argc, uint64_t *args, int64`
- `ww_slot_find` (function, `core/ww_slot.c:128`) `struct ww_slot *ww_slot_find(struct ww_slot *slots, int max, const char *name)`
- `free_slot` (function, `core/ww_slot.c:136`) `static struct ww_slot *free_slot(struct ww_slot *slots, int max)`
- `ww_slot_load` (function, `core/ww_slot.c:144`) `int ww_slot_load(struct ww_slot *slots, int max, const char *name, const uint8_t`
- `ww_slot_call` (function, `core/ww_slot.c:172`) `int ww_slot_call(struct ww_slot *slots, int max, const char *name, const char *f`
- `ww_slot_drop` (function, `core/ww_slot.c:219`) `int ww_slot_drop(struct ww_slot *slots, int max, const char *name)`
- `ww_slot_destroy_all` (function, `core/ww_slot.c:229`) `void ww_slot_destroy_all(struct ww_slot *slots, int max)`
- `ww_slot_list` (function, `core/ww_slot.c:238`) `int ww_slot_list(struct ww_slot *slots, int max, FILE *out)`
- `WW_SLOT_H` (macro, `core/ww_slot.h:2`) `#define WW_SLOT_H`
- `WW_MAX_SLOTS` (macro, `core/ww_slot.h:10`) `#define WW_MAX_SLOTS`
- `ww_slot` (struct, `core/ww_slot.h:12`)
- `ww_slot_find` (function, `core/ww_slot.h:18`) `struct ww_slot *ww_slot_find(struct ww_slot *slots, int max, const char *name);`
- `ww_slot_load` (function, `core/ww_slot.h:19`) `int ww_slot_load(struct ww_slot *slots, int max, const char *name, const uint8_t`
- `ww_slot_call` (function, `core/ww_slot.h:21`) `int ww_slot_call(struct ww_slot *slots, int max, const char *name, const char *f`
- `ww_slot_drop` (function, `core/ww_slot.h:23`) `int ww_slot_drop(struct ww_slot *slots, int max, const char *name);`
- `ww_slot_destroy_all` (function, `core/ww_slot.h:24`) `void ww_slot_destroy_all(struct ww_slot *slots, int max);`

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 2
- Cross-boundary resolved imports (EXTRACTED): 1

## Connections

- [EXTRACTED] depends_on community 0 <-> 3 (strength 0.9): Extracted import edge crosses communities: core/ww_beacon.c imports core/ww_slot.h.
- [INFERRED] shares_context community 3 <-> 4 (strength 0.5): Inferred shared context (layer utility) with no import path between community 3 (core: ww_slot) and community 4 (ww: cli).
- [INFERRED] shares_context community 3 <-> 5 (strength 0.5): Inferred shared context (layer utility) with no import path between community 3 (core: ww_slot) and community 5 (ww: hostctl).
- [INFERRED] shares_context community 3 <-> 6 (strength 0.5): Inferred shared context (layer utility) with no import path between community 3 (core: ww_slot) and community 6 (orphans).
- [INFERRED] bridges community 3 <-> 1 (strength 0.4): Inferred cross-community bridge: core/ww_host.c reaches core/ww_lzss.c in 6 hops.

## Risks

- No scoped security, taint, cycle, or layer risks.

## Open Questions

- Why do 3 file(s) lack file-level docs (e.g. `core/ww_host.c`)? What purpose do they serve?
- What would break if the most connected file in core: ww_slot changed?
- Should core: ww_slot be split, given cohesion 0.67?

## Sources

- `core/ww_host.c`
- `core/ww_slot.c`
- `core/ww_slot.h`
