# Subsystem: core

## core/ww_beacon.c
- Layer: utility
- Language: c
- Symbols:
  - `c2_entry` (struct, line 45)
  - `ww_settings` (struct, line 49)
  - `outbuf` (struct, line 241)
  - `on_signal` (function, line 77) `static void on_signal(int sig)`
  - `now_ms` (function, line 83) `static unsigned long long now_ms(void)`
  - `sleep_jitter` (function, line 90) `static void sleep_jitter(void)`
  - `xor_apply` (function, line 103) `static void xor_apply(uint8_t *buf, size_t len)`
  - `c2_poll` (function, line 110) `static int c2_poll(char **cmd_out)`
  - `local_ips` (function, line 150) `static char *local_ips(void)`
  - `c2_report` (function, line 178) `static int c2_report(const char *command, const char *output, const char *status)`
  - `out_printf` (function, line 247) `static void out_printf(struct outbuf *o, const char *fmt, ...)`
  - `compile_source` (function, line 266) `static int compile_source(const uint8_t *src, size_t len, uint8_t **cvm_out, size_t *cvm_len)`
  - `op_execute` (function, line 281) `static int op_execute(const uint8_t *src, size_t len, struct outbuf *o)`
  - `op_load` (function, line 309) `static int op_load(const char *slot, const uint8_t *src, size_t len, struct outbuf *o)`
  - `capture_output` (function, line 330) `static void capture_output(FILE *cap, struct outbuf *o)`
  - `op_bof` (function, line 344) `static int op_bof(const uint8_t *data, size_t len, struct outbuf *o)`
  - `op_elf` (function, line 396) `static int op_elf(const uint8_t *data, size_t len, struct outbuf *o)`
  - `setting_get` (function, line 438) `static const char *setting_get(const char *key)`
  - `setting_set` (function, line 446) `static void setting_set(const char *key, const char *value)`
  - `c2_add` (function, line 460) `static int c2_add(const char *url)`
  - `dispatch` (function, line 469) `static int dispatch(const char *cmd, struct outbuf *o)`
  - `usage` (function, line 651) `static void usage(const char *argv0)`
  - `main` (function, line 660) `int main(int argc, char **argv)`
  - `_GNU_SOURCE` (macro, line 12) `#define _GNU_SOURCE`
  - `WW_MAX_C2` (macro, line 41) `#define WW_MAX_C2`
  - `WW_MAX_SETTINGS` (macro, line 42) `#define WW_MAX_SETTINGS`
  - `WW_OUT_MAX` (macro, line 43) `#define WW_OUT_MAX`
- Depends on: `core/ww_crypto.h`, `core/ww_http.h`, `core/ww_io.h`, `core/ww_loader.h`, `core/ww_pipeline.h`, `core/ww_slot.h`

## core/ww_crypto.c
- Layer: utility
- Language: c
- Symbols:
  - `hexval` (function, line 17) `static int hexval(int c)`
  - `ww_hex_decode` (function, line 28) `uint8_t *ww_hex_decode(const char *hex, size_t *out_len)`
  - `ww_b64_encode` (function, line 49) `char *ww_b64_encode(const uint8_t *in, size_t len)`
  - `ww_b64_decode` (function, line 65) `uint8_t *ww_b64_decode(const char *in, size_t *out_len)`
  - `ww_xor_apply` (function, line 91) `void ww_xor_apply(uint8_t *buf, size_t len, const uint8_t *key, size_t keylen)`
  - `ww_key_load` (function, line 99) `int ww_key_load(const char *path, uint8_t key[32])`
  - `ww_envelope_encrypt` (function, line 142) `char *ww_envelope_encrypt(const uint8_t key[32], const uint8_t *plain, size_t len)`
  - `ww_envelope_decrypt` (function, line 167) `uint8_t *ww_envelope_decrypt(const uint8_t key[32], const char *b64, size_t *out_len)`
  - `ww_hmac_sha256_hex` (function, line 186) `int ww_hmac_sha256_hex(const char *key, const uint8_t *data, size_t len, char *out,
             ...`
  - `json_string` (function, line 202) `static int json_string(const char *json, const char *key, char *out, size_t outlen)`
  - `aes_gcm_decrypt` (function, line 230) `static int aes_gcm_decrypt(const uint8_t key[32], const uint8_t *data, size_t len,
              ...`
  - `ww_rat_key_resolve` (function, line 266) `int ww_rat_key_resolve(const char *spec, const char *aes_key_file, char *out, size_t outlen)`
  - `ww_json_escape` (function, line 320) `void ww_json_escape(const char *in, char *out, size_t outlen)`
  - `_GNU_SOURCE` (macro, line 2) `#define _GNU_SOURCE`
