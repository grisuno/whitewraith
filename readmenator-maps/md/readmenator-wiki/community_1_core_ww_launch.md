# core: ww_launch

*Community 1 | 7 files | cohesion 0.88*

## Definition

This community groups 7 file(s) rooted at `core` with dominant language c (cohesion 0.88). Central symbols: `CANARY_MAX`, `CANARY_PREFIX`, `EI`, `EJ`, `ELF_FAIL`, `F`, `GATE_MAX_ROUNDS`, `GATE_SAMPLES`. Core file: `core/ww_launch.c` (46 symbols).

## Files

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `core/ww_launch.c` | c | utility | 46 | no |
| `core/ww_loader.c` | c | utility | 18 | no |
| `core/ww_loader.h` | h | utility | 9 | no |
| `core/ww_lzss.c` | c | utility | 13 | no |
| `core/ww_lzss.h` | h | utility | 4 | no |
| `core/ww_tasking.c` | c | utility | 4 | no |
| `core/ww_tasking.h` | h | utility | 6 | no |

## Key Symbols

- `_GNU_SOURCE` (macro, `core/ww_launch.c:2`) `#define _GNU_SOURCE`
- `MAX_SEEN` (macro, `core/ww_launch.c:27`) `#define MAX_SEEN`
- `SAMPLE_SLEEP_US` (macro, `core/ww_launch.c:28`) `#define SAMPLE_SLEEP_US`
- `GATE_SAMPLES` (macro, `core/ww_launch.c:29`) `#define GATE_SAMPLES`
- `GATE_MAX_ROUNDS` (macro, `core/ww_launch.c:30`) `#define GATE_MAX_ROUNDS`
- `SAMPLE_BYTE_CAP` (macro, `core/ww_launch.c:31`) `#define SAMPLE_BYTE_CAP`
- `SCAN_WINDOW` (macro, `core/ww_launch.c:32`) `#define SCAN_WINDOW`
- `SCAN_WINDOWS` (macro, `core/ww_launch.c:33`) `#define SCAN_WINDOWS`
- `SCAN_TRIES` (macro, `core/ww_launch.c:34`) `#define SCAN_TRIES`
- `CANARY_PREFIX` (macro, `core/ww_launch.c:35`) `#define CANARY_PREFIX`
- `CANARY_MAX` (macro, `core/ww_launch.c:36`) `#define CANARY_MAX`
- `ww_execveat` (function, `core/ww_launch.c:39`) `static int ww_execveat(int dirfd, const char *path, char *const argv[], char *co` - if defined(__GLIBC__) && (__GLIBC__ < 2 \|\| (__GLIBC__ == 2 && __GLIBC_MINOR__ < 34))
- `ww_execveat` (macro, `core/ww_launch.c:45`) `#define ww_execveat`
- `opts` (struct, `core/ww_launch.c:48`)
- `now_ns` (function, `core/ww_launch.c:71`) `static uint64_t now_ns(void)`
- `ev` (function, `core/ww_launch.c:78`) `static void ev(const char *fmt, ...)`
- `jesc` (function, `core/ww_launch.c:92`) `static const char *jesc(const char *s)`
- `die` (function, `core/ww_launch.c:139`) `static void die(const char *msg)`
- `memfd_new` (function, `core/ww_launch.c:145`) `static int memfd_new(const char *name)`
- `write_all` (function, `core/ww_launch.c:153`) `static void write_all(int fd, const void *buf, size_t len)`
- `read_fd_all` (function, `core/ww_launch.c:168`) `static uint8_t *read_fd_all(int fd, size_t *out_len)`
- `read_file` (function, `core/ww_launch.c:201`) `static uint8_t *read_file(const char *path, size_t *out_len)`
- `load_key` (function, `core/ww_launch.c:212`) `static int load_key(const char *path, uint8_t key[32])`
- `canary_contract_ok` (function, `core/ww_launch.c:256`) `static int canary_contract_ok(const char *t)`
- `find_canary` (function, `core/ww_launch.c:274`) `static void find_canary(const uint8_t *src, size_t len)`
- `wait_child` (function, `core/ww_launch.c:302`) `static int wait_child(pid_t pid, int *status)`
- `run_tool` (function, `core/ww_launch.c:313`) `static int run_tool(char *const argv[], int stdout_fd, const char *stage)`
- `backed_kind` (function, `core/ww_launch.c:334`) `static const char *backed_kind(const char *path)`
- `seen` (struct, `core/ww_launch.c:343`)
- `seen_region` (function, `core/ww_launch.c:351`) `static int seen_region(struct seen *s, int *n, uintptr_t addr, const char *perms`

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 7
- Cross-boundary resolved imports (EXTRACTED): 1

## Connections

- [EXTRACTED] depends_on community 0 <-> 1 (strength 0.9): Extracted import edge crosses communities: core/ww_beacon.c imports core/ww_loader.h.
- [INFERRED] shares_context community 1 <-> 3 (strength 0.5): Inferred shared context (layer utility) with no import path between community 1 (core: ww_launch) and community 3 (ww: cli).
- [INFERRED] shares_context community 1 <-> 6 (strength 0.5): Inferred shared context (layer utility) with no import path between community 1 (core: ww_launch) and community 6 (orphans).
- [INFERRED] bridges community 0 <-> 1 (strength 0.4): Inferred cross-community bridge: core/ww_crypto.c reaches core/ww_lzss.c in 6 hops.
- [INFERRED] bridges community 0 <-> 1 (strength 0.4): Inferred cross-community bridge: core/ww_crypto.c reaches core/ww_tasking.c in 6 hops.
- [INFERRED] bridges community 4 <-> 1 (strength 0.4): Inferred cross-community bridge: core/ww_host.c reaches core/ww_lzss.c in 6 hops.
- [INFERRED] bridges community 4 <-> 1 (strength 0.4): Inferred cross-community bridge: core/ww_host.c reaches core/ww_tasking.c in 6 hops.
- [INFERRED] bridges community 0 <-> 1 (strength 0.4): Inferred cross-community bridge: core/ww_http.c reaches core/ww_lzss.c in 6 hops.

## Risks

- [dataflow UNCHECKED_ALLOC] `core/ww_launch.c:641` `run_bof` `tmp`: Result of allocator stored in `tmp` is never checked against NULL.
- [dataflow DEAD_STORE] `core/ww_loader.c:472` `ww_elf_load` `w`: `w` assigned at line 472 but never read afterwards.
- [dataflow UNCHECKED_ALLOC] `core/ww_loader.c:385` `ww_elf_load` `base`: Result of allocator stored in `base` is never checked against NULL.

## Open Questions

- Why do 7 file(s) lack file-level docs (e.g. `core/ww_launch.c`)? What purpose do they serve?
- What would break if the most connected file in core: ww_launch changed?
- Should core: ww_launch be split, given cohesion 0.88?

## Sources

- `core/ww_launch.c`
- `core/ww_loader.c`
- `core/ww_loader.h`
- `core/ww_lzss.c`
- `core/ww_lzss.h`
- `core/ww_tasking.c`
- `core/ww_tasking.h`
