# core: ww_beacon

*Community 0 | 10 files | cohesion 0.86*

## Definition

This community groups 10 file(s) rooted at `core` with dominant language c (cohesion 0.86). Central symbols: `MAX_COMMANDS`, `WW_CRYPTO_H`, `WW_HTTP_H`, `WW_IO_H`, `WW_MAX_C2`, `WW_MAX_SETTINGS`, `WW_OUT_MAX`, `WW_PIPELINE_H`. Core file: `core/ww_beacon.c` (27 symbols).

## Files

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `core/ww_beacon.c` | c | utility | 27 | no |
| `core/ww_crypto.c` | c | utility | 14 | no |
| `core/ww_crypto.h` | h | utility | 11 | no |
| `core/ww_http.c` | c | presentation | 7 | no |
| `core/ww_http.h` | h | presentation | 3 | no |
| `core/ww_io.c` | c | utility | 5 | no |
| `core/ww_io.h` | h | utility | 5 | no |
| `core/ww_pipeline.c` | c | utility | 6 | no |
| `core/ww_pipeline.h` | h | utility | 4 | no |
| `tools/ww_mock_c2.c` | c | testing | 6 | no |

## Key Symbols

- `_GNU_SOURCE` (macro, `core/ww_beacon.c:12`) `#define _GNU_SOURCE`
- `WW_MAX_C2` (macro, `core/ww_beacon.c:41`) `#define WW_MAX_C2`
- `WW_MAX_SETTINGS` (macro, `core/ww_beacon.c:42`) `#define WW_MAX_SETTINGS`
- `WW_OUT_MAX` (macro, `core/ww_beacon.c:43`) `#define WW_OUT_MAX`
- `c2_entry` (struct, `core/ww_beacon.c:45`)
- `ww_settings` (struct, `core/ww_beacon.c:49`)
- `on_signal` (function, `core/ww_beacon.c:77`) `static void on_signal(int sig)`
- `now_ms` (function, `core/ww_beacon.c:83`) `static unsigned long long now_ms(void)`
- `sleep_jitter` (function, `core/ww_beacon.c:90`) `static void sleep_jitter(void)`
- `xor_apply` (function, `core/ww_beacon.c:103`) `static void xor_apply(uint8_t *buf, size_t len)`
- `c2_poll` (function, `core/ww_beacon.c:110`) `static int c2_poll(char **cmd_out)`
- `local_ips` (function, `core/ww_beacon.c:150`) `static char *local_ips(void)`
- `c2_report` (function, `core/ww_beacon.c:178`) `static int c2_report(const char *command, const char *output, const char *status`
- `outbuf` (struct, `core/ww_beacon.c:241`)
- `out_printf` (function, `core/ww_beacon.c:247`) `static void out_printf(struct outbuf *o, const char *fmt, ...)`
- `compile_source` (function, `core/ww_beacon.c:266`) `static int compile_source(const uint8_t *src, size_t len, uint8_t **cvm_out, siz`
- `op_execute` (function, `core/ww_beacon.c:281`) `static int op_execute(const uint8_t *src, size_t len, struct outbuf *o)`
- `op_load` (function, `core/ww_beacon.c:309`) `static int op_load(const char *slot, const uint8_t *src, size_t len, struct outb`
- `capture_output` (function, `core/ww_beacon.c:330`) `static void capture_output(FILE *cap, struct outbuf *o)`
- `op_bof` (function, `core/ww_beacon.c:344`) `static int op_bof(const uint8_t *data, size_t len, struct outbuf *o)`
- `op_elf` (function, `core/ww_beacon.c:396`) `static int op_elf(const uint8_t *data, size_t len, struct outbuf *o)`
- `setting_get` (function, `core/ww_beacon.c:438`) `static const char *setting_get(const char *key)`
- `setting_set` (function, `core/ww_beacon.c:446`) `static void setting_set(const char *key, const char *value)`
- `c2_add` (function, `core/ww_beacon.c:460`) `static int c2_add(const char *url)`
- `dispatch` (function, `core/ww_beacon.c:469`) `static int dispatch(const char *cmd, struct outbuf *o)`
- `usage` (function, `core/ww_beacon.c:651`) `static void usage(const char *argv0)`
- `main` (function, `core/ww_beacon.c:660`) `int main(int argc, char **argv)`
- `_GNU_SOURCE` (macro, `core/ww_crypto.c:2`) `#define _GNU_SOURCE`
- `hexval` (function, `core/ww_crypto.c:17`) `static int hexval(int c)`
- `ww_hex_decode` (function, `core/ww_crypto.c:28`) `uint8_t *ww_hex_decode(const char *hex, size_t *out_len)`

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 12
- Cross-boundary resolved imports (EXTRACTED): 2

## Connections

- [EXTRACTED] depends_on community 0 <-> 2 (strength 0.9): Extracted import edge crosses communities: core/ww_beacon.c imports core/ww_loader.h.
- [EXTRACTED] depends_on community 0 <-> 4 (strength 0.9): Extracted import edge crosses communities: core/ww_beacon.c imports core/ww_slot.h.
- [INFERRED] shares_context community 0 <-> 3 (strength 0.5): Inferred shared context (layer utility) with no import path between community 0 (core: ww_beacon) and community 3 (ww: cli).
- [INFERRED] shares_context community 0 <-> 5 (strength 0.5): Inferred shared context (layer utility) with no import path between community 0 (core: ww_beacon) and community 5 (ww: hostctl).
- [INFERRED] shares_context community 0 <-> 6 (strength 0.5): Inferred shared context (layer utility) with no import path between community 0 (core: ww_beacon) and community 6 (orphans).
- [INFERRED] bridges community 0 <-> 2 (strength 0.4): Inferred cross-community bridge: core/ww_crypto.c reaches core/ww_lzss.c in 6 hops.
- [INFERRED] bridges community 0 <-> 2 (strength 0.4): Inferred cross-community bridge: core/ww_crypto.c reaches core/ww_tasking.c in 6 hops.

## Risks

- [dataflow DEAD_STORE] `core/ww_pipeline.c:60` `run_ld` `k`: `k` assigned at line 60 but never read afterwards.
- [dataflow UNCHECKED_ALLOC] `tools/ww_mock_c2.c:132` `main` `srv`: Result of allocator stored in `srv` is never checked against NULL.
- [dataflow UNCHECKED_ALLOC] `tools/ww_mock_c2.c:171` `main` `b64`: Result of allocator stored in `b64` is never checked against NULL.

## Open Questions

- Why do 10 file(s) lack file-level docs (e.g. `core/ww_beacon.c`)? What purpose do they serve?
- What would break if the most connected file in core: ww_beacon changed?
- Should core: ww_beacon be split, given cohesion 0.86?

## Sources

- `core/ww_beacon.c`
- `core/ww_crypto.c`
- `core/ww_crypto.h`
- `core/ww_http.c`
- `core/ww_http.h`
- `core/ww_io.c`
- `core/ww_io.h`
- `core/ww_pipeline.c`
- `core/ww_pipeline.h`
- `tools/ww_mock_c2.c`