- Depends on: `core/ww_crypto.h`, `core/ww_io.h`

## core/ww_crypto.h
- Layer: utility
- Language: h
- Symbols:
  - `ww_hex_decode` (function, line 7) `uint8_t *ww_hex_decode(const char *hex, size_t *out_len);`
  - `ww_b64_encode` (function, line 8) `char *ww_b64_encode(const uint8_t *in, size_t len);`
  - `ww_b64_decode` (function, line 9) `uint8_t *ww_b64_decode(const char *in, size_t *out_len);`
  - `ww_xor_apply` (function, line 10) `void ww_xor_apply(uint8_t *buf, size_t len, const uint8_t *key, size_t keylen);`
  - `ww_key_load` (function, line 11) `int ww_key_load(const char *path, uint8_t key[32]);`
  - `ww_envelope_encrypt` (function, line 12) `char *ww_envelope_encrypt(const uint8_t key[32], const uint8_t *plain, size_t len);`
  - `ww_envelope_decrypt` (function, line 13) `uint8_t *ww_envelope_decrypt(const uint8_t key[32], const char *b64, size_t *out_len);`
  - `ww_hmac_sha256_hex` (function, line 14) `int ww_hmac_sha256_hex(const char *key, const uint8_t *data, size_t len, char *out, size_t outlen);`
  - `ww_json_escape` (function, line 16) `void ww_json_escape(const char *in, char *out, size_t outlen);`
  - `ww_rat_key_resolve` (function, line 17) `int ww_rat_key_resolve(const char *spec, const char *aes_key_file, char *out, size_t outlen);`
  - `WW_CRYPTO_H` (macro, line 2) `#define WW_CRYPTO_H`
- Imported by: `core/ww_beacon.c`, `core/ww_crypto.c`, `core/ww_http.c`, `tools/ww_mock_c2.c`

## core/ww_host.c
- Layer: utility
- Language: c
- Symbols:
  - `hexval` (function, line 18) `static int hexval(int c)`
  - `hex_decode` (function, line 29) `static uint8_t *hex_decode(const char *hex, size_t *out_len)`
  - `cmd_load` (function, line 50) `static void cmd_load(char *args)`
  - `cmd_call` (function, line 85) `static void cmd_call(char *args)`
  - `cmd_jit` (function, line 107) `static void cmd_jit(char *args)`
  - `main` (function, line 124) `int main(void)`
  - `_GNU_SOURCE` (macro, line 2) `#define _GNU_SOURCE`
- Depends on: `core/ww_slot.h`

## core/ww_http.c
- Layer: presentation
- Language: c
- Symbols:
  - `url` (struct, line 18)
  - `parse_url` (function, line 25) `static int parse_url(const char *u, struct url *out)`
  - `tcp_connect` (function, line 76) `static int tcp_connect(const char *host, const char *port)`
  - `io_write` (function, line 98) `static int io_write(SSL *ssl, int fd, const uint8_t *buf, size_t len)`
  - `io_read` (function, line 112) `static ssize_t io_read(SSL *ssl, int fd, uint8_t *buf, size_t len)`
  - `ww_http_request` (function, line 119) `int ww_http_request(const char *url_str, const char *method, const uint8_t *body,
               ...`
  - `_GNU_SOURCE` (macro, line 2) `#define _GNU_SOURCE`
- Depends on: `core/ww_crypto.h`, `core/ww_http.h`

## core/ww_http.h
- Layer: presentation
- Language: h
- Symbols:
  - `ww_http_resp` (struct, line 7)
  - `ww_http_request` (function, line 13) `int ww_http_request(const char *url, const char *method, const uint8_t *body, size_t blen, const char *rat_key, int...`
  - `WW_HTTP_H` (macro, line 2) `#define WW_HTTP_H`
- Imported by: `core/ww_beacon.c`, `core/ww_http.c`

## core/ww_io.c
- Layer: utility
- Language: c
- Symbols:
  - `ww_memfd_new` (function, line 14) `int ww_memfd_new(const char *name)`
  - `ww_write_all` (function, line 19) `int ww_write_all(int fd, const void *buf, size_t len)`
  - `ww_read_fd_all` (function, line 35) `uint8_t *ww_read_fd_all(int fd, size_t *out_len)`
  - `ww_read_file` (function, line 73) `uint8_t *ww_read_file(const char *path, size_t *out_len)`
  - `_GNU_SOURCE` (macro, line 2) `#define _GNU_SOURCE`
- Depends on: `core/ww_io.h`

## core/ww_io.h
- Layer: utility
- Language: h
- Symbols:
  - `ww_memfd_new` (function, line 7) `int ww_memfd_new(const char *name);`
  - `ww_write_all` (function, line 8) `int ww_write_all(int fd, const void *buf, size_t len);`
  - `ww_read_fd_all` (function, line 9) `uint8_t *ww_read_fd_all(int fd, size_t *out_len);`
  - `ww_read_file` (function, line 10) `uint8_t *ww_read_file(const char *path, size_t *out_len);`
  - `WW_IO_H` (macro, line 2) `#define WW_IO_H`
- Imported by: `core/ww_beacon.c`, `core/ww_crypto.c`, `core/ww_io.c`, `core/ww_pipeline.c`

## core/ww_jump.S
- Layer: utility
- Language: S
- Symbols:
  - `ww_elf_jump` (function, line 4)

## core/ww_launch.c
- Doc: ww_execveat: if defined(__GLIBC__) && (__GLIBC__ < 2 || (__GLIBC__ == 2 && __GLIBC_MINOR__ < 34))
- Layer: utility
- Language: c
- Symbols:
  - `opts` (struct, line 48)
  - `seen` (struct, line 352)
  - `ww_execveat` (function, line 39) `static int ww_execveat(int dirfd, const char *path, char *const argv[], char *const envp[],
     ...`
  - `now_ns` (function, line 75) `static uint64_t now_ns(void)`
  - `ev` (function, line 82) `static void ev(const char *fmt, ...)`
  - `jesc` (function, line 96) `static const char *jesc(const char *s)`
  - `die` (function, line 143) `static void die(const char *msg)`
  - `memfd_new` (function, line 149) `static int memfd_new(const char *name)`
  - `write_all` (function, line 157) `static void write_all(int fd, const void *buf, size_t len)`
  - `read_fd_all` (function, line 172) `static uint8_t *read_fd_all(int fd, size_t *out_len)`
  - `read_file` (function, line 205) `static uint8_t *read_file(const char *path, size_t *out_len)`
  - `load_key` (function, line 216) `static int load_key(const char *path, uint8_t key[32])`
  - `canary_seg` (function, line 260) `static int canary_seg(const char **p)`
  - `canary_contract_ok` (function, line 268) `static int canary_contract_ok(const char *t)`
  - `find_canary` (function, line 283) `static void find_canary(const uint8_t *src, size_t len)`
  - `wait_child` (function, line 311) `static int wait_child(pid_t pid, int *status)`
  - `run_tool` (function, line 322) `static int run_tool(char *const argv[], int stdout_fd, const char *stage)`
  - `backed_kind` (function, line 343) `static const char *backed_kind(const char *path)`
  - `seen_region` (function, line 360) `static int seen_region(struct seen *s, int *n, uintptr_t addr, const char *perms,
               ...`
  - `seen_magic` (function, line 378) `static int seen_magic(struct seen *s, int *n, uintptr_t addr, int kind)`
  - `scan_should` (function, line 392) `static int scan_should(struct seen *s, int *n, uintptr_t addr, int *done, size_t budget)`
  - `scan_mark_done` (function, line 415) `static void scan_mark_done(struct seen *s, int n, uintptr_t addr)`
  - `memmem_find` (function, line 424) `static long memmem_find(const uint8_t *hay, size_t hlen, const uint8_t *needle, size_t nlen)`
  - `dump_mem` (function, line 435) `static void dump_mem(const char *tag, pid_t pid, uintptr_t addr, const uint8_t *buf, size_t len,
...`
  - `scan_region` (function, line 457) `static void scan_region(int memfd, pid_t pid, uintptr_t start, size_t len, const char *perms,
   ...`
  - `proc_alive` (function, line 519) `static int proc_alive(pid_t pid)`
  - `sample_child` (function, line 540) `static int sample_child(pid_t pid, int expect_exec)`
  - `wipe_canary` (function, line 632) `static void wipe_canary(void)`
  - `run_bof` (function, line 640) `static int run_bof(const struct opts *o)`
  - `spawn_profile` (function, line 717) `static int spawn_profile(const struct opts *o, int cvm_fd, int elf_fd, pid_t *pid_out)`
  - `run_sample` (function, line 773) `static int run_sample(const struct opts *o)`
  - `run_profile` (function, line 803) `static int run_profile(const struct opts *o, int cvm_fd, int elf_fd)`
  - `dump_artifact` (function, line 848) `static void dump_artifact(const char *dir, const char *name, int fd)`
  - `env_or` (function, line 871) `static const char *env_or(const char *v, const char *name)`
  - `usage` (function, line 878) `static void usage(const char *argv0)`
  - `main` (function, line 891) `int main(int argc, char **argv)`
  - `_GNU_SOURCE` (macro, line 2) `#define _GNU_SOURCE`
  - `MAX_SEEN` (macro, line 27) `#define MAX_SEEN`
  - `SAMPLE_SLEEP_US` (macro, line 28) `#define SAMPLE_SLEEP_US`
  - `GATE_SAMPLES` (macro, line 29) `#define GATE_SAMPLES`
  - `GATE_MAX_ROUNDS` (macro, line 30) `#define GATE_MAX_ROUNDS`
  - `SAMPLE_BYTE_CAP` (macro, line 31) `#define SAMPLE_BYTE_CAP`
  - `SCAN_WINDOW` (macro, line 32) `#define SCAN_WINDOW`
  - `SCAN_WINDOWS` (macro, line 33) `#define SCAN_WINDOWS`
  - `SCAN_TRIES` (macro, line 34) `#define SCAN_TRIES`
  - `CANARY_PREFIX` (macro, line 35) `#define CANARY_PREFIX`
  - `CANARY_MAX` (macro, line 36) `#define CANARY_MAX`
  - `ww_execveat` (macro, line 45) `#define ww_execveat`
- Depends on: `core/ww_loader.h`, `core/ww_lzss.h`, `core/ww_tasking.h`

## core/ww_loader.c
- Layer: utility
- Language: c
- Symbols:
  - `ww_bof_sym` (struct, line 95)
  - `ww_now_ns` (function, line 20) `static unsigned long ww_now_ns(void)`
  - `range_ok` (function, line 27) `static int range_ok(size_t off, size_t size, size_t len)`
  - `read_fd_all` (function, line 32) `static uint8_t *read_fd_all(int fd, size_t *out_len)`
  - `ww_print` (function, line 66) `static void ww_print(const char *s, int len)`
  - `ww_read` (function, line 80) `static int ww_read(char *buf, int len)`
  - `ww_exit` (function, line 85) `static void ww_exit(int code)`
  - `ww_now_ns_export` (function, line 90) `static unsigned long ww_now_ns_export(void)`
  - `ww_bof_sym_lookup` (function, line 108) `static uintptr_t ww_bof_sym_lookup(const char *name)`
  - `ww_bof_release` (function, line 116) `void ww_bof_release(struct ww_bof_ctx *ctx)`
  - `ww_bof_load` (function, line 128) `int ww_bof_load(uint8_t *img, size_t len, struct ww_bof_ctx *ctx)`
  - `ww_bof_load_file` (function, line 354) `int ww_bof_load_file(const char *path, struct ww_bof_ctx *ctx)`
  - `ww_bof_invoke` (function, line 370) `int ww_bof_invoke(struct ww_bof_ctx *ctx, int argc, char **argv)`
  - `ww_elf_set_error` (function, line 379) `static void ww_elf_set_error(const char *why)`
  - `ww_elf_last_error` (function, line 384) `const char *ww_elf_last_error(void)`
  - `ww_elf_load` (function, line 391) `int ww_elf_load(int fd, uintptr_t *entry_out, uintptr_t *sp_out)`
  - `_GNU_SOURCE` (macro, line 2) `#define _GNU_SOURCE`
  - `ELF_FAIL` (macro, line 389) `#define ELF_FAIL(why)`
- Depends on: `core/ww_loader.h`

## core/ww_loader.h
- Layer: utility
- Language: h
- Symbols:
  - `ww_bof_ctx` (struct, line 7)
  - `ww_bof_release` (function, line 16) `void ww_bof_release(struct ww_bof_ctx *ctx);`
  - `ww_bof_load` (function, line 17) `int ww_bof_load(uint8_t *img, size_t len, struct ww_bof_ctx *ctx);`
  - `ww_bof_load_file` (function, line 18) `int ww_bof_load_file(const char *path, struct ww_bof_ctx *ctx);`
  - `ww_bof_invoke` (function, line 19) `int ww_bof_invoke(struct ww_bof_ctx *ctx, int argc, char **argv);`
  - `ww_elf_load` (function, line 21) `int ww_elf_load(int fd, uintptr_t *entry_out, uintptr_t *sp_out);`
  - `ww_elf_last_error` (function, line 22) `const char *ww_elf_last_error(void);`
  - `ww_elf_jump` (function, line 23) `void ww_elf_jump(uintptr_t entry, uintptr_t sp) __attribute__((noreturn));`
  - `WW_LOADER_H` (macro, line 2) `#define WW_LOADER_H`
- Imported by: `core/ww_beacon.c`, `core/ww_launch.c`, `core/ww_loader.c`

## core/ww_lzss.c
- Layer: utility
- Language: c
- Symbols:
  - `bitw` (struct, line 11)
  - `bitr` (struct, line 114)
  - `bw_bit` (function, line 20) `static void bw_bit(bitw *w, int one)`
  - `bw_flush` (function, line 35) `static void bw_flush(bitw *w)`
  - `ww_lzss_encode` (function, line 47) `size_t ww_lzss_encode(const uint8_t *in, size_t inlen, uint8_t *out, size_t outcap)`
  - `br_bit` (function, line 122) `static int br_bit(bitr *r, int n)`
  - `ww_lzss_scrub` (function, line 142) `void ww_lzss_scrub(void)`
  - `ww_lzss_decode` (function, line 147) `size_t ww_lzss_decode(const uint8_t *in, size_t inlen, uint8_t *out, size_t outcap)`
  - `EI` (macro, line 5) `#define EI`
  - `EJ` (macro, line 6) `#define EJ`
  - `P` (macro, line 7) `#define P`
  - `N` (macro, line 8) `#define N`
  - `F` (macro, line 9) `#define F`
- Depends on: `core/ww_lzss.h`

## core/ww_lzss.h
- Layer: utility
- Language: h
- Symbols:
  - `ww_lzss_encode` (function, line 7) `size_t ww_lzss_encode(const uint8_t *in, size_t inlen, uint8_t *out, size_t outcap);`
  - `ww_lzss_decode` (function, line 8) `size_t ww_lzss_decode(const uint8_t *in, size_t inlen, uint8_t *out, size_t outcap);`
  - `ww_lzss_scrub` (function, line 9) `void ww_lzss_scrub(void);`
  - `WW_LZSS_H` (macro, line 2) `#define WW_LZSS_H`
- Imported by: `core/ww_launch.c`, `core/ww_lzss.c`, `core/ww_tasking.c`

## core/ww_pipeline.c
- Layer: utility
- Language: c
- Symbols:
  - `wait_child` (function, line 17) `static int wait_child(pid_t pid, int *status)`
  - `run_tool` (function, line 28) `static int run_tool(char *const argv[], int stdout_fd)`
  - `run_ld` (function, line 47) `static int run_ld(const char *ld, const char *fmt, int in_fd, int out_fd)`
  - `ww_pipeline_compile` (function, line 64) `int ww_pipeline_compile(const uint8_t *src, size_t srclen, const char *minigcc,
                 ...`
  - `ww_compile_free` (function, line 116) `void ww_compile_free(struct ww_compile *c)`
  - `_GNU_SOURCE` (macro, line 2) `#define _GNU_SOURCE`
- Depends on: `core/ww_io.h`, `core/ww_pipeline.h`

## core/ww_pipeline.h
- Layer: utility
- Language: h
- Symbols:
  - `ww_compile` (struct, line 7)
  - `ww_pipeline_compile` (function, line 18) `int ww_pipeline_compile(const uint8_t *src, size_t srclen, const char *minigcc, const char *ld, struct ww_compile *out);`
  - `ww_compile_free` (function, line 20) `void ww_compile_free(struct ww_compile *c);`
  - `WW_PIPELINE_H` (macro, line 2) `#define WW_PIPELINE_H`
- Imported by: `core/ww_beacon.c`, `core/ww_pipeline.c`

## core/ww_slot.c
- Layer: utility
- Language: c
- Symbols:
  - `func_name` (function, line 14) `static const char *func_name(CvmState *vm, uint32_t idx)`
  - `resolve_func` (function, line 25) `static int resolve_func(CvmState *vm, const char *name, uint32_t *out)`
  - `data_r64` (function, line 46) `static uint64_t data_r64(CvmState *vm, size_t off)`
  - `data_w64` (function, line 54) `static void data_w64(CvmState *vm, size_t off, uint64_t v)`
  - `ensure_guest_stack` (function, line 60) `static void ensure_guest_stack(CvmState *vm)`
  - `reset_frames` (function, line 82) `static void reset_frames(CvmState *vm)`
  - `call_func` (function, line 91) `static int call_func(CvmState *vm, uint32_t idx, int argc, uint64_t *args, int64_t *ret)`
  - `ww_slot_find` (function, line 128) `struct ww_slot *ww_slot_find(struct ww_slot *slots, int max, const char *name)`
  - `free_slot` (function, line 136) `static struct ww_slot *free_slot(struct ww_slot *slots, int max)`
  - `ww_slot_load` (function, line 144) `int ww_slot_load(struct ww_slot *slots, int max, const char *name, const uint8_t *data,
         ...`
  - `ww_slot_call` (function, line 172) `int ww_slot_call(struct ww_slot *slots, int max, const char *name, const char *func, int argc,
  ...`
  - `ww_slot_drop` (function, line 219) `int ww_slot_drop(struct ww_slot *slots, int max, const char *name)`
  - `ww_slot_destroy_all` (function, line 229) `void ww_slot_destroy_all(struct ww_slot *slots, int max)`
  - `ww_slot_list` (function, line 238) `int ww_slot_list(struct ww_slot *slots, int max, FILE *out)`
  - `_GNU_SOURCE` (macro, line 2) `#define _GNU_SOURCE`
- Depends on: `core/ww_slot.h`

## core/ww_slot.h
- Layer: utility
- Language: h
- Symbols:
  - `ww_slot` (struct, line 12)
  - `ww_slot_find` (function, line 18) `struct ww_slot *ww_slot_find(struct ww_slot *slots, int max, const char *name);`
  - `ww_slot_load` (function, line 19) `int ww_slot_load(struct ww_slot *slots, int max, const char *name, const uint8_t *data, size_t len, char *err...`
  - `ww_slot_call` (function, line 21) `int ww_slot_call(struct ww_slot *slots, int max, const char *name, const char *func, int argc, uint64_t *args...`
  - `ww_slot_drop` (function, line 23) `int ww_slot_drop(struct ww_slot *slots, int max, const char *name);`
  - `ww_slot_destroy_all` (function, line 24) `void ww_slot_destroy_all(struct ww_slot *slots, int max);`
  - `ww_slot_list` (function, line 25) `int ww_slot_list(struct ww_slot *slots, int max, FILE *out);`
  - `WW_SLOT_H` (macro, line 2) `#define WW_SLOT_H`
  - `WW_MAX_SLOTS` (macro, line 10) `#define WW_MAX_SLOTS`
- Imported by: `core/ww_beacon.c`, `core/ww_host.c`, `core/ww_slot.c`

## core/ww_tasking.c
- Layer: utility
- Language: c
- Symbols:
  - `rd32` (function, line 10) `static uint32_t rd32(const uint8_t *p)`
  - `wr32` (function, line 15) `static void wr32(uint8_t *p, uint32_t v)`
  - `ww_tasking_unpack` (function, line 23) `ssize_t ww_tasking_unpack(const uint8_t *frame, size_t flen, const uint8_t *key,
                ...`
  - `ww_tasking_pack` (function, line 80) `size_t ww_tasking_pack(uint8_t mode, const uint8_t *in, size_t inlen, const uint8_t *key,
       ...`
- Depends on: `core/ww_lzss.h`, `core/ww_tasking.h`

## core/ww_tasking.h
- Layer: utility
- Language: h
- Symbols:
  - `ww_tasking_unpack` (function, line 18) `ssize_t ww_tasking_unpack(const uint8_t *frame, size_t flen, const uint8_t *key, uint8_t *out, size_t outcap);`
  - `ww_tasking_pack` (function, line 20) `size_t ww_tasking_pack(uint8_t mode, const uint8_t *in, size_t inlen, const uint8_t *key, uint8_t *out, size_t outcap);`
  - `WW_TASKING_H` (macro, line 2) `#define WW_TASKING_H`
  - `WW_TASKING_MAGIC` (macro, line 8) `#define WW_TASKING_MAGIC`
  - `WW_TASKING_HDR` (macro, line 9) `#define WW_TASKING_HDR`
  - `WW_TASKING_VERSION` (macro, line 10) `#define WW_TASKING_VERSION`
- Imported by: `core/ww_launch.c`, `core/ww_tasking.c`
