# Symbols

| Symbol | Kind | File:Line | Signature |
|--------|------|-----------|-----------|
| `WW_MAX_C2` | macro | `core/ww_beacon.c:41` | `#define WW_MAX_C2` |
| `WW_MAX_SETTINGS` | macro | `core/ww_beacon.c:42` | `#define WW_MAX_SETTINGS` |
| `WW_OUT_MAX` | macro | `core/ww_beacon.c:43` | `#define WW_OUT_MAX` |
| `_GNU_SOURCE` | macro | `core/ww_beacon.c:12` | `#define _GNU_SOURCE` |
| `c2_add` | function | `core/ww_beacon.c:460` | `static int c2_add(const char *url)` |
| `c2_entry` | struct | `core/ww_beacon.c:45` | `` |
| `c2_poll` | function | `core/ww_beacon.c:110` | `static int c2_poll(char **cmd_out)` |
| `c2_report` | function | `core/ww_beacon.c:178` | `static int c2_report(const char *command, const char *output, const char *status)` |
| `capture_output` | function | `core/ww_beacon.c:330` | `static void capture_output(FILE *cap, struct outbuf *o)` |
| `compile_source` | function | `core/ww_beacon.c:266` | `static int compile_source(const uint8_t *src, size_t len, uint8_t **cvm_out, size_t *cvm_len)` |
| `dispatch` | function | `core/ww_beacon.c:469` | `static int dispatch(const char *cmd, struct outbuf *o)` |
| `local_ips` | function | `core/ww_beacon.c:150` | `static char *local_ips(void)` |
| `main` | function | `core/ww_beacon.c:660` | `int main(int argc, char **argv)` |
| `now_ms` | function | `core/ww_beacon.c:83` | `static unsigned long long now_ms(void)` |
| `on_signal` | function | `core/ww_beacon.c:77` | `static void on_signal(int sig)` |
| `op_bof` | function | `core/ww_beacon.c:344` | `static int op_bof(const uint8_t *data, size_t len, struct outbuf *o)` |
| `op_elf` | function | `core/ww_beacon.c:396` | `static int op_elf(const uint8_t *data, size_t len, struct outbuf *o)` |
| `op_execute` | function | `core/ww_beacon.c:281` | `static int op_execute(const uint8_t *src, size_t len, struct outbuf *o)` |
| `op_load` | function | `core/ww_beacon.c:309` | `static int op_load(const char *slot, const uint8_t *src, size_t len, struct outbuf *o)` |
| `out_printf` | function | `core/ww_beacon.c:247` | `static void out_printf(struct outbuf *o, const char *fmt, ...)` |
| `outbuf` | struct | `core/ww_beacon.c:241` | `` |
| `setting_get` | function | `core/ww_beacon.c:438` | `static const char *setting_get(const char *key)` |
| `setting_set` | function | `core/ww_beacon.c:446` | `static void setting_set(const char *key, const char *value)` |
| `sleep_jitter` | function | `core/ww_beacon.c:90` | `static void sleep_jitter(void)` |
| `usage` | function | `core/ww_beacon.c:651` | `static void usage(const char *argv0)` |
| `ww_settings` | struct | `core/ww_beacon.c:49` | `` |
| `xor_apply` | function | `core/ww_beacon.c:103` | `static void xor_apply(uint8_t *buf, size_t len)` |
| `_GNU_SOURCE` | macro | `core/ww_crypto.c:2` | `#define _GNU_SOURCE` |
| `aes_gcm_decrypt` | function | `core/ww_crypto.c:230` | `static int aes_gcm_decrypt(const uint8_t key[32], const uint8_t *data, size_t len,               ...` |
| `hexval` | function | `core/ww_crypto.c:17` | `static int hexval(int c)` |
| `json_string` | function | `core/ww_crypto.c:202` | `static int json_string(const char *json, const char *key, char *out, size_t outlen)` |
| `ww_b64_decode` | function | `core/ww_crypto.c:65` | `uint8_t *ww_b64_decode(const char *in, size_t *out_len)` |
| `ww_b64_encode` | function | `core/ww_crypto.c:49` | `char *ww_b64_encode(const uint8_t *in, size_t len)` |
| `ww_envelope_decrypt` | function | `core/ww_crypto.c:167` | `uint8_t *ww_envelope_decrypt(const uint8_t key[32], const char *b64, size_t *out_len)` |
| `ww_envelope_encrypt` | function | `core/ww_crypto.c:142` | `char *ww_envelope_encrypt(const uint8_t key[32], const uint8_t *plain, size_t len)` |
| `ww_hex_decode` | function | `core/ww_crypto.c:28` | `uint8_t *ww_hex_decode(const char *hex, size_t *out_len)` |
| `ww_hmac_sha256_hex` | function | `core/ww_crypto.c:186` | `int ww_hmac_sha256_hex(const char *key, const uint8_t *data, size_t len, char *out,              ...` |
| `ww_json_escape` | function | `core/ww_crypto.c:320` | `void ww_json_escape(const char *in, char *out, size_t outlen)` |
| `ww_key_load` | function | `core/ww_crypto.c:99` | `int ww_key_load(const char *path, uint8_t key[32])` |
| `ww_rat_key_resolve` | function | `core/ww_crypto.c:266` | `int ww_rat_key_resolve(const char *spec, const char *aes_key_file, char *out, size_t outlen)` |
| `ww_xor_apply` | function | `core/ww_crypto.c:91` | `void ww_xor_apply(uint8_t *buf, size_t len, const uint8_t *key, size_t keylen)` |
| `WW_CRYPTO_H` | macro | `core/ww_crypto.h:2` | `#define WW_CRYPTO_H` |
| `ww_b64_decode` | function | `core/ww_crypto.h:9` | `uint8_t *ww_b64_decode(const char *in, size_t *out_len);` |
| `ww_b64_encode` | function | `core/ww_crypto.h:8` | `char *ww_b64_encode(const uint8_t *in, size_t len);` |
| `ww_envelope_decrypt` | function | `core/ww_crypto.h:13` | `uint8_t *ww_envelope_decrypt(const uint8_t key[32], const char *b64, size_t *out_len);` |
| `ww_envelope_encrypt` | function | `core/ww_crypto.h:12` | `char *ww_envelope_encrypt(const uint8_t key[32], const uint8_t *plain, size_t len);` |
| `ww_hex_decode` | function | `core/ww_crypto.h:7` | `uint8_t *ww_hex_decode(const char *hex, size_t *out_len);` |
| `ww_hmac_sha256_hex` | function | `core/ww_crypto.h:14` | `int ww_hmac_sha256_hex(const char *key, const uint8_t *data, size_t len, char *out, size_t outlen);` |
| `ww_json_escape` | function | `core/ww_crypto.h:16` | `void ww_json_escape(const char *in, char *out, size_t outlen);` |
| `ww_key_load` | function | `core/ww_crypto.h:11` | `int ww_key_load(const char *path, uint8_t key[32]);` |
| `ww_rat_key_resolve` | function | `core/ww_crypto.h:17` | `int ww_rat_key_resolve(const char *spec, const char *aes_key_file, char *out, size_t outlen);` |
| `ww_xor_apply` | function | `core/ww_crypto.h:10` | `void ww_xor_apply(uint8_t *buf, size_t len, const uint8_t *key, size_t keylen);` |
| `_GNU_SOURCE` | macro | `core/ww_host.c:2` | `#define _GNU_SOURCE` |
| `cmd_call` | function | `core/ww_host.c:85` | `static void cmd_call(char *args)` |
| `cmd_jit` | function | `core/ww_host.c:107` | `static void cmd_jit(char *args)` |
| `cmd_load` | function | `core/ww_host.c:50` | `static void cmd_load(char *args)` |
| `hex_decode` | function | `core/ww_host.c:29` | `static uint8_t *hex_decode(const char *hex, size_t *out_len)` |
| `hexval` | function | `core/ww_host.c:18` | `static int hexval(int c)` |
| `main` | function | `core/ww_host.c:124` | `int main(void)` |
| `_GNU_SOURCE` | macro | `core/ww_http.c:2` | `#define _GNU_SOURCE` |
| `io_read` | function | `core/ww_http.c:112` | `static ssize_t io_read(SSL *ssl, int fd, uint8_t *buf, size_t len)` |
| `io_write` | function | `core/ww_http.c:98` | `static int io_write(SSL *ssl, int fd, const uint8_t *buf, size_t len)` |
| `parse_url` | function | `core/ww_http.c:25` | `static int parse_url(const char *u, struct url *out)` |
| `tcp_connect` | function | `core/ww_http.c:76` | `static int tcp_connect(const char *host, const char *port)` |
| `url` | struct | `core/ww_http.c:18` | `` |
| `ww_http_request` | function | `core/ww_http.c:119` | `int ww_http_request(const char *url_str, const char *method, const uint8_t *body,                ...` |
| `WW_HTTP_H` | macro | `core/ww_http.h:2` | `#define WW_HTTP_H` |
| `ww_http_request` | function | `core/ww_http.h:13` | `int ww_http_request(const char *url, const char *method, const uint8_t *body, size_t blen, const char *rat_key, int...` |
| `ww_http_resp` | struct | `core/ww_http.h:7` | `` |
| `_GNU_SOURCE` | macro | `core/ww_io.c:2` | `#define _GNU_SOURCE` |
| `ww_memfd_new` | function | `core/ww_io.c:14` | `int ww_memfd_new(const char *name)` |
| `ww_read_fd_all` | function | `core/ww_io.c:35` | `uint8_t *ww_read_fd_all(int fd, size_t *out_len)` |
| `ww_read_file` | function | `core/ww_io.c:73` | `uint8_t *ww_read_file(const char *path, size_t *out_len)` |
| `ww_write_all` | function | `core/ww_io.c:19` | `int ww_write_all(int fd, const void *buf, size_t len)` |
| `WW_IO_H` | macro | `core/ww_io.h:2` | `#define WW_IO_H` |
| `ww_memfd_new` | function | `core/ww_io.h:7` | `int ww_memfd_new(const char *name);` |
| `ww_read_fd_all` | function | `core/ww_io.h:9` | `uint8_t *ww_read_fd_all(int fd, size_t *out_len);` |
| `ww_read_file` | function | `core/ww_io.h:10` | `uint8_t *ww_read_file(const char *path, size_t *out_len);` |
| `ww_write_all` | function | `core/ww_io.h:8` | `int ww_write_all(int fd, const void *buf, size_t len);` |
| `ww_elf_jump` | function | `core/ww_jump.S:4` | `` |
| `CANARY_MAX` | macro | `core/ww_launch.c:36` | `#define CANARY_MAX` |
| `CANARY_PREFIX` | macro | `core/ww_launch.c:35` | `#define CANARY_PREFIX` |
| `GATE_MAX_ROUNDS` | macro | `core/ww_launch.c:30` | `#define GATE_MAX_ROUNDS` |
| `GATE_SAMPLES` | macro | `core/ww_launch.c:29` | `#define GATE_SAMPLES` |
| `MAX_SEEN` | macro | `core/ww_launch.c:27` | `#define MAX_SEEN` |
| `SAMPLE_BYTE_CAP` | macro | `core/ww_launch.c:31` | `#define SAMPLE_BYTE_CAP` |
| `SAMPLE_SLEEP_US` | macro | `core/ww_launch.c:28` | `#define SAMPLE_SLEEP_US` |
| `SCAN_TRIES` | macro | `core/ww_launch.c:34` | `#define SCAN_TRIES` |
| `SCAN_WINDOW` | macro | `core/ww_launch.c:32` | `#define SCAN_WINDOW` |
| `SCAN_WINDOWS` | macro | `core/ww_launch.c:33` | `#define SCAN_WINDOWS` |
| `_GNU_SOURCE` | macro | `core/ww_launch.c:2` | `#define _GNU_SOURCE` |
| `backed_kind` | function | `core/ww_launch.c:343` | `static const char *backed_kind(const char *path)` |
| `canary_contract_ok` | function | `core/ww_launch.c:268` | `static int canary_contract_ok(const char *t)` |
| `canary_seg` | function | `core/ww_launch.c:260` | `static int canary_seg(const char **p)` |
| `die` | function | `core/ww_launch.c:143` | `static void die(const char *msg)` |
| `dump_artifact` | function | `core/ww_launch.c:848` | `static void dump_artifact(const char *dir, const char *name, int fd)` |
| `dump_mem` | function | `core/ww_launch.c:435` | `static void dump_mem(const char *tag, pid_t pid, uintptr_t addr, const uint8_t *buf, size_t len, ...` |
| `env_or` | function | `core/ww_launch.c:871` | `static const char *env_or(const char *v, const char *name)` |
| `ev` | function | `core/ww_launch.c:82` | `static void ev(const char *fmt, ...)` |
| `find_canary` | function | `core/ww_launch.c:283` | `static void find_canary(const uint8_t *src, size_t len)` |
| `jesc` | function | `core/ww_launch.c:96` | `static const char *jesc(const char *s)` |
| `load_key` | function | `core/ww_launch.c:216` | `static int load_key(const char *path, uint8_t key[32])` |
| `main` | function | `core/ww_launch.c:891` | `int main(int argc, char **argv)` |
| `memfd_new` | function | `core/ww_launch.c:149` | `static int memfd_new(const char *name)` |
| `memmem_find` | function | `core/ww_launch.c:424` | `static long memmem_find(const uint8_t *hay, size_t hlen, const uint8_t *needle, size_t nlen)` |
| `now_ns` | function | `core/ww_launch.c:75` | `static uint64_t now_ns(void)` |
| `opts` | struct | `core/ww_launch.c:48` | `` |
| `proc_alive` | function | `core/ww_launch.c:519` | `static int proc_alive(pid_t pid)` |
| `read_fd_all` | function | `core/ww_launch.c:172` | `static uint8_t *read_fd_all(int fd, size_t *out_len)` |
| `read_file` | function | `core/ww_launch.c:205` | `static uint8_t *read_file(const char *path, size_t *out_len)` |
| `run_bof` | function | `core/ww_launch.c:640` | `static int run_bof(const struct opts *o)` |
| `run_profile` | function | `core/ww_launch.c:803` | `static int run_profile(const struct opts *o, int cvm_fd, int elf_fd)` |
| `run_sample` | function | `core/ww_launch.c:773` | `static int run_sample(const struct opts *o)` |
| `run_tool` | function | `core/ww_launch.c:322` | `static int run_tool(char *const argv[], int stdout_fd, const char *stage)` |
| `sample_child` | function | `core/ww_launch.c:540` | `static int sample_child(pid_t pid, int expect_exec)` |
| `scan_mark_done` | function | `core/ww_launch.c:415` | `static void scan_mark_done(struct seen *s, int n, uintptr_t addr)` |
| `scan_region` | function | `core/ww_launch.c:457` | `static void scan_region(int memfd, pid_t pid, uintptr_t start, size_t len, const char *perms,    ...` |
| `scan_should` | function | `core/ww_launch.c:392` | `static int scan_should(struct seen *s, int *n, uintptr_t addr, int *done, size_t budget)` |
| `seen` | struct | `core/ww_launch.c:352` | `` |
| `seen_magic` | function | `core/ww_launch.c:378` | `static int seen_magic(struct seen *s, int *n, uintptr_t addr, int kind)` |
| `seen_region` | function | `core/ww_launch.c:360` | `static int seen_region(struct seen *s, int *n, uintptr_t addr, const char *perms,                ...` |
| `spawn_profile` | function | `core/ww_launch.c:717` | `static int spawn_profile(const struct opts *o, int cvm_fd, int elf_fd, pid_t *pid_out)` |
| `usage` | function | `core/ww_launch.c:878` | `static void usage(const char *argv0)` |
| `wait_child` | function | `core/ww_launch.c:311` | `static int wait_child(pid_t pid, int *status)` |
| `wipe_canary` | function | `core/ww_launch.c:632` | `static void wipe_canary(void)` |
| `write_all` | function | `core/ww_launch.c:157` | `static void write_all(int fd, const void *buf, size_t len)` |
| `ww_execveat` | function | `core/ww_launch.c:39` | `static int ww_execveat(int dirfd, const char *path, char *const argv[], char *const envp[],      ...` |
| `ww_execveat` | macro | `core/ww_launch.c:45` | `#define ww_execveat` |
| `ELF_FAIL` | macro | `core/ww_loader.c:389` | `#define ELF_FAIL(why)` |
| `_GNU_SOURCE` | macro | `core/ww_loader.c:2` | `#define _GNU_SOURCE` |
| `range_ok` | function | `core/ww_loader.c:27` | `static int range_ok(size_t off, size_t size, size_t len)` |
| `read_fd_all` | function | `core/ww_loader.c:32` | `static uint8_t *read_fd_all(int fd, size_t *out_len)` |
| `ww_bof_invoke` | function | `core/ww_loader.c:370` | `int ww_bof_invoke(struct ww_bof_ctx *ctx, int argc, char **argv)` |
| `ww_bof_load` | function | `core/ww_loader.c:128` | `int ww_bof_load(uint8_t *img, size_t len, struct ww_bof_ctx *ctx)` |
| `ww_bof_load_file` | function | `core/ww_loader.c:354` | `int ww_bof_load_file(const char *path, struct ww_bof_ctx *ctx)` |
| `ww_bof_release` | function | `core/ww_loader.c:116` | `void ww_bof_release(struct ww_bof_ctx *ctx)` |
| `ww_bof_sym` | struct | `core/ww_loader.c:95` | `` |
| `ww_bof_sym_lookup` | function | `core/ww_loader.c:108` | `static uintptr_t ww_bof_sym_lookup(const char *name)` |
| `ww_elf_last_error` | function | `core/ww_loader.c:384` | `const char *ww_elf_last_error(void)` |
| `ww_elf_load` | function | `core/ww_loader.c:391` | `int ww_elf_load(int fd, uintptr_t *entry_out, uintptr_t *sp_out)` |
| `ww_elf_set_error` | function | `core/ww_loader.c:379` | `static void ww_elf_set_error(const char *why)` |
| `ww_exit` | function | `core/ww_loader.c:85` | `static void ww_exit(int code)` |
| `ww_now_ns` | function | `core/ww_loader.c:20` | `static unsigned long ww_now_ns(void)` |
| `ww_now_ns_export` | function | `core/ww_loader.c:90` | `static unsigned long ww_now_ns_export(void)` |
| `ww_print` | function | `core/ww_loader.c:66` | `static void ww_print(const char *s, int len)` |
| `ww_read` | function | `core/ww_loader.c:80` | `static int ww_read(char *buf, int len)` |
| `WW_LOADER_H` | macro | `core/ww_loader.h:2` | `#define WW_LOADER_H` |
| `ww_bof_ctx` | struct | `core/ww_loader.h:7` | `` |
| `ww_bof_invoke` | function | `core/ww_loader.h:19` | `int ww_bof_invoke(struct ww_bof_ctx *ctx, int argc, char **argv);` |
| `ww_bof_load` | function | `core/ww_loader.h:17` | `int ww_bof_load(uint8_t *img, size_t len, struct ww_bof_ctx *ctx);` |
| `ww_bof_load_file` | function | `core/ww_loader.h:18` | `int ww_bof_load_file(const char *path, struct ww_bof_ctx *ctx);` |
| `ww_bof_release` | function | `core/ww_loader.h:16` | `void ww_bof_release(struct ww_bof_ctx *ctx);` |
| `ww_elf_jump` | function | `core/ww_loader.h:23` | `void ww_elf_jump(uintptr_t entry, uintptr_t sp) __attribute__((noreturn));` |
| `ww_elf_last_error` | function | `core/ww_loader.h:22` | `const char *ww_elf_last_error(void);` |
| `ww_elf_load` | function | `core/ww_loader.h:21` | `int ww_elf_load(int fd, uintptr_t *entry_out, uintptr_t *sp_out);` |
| `EI` | macro | `core/ww_lzss.c:5` | `#define EI` |
| `EJ` | macro | `core/ww_lzss.c:6` | `#define EJ` |
| `F` | macro | `core/ww_lzss.c:9` | `#define F` |
| `N` | macro | `core/ww_lzss.c:8` | `#define N` |
| `P` | macro | `core/ww_lzss.c:7` | `#define P` |
| `bitr` | struct | `core/ww_lzss.c:114` | `` |
| `bitw` | struct | `core/ww_lzss.c:11` | `` |
| `br_bit` | function | `core/ww_lzss.c:122` | `static int br_bit(bitr *r, int n)` |
| `bw_bit` | function | `core/ww_lzss.c:20` | `static void bw_bit(bitw *w, int one)` |
| `bw_flush` | function | `core/ww_lzss.c:35` | `static void bw_flush(bitw *w)` |
| `ww_lzss_decode` | function | `core/ww_lzss.c:147` | `size_t ww_lzss_decode(const uint8_t *in, size_t inlen, uint8_t *out, size_t outcap)` |
| `ww_lzss_encode` | function | `core/ww_lzss.c:47` | `size_t ww_lzss_encode(const uint8_t *in, size_t inlen, uint8_t *out, size_t outcap)` |
| `ww_lzss_scrub` | function | `core/ww_lzss.c:142` | `void ww_lzss_scrub(void)` |
| `WW_LZSS_H` | macro | `core/ww_lzss.h:2` | `#define WW_LZSS_H` |
| `ww_lzss_decode` | function | `core/ww_lzss.h:8` | `size_t ww_lzss_decode(const uint8_t *in, size_t inlen, uint8_t *out, size_t outcap);` |
| `ww_lzss_encode` | function | `core/ww_lzss.h:7` | `size_t ww_lzss_encode(const uint8_t *in, size_t inlen, uint8_t *out, size_t outcap);` |
| `ww_lzss_scrub` | function | `core/ww_lzss.h:9` | `void ww_lzss_scrub(void);` |
| `_GNU_SOURCE` | macro | `core/ww_pipeline.c:2` | `#define _GNU_SOURCE` |
| `run_ld` | function | `core/ww_pipeline.c:47` | `static int run_ld(const char *ld, const char *fmt, int in_fd, int out_fd)` |
| `run_tool` | function | `core/ww_pipeline.c:28` | `static int run_tool(char *const argv[], int stdout_fd)` |
| `wait_child` | function | `core/ww_pipeline.c:17` | `static int wait_child(pid_t pid, int *status)` |
| `ww_compile_free` | function | `core/ww_pipeline.c:116` | `void ww_compile_free(struct ww_compile *c)` |
| `ww_pipeline_compile` | function | `core/ww_pipeline.c:64` | `int ww_pipeline_compile(const uint8_t *src, size_t srclen, const char *minigcc,                  ...` |
| `WW_PIPELINE_H` | macro | `core/ww_pipeline.h:2` | `#define WW_PIPELINE_H` |
| `ww_compile` | struct | `core/ww_pipeline.h:7` | `` |
| `ww_compile_free` | function | `core/ww_pipeline.h:20` | `void ww_compile_free(struct ww_compile *c);` |
| `ww_pipeline_compile` | function | `core/ww_pipeline.h:18` | `int ww_pipeline_compile(const uint8_t *src, size_t srclen, const char *minigcc, const char *ld, struct ww_compile *out);` |
| `_GNU_SOURCE` | macro | `core/ww_slot.c:2` | `#define _GNU_SOURCE` |
| `call_func` | function | `core/ww_slot.c:91` | `static int call_func(CvmState *vm, uint32_t idx, int argc, uint64_t *args, int64_t *ret)` |
| `data_r64` | function | `core/ww_slot.c:46` | `static uint64_t data_r64(CvmState *vm, size_t off)` |
| `data_w64` | function | `core/ww_slot.c:54` | `static void data_w64(CvmState *vm, size_t off, uint64_t v)` |
| `ensure_guest_stack` | function | `core/ww_slot.c:60` | `static void ensure_guest_stack(CvmState *vm)` |
| `free_slot` | function | `core/ww_slot.c:136` | `static struct ww_slot *free_slot(struct ww_slot *slots, int max)` |
| `func_name` | function | `core/ww_slot.c:14` | `static const char *func_name(CvmState *vm, uint32_t idx)` |
| `reset_frames` | function | `core/ww_slot.c:82` | `static void reset_frames(CvmState *vm)` |
| `resolve_func` | function | `core/ww_slot.c:25` | `static int resolve_func(CvmState *vm, const char *name, uint32_t *out)` |
| `ww_slot_call` | function | `core/ww_slot.c:172` | `int ww_slot_call(struct ww_slot *slots, int max, const char *name, const char *func, int argc,   ...` |
| `ww_slot_destroy_all` | function | `core/ww_slot.c:229` | `void ww_slot_destroy_all(struct ww_slot *slots, int max)` |
| `ww_slot_drop` | function | `core/ww_slot.c:219` | `int ww_slot_drop(struct ww_slot *slots, int max, const char *name)` |
| `ww_slot_find` | function | `core/ww_slot.c:128` | `struct ww_slot *ww_slot_find(struct ww_slot *slots, int max, const char *name)` |
| `ww_slot_list` | function | `core/ww_slot.c:238` | `int ww_slot_list(struct ww_slot *slots, int max, FILE *out)` |
| `ww_slot_load` | function | `core/ww_slot.c:144` | `int ww_slot_load(struct ww_slot *slots, int max, const char *name, const uint8_t *data,          ...` |
| `WW_MAX_SLOTS` | macro | `core/ww_slot.h:10` | `#define WW_MAX_SLOTS` |
| `WW_SLOT_H` | macro | `core/ww_slot.h:2` | `#define WW_SLOT_H` |
| `ww_slot` | struct | `core/ww_slot.h:12` | `` |
| `ww_slot_call` | function | `core/ww_slot.h:21` | `int ww_slot_call(struct ww_slot *slots, int max, const char *name, const char *func, int argc, uint64_t *args...` |
| `ww_slot_destroy_all` | function | `core/ww_slot.h:24` | `void ww_slot_destroy_all(struct ww_slot *slots, int max);` |
| `ww_slot_drop` | function | `core/ww_slot.h:23` | `int ww_slot_drop(struct ww_slot *slots, int max, const char *name);` |
| `ww_slot_find` | function | `core/ww_slot.h:18` | `struct ww_slot *ww_slot_find(struct ww_slot *slots, int max, const char *name);` |
| `ww_slot_list` | function | `core/ww_slot.h:25` | `int ww_slot_list(struct ww_slot *slots, int max, FILE *out);` |
| `ww_slot_load` | function | `core/ww_slot.h:19` | `int ww_slot_load(struct ww_slot *slots, int max, const char *name, const uint8_t *data, size_t len, char *err...` |
| `rd32` | function | `core/ww_tasking.c:10` | `static uint32_t rd32(const uint8_t *p)` |
| `wr32` | function | `core/ww_tasking.c:15` | `static void wr32(uint8_t *p, uint32_t v)` |
| `ww_tasking_pack` | function | `core/ww_tasking.c:80` | `size_t ww_tasking_pack(uint8_t mode, const uint8_t *in, size_t inlen, const uint8_t *key,        ...` |
| `ww_tasking_unpack` | function | `core/ww_tasking.c:23` | `ssize_t ww_tasking_unpack(const uint8_t *frame, size_t flen, const uint8_t *key,                 ...` |
| `WW_TASKING_H` | macro | `core/ww_tasking.h:2` | `#define WW_TASKING_H` |
| `WW_TASKING_HDR` | macro | `core/ww_tasking.h:9` | `#define WW_TASKING_HDR` |
| `WW_TASKING_MAGIC` | macro | `core/ww_tasking.h:8` | `#define WW_TASKING_MAGIC` |
| `WW_TASKING_VERSION` | macro | `core/ww_tasking.h:10` | `#define WW_TASKING_VERSION` |
| `ww_tasking_pack` | function | `core/ww_tasking.h:20` | `size_t ww_tasking_pack(uint8_t mode, const uint8_t *in, size_t inlen, const uint8_t *key, uint8_t *out, size_t outcap);` |
| `ww_tasking_unpack` | function | `core/ww_tasking.h:18` | `ssize_t ww_tasking_unpack(const uint8_t *frame, size_t flen, const uint8_t *key, uint8_t *out, size_t outcap);` |
| `ensure_pkg` | function | `deploy.sh:22` | `` |
| `extract` | function | `oracle/canary.py:19` | `def extract(text)` |
| `new_canary` | function | `oracle/canary.py:13` | `def new_canary(scenario, profile, nonce)` |
| `validate` | function | `oracle/canary.py:29` | `def validate(token)` |
| `WWCvmScan` | class | `rules/volatility/ww_cvm_scan.py:20` | `class WWCvmScan(PluginInterface)` |
| `_generator` | method | `rules/volatility/ww_cvm_scan.py:54` | `def _generator(self)` |
| `_scan_process` | method | `rules/volatility/ww_cvm_scan.py:39` | `def _scan_process(self, proc)` |
| `get_requirements` | method | `rules/volatility/ww_cvm_scan.py:27` | `def get_requirements(cls)` |
| `run` | method | `rules/volatility/ww_cvm_scan.py:66` | `def run(self)` |
| `main` | function | `scenarios/S01_compile_on_victim/payload.c:4` | `int main(void)` |
| `main` | function | `scenarios/S02_encrypted_tasking/payload.c:4` | `int main(void)` |
| `_recv` | function | `scenarios/S09_frosty_bridge/component.py:34` | `def _recv(conn)` |
| `jline` | function | `scenarios/S09_frosty_bridge/component.py:30` | `def jline()` |
| `main` | function | `scenarios/S09_frosty_bridge/component.py:46` | `def main(role, name, guid)` |
| `morph` | function | `scenarios/S09_frosty_bridge/component.py:25` | `def morph(text, guid)` |
| `note` | function | `scenarios/S09_frosty_bridge/component.py:53` | `def note(kind, payload)` |
| `main` | function | `scenarios/_template/payload.c:4` | `int main(void)` |
| `_canary_ok` | function | `tests/bdd.py:100` | `def _canary_ok()` |
| `_canary_rejected` | function | `tests/bdd.py:110` | `def _canary_rejected()` |
| `_candidate` | function | `tests/bdd.py:105` | `def _candidate(value)` |
| `_core` | function | `tests/bdd.py:121` | `def _core()` |
| `_gen_canary` | function | `tests/bdd.py:95` | `def _gen_canary(scenario, profile)` |
| `_pack` | function | `tests/bdd.py:51` | `def _pack(mode)` |
| `_pack_failed` | function | `tests/bdd.py:70` | `def _pack_failed()` |
| `_pack_nokey` | function | `tests/bdd.py:56` | `def _pack_nokey(mode)` |
| `_payload` | function | `tests/bdd.py:45` | `def _payload(n)` |
| `_toolchain` | function | `tests/bdd.py:115` | `def _toolchain()` |
| `_truncate` | function | `tests/bdd.py:81` | `def _truncate(n)` |
| `_unknown_opt` | function | `tests/bdd.py:127` | `def _unknown_opt()` |
| `_unpack_fails` | function | `tests/bdd.py:86` | `def _unpack_fails()` |
| `_unpack_same` | function | `tests/bdd.py:65` | `def _unpack_same()` |
| `_valid_frame` | function | `tests/bdd.py:76` | `def _valid_frame()` |
| `deco` | function | `tests/bdd.py:27` | `def deco(fn)` |
| `find_step` | function | `tests/bdd.py:34` | `def find_step(text)` |
| `flush` | function | `tests/bdd.py:145` | `def flush()` |
| `main` | function | `tests/bdd.py:187` | `def main()` |
| `run_feature` | function | `tests/bdd.py:139` | `def run_feature(path)` |
| `step` | function | `tests/bdd.py:26` | `def step(pattern)` |
| `clear_pycache` | function | `tests/mutation.py:70` | `def clear_pycache()` |
| `main` | function | `tests/mutation.py:84` | `def main()` |
| `run` | function | `tests/mutation.py:78` | `def run(cmd)` |
| `check` | function | `tests/spec_check.py:20` | `def check(name, cond, detail)` |
| `main` | function | `tests/spec_check.py:26` | `def main()` |
| `Harness` | class | `tests/t_ww.py:117` | `class Harness` |
| `__init__` | method | `tests/t_ww.py:118` | `def __init__(self)` |
| `build_fixtures` | function | `tests/t_ww.py:80` | `def build_fixtures(work)` |
| `check` | method | `tests/t_ww.py:173` | `def check(self, name, cond, detail)` |
| `cleanup` | method | `tests/t_ww.py:123` | `def cleanup(self)` |
| `main` | function | `tests/t_ww.py:303` | `def main()` |
| `report` | method | `tests/t_ww.py:294` | `def report(self)` |
| `run` | method | `tests/t_ww.py:126` | `def run(self, tag, profile, c_mode, source, cvm, fake_cvm, bof)` |
| `t10_sample_mode` | method | `tests/t_ww.py:269` | `def t10_sample_mode(self)` |
| `t1_gate_lost` | method | `tests/t_ww.py:176` | `def t1_gate_lost(self)` |
| `t2_regions` | method | `tests/t_ww.py:185` | `def t2_regions(self)` |
| `t3_json_escape` | method | `tests/t_ww.py:190` | `def t3_json_escape(self)` |
| `t4_et_exec_reflect` | method | `tests/t_ww.py:203` | `def t4_et_exec_reflect(self)` |
| `t5_rw_to_rx` | method | `tests/t_ww.py:214` | `def t5_rw_to_rx(self)` |
| `t6_canary_scan` | method | `tests/t_ww.py:223` | `def t6_canary_scan(self)` |
| `t7_bof_gate_phase` | method | `tests/t_ww.py:233` | `def t7_bof_gate_phase(self)` |
| `t8_bof_data_write` | method | `tests/t_ww.py:246` | `def t8_bof_data_write(self)` |
| `t9_canary_contract` | method | `tests/t_ww.py:255` | `def t9_canary_contract(self)` |
| `write_exe` | function | `tests/t_ww.py:75` | `def write_exe(path, text)` |
| `CBeaconTests` | class | `tests/test_c_beacon.py:15` | `class CBeaconTests(TestCase)` |
| `_run` | method | `tests/test_c_beacon.py:26` | `def _run(self, command, extra)` |
| `setUp` | method | `tests/test_c_beacon.py:16` | `def setUp(self)` |
| `test_execute_compiles_in_memory` | method | `tests/test_c_beacon.py:59` | `def test_execute_compiles_in_memory(self)` |
| `test_id_roundtrip` | method | `tests/test_c_beacon.py:52` | `def test_id_roundtrip(self)` |
| `test_module_resident_across_commands` | method | `tests/test_c_beacon.py:72` | `def test_module_resident_across_commands(self)` |
| `CanaryTests` | class | `tests/test_canary.py:12` | `class CanaryTests(TestCase)` |
| `test_c_and_python_agree` | method | `tests/test_canary.py:35` | `def test_c_and_python_agree(self)` |
| `test_contract_shape` | method | `tests/test_canary.py:13` | `def test_contract_shape(self)` |
| `test_extra_segment_rejected` | method | `tests/test_canary.py:32` | `def test_extra_segment_rejected(self)` |
| `test_extract` | method | `tests/test_canary.py:22` | `def test_extract(self)` |
| `test_rejects_non_contract` | method | `tests/test_canary.py:18` | `def test_rejects_non_contract(self)` |
| `test_unique_nonce` | method | `tests/test_canary.py:27` | `def test_unique_nonce(self)` |
| `CollectorTests` | class | `tests/test_collector.py:20` | `class CollectorTests(TestCase)` |
| `test_backed_from_fd` | method | `tests/test_collector.py:40` | `def test_backed_from_fd(self)` |
| `test_openat_outside_run_dir_is_ignored` | method | `tests/test_collector.py:35` | `def test_openat_outside_run_dir_is_ignored(self)` |
| `test_parse_strace_events` | method | `tests/test_collector.py:21` | `def test_parse_strace_events(self)` |
| `ResidentModuleTests` | class | `tests/test_host.py:26` | `class ResidentModuleTests(TestCase)` |
| `test_compile_from_wwt1_and_resident_state` | method | `tests/test_host.py:27` | `def test_compile_from_wwt1_and_resident_state(self)` |
| `Handler` | class | `tests/test_lazyc2_link.py:57` | `class Handler(BaseHTTPRequestHandler)` |
| `LazyC2LinkTests` | class | `tests/test_lazyc2_link.py:13` | `class LazyC2LinkTests(TestCase)` |
| `MockLazyC2ServerTests` | class | `tests/test_lazyc2_link.py:48` | `class MockLazyC2ServerTests(TestCase)` |
| `do_POST` | method | `tests/test_lazyc2_link.py:58` | `def do_POST(self)` |
| `log_message` | method | `tests/test_lazyc2_link.py:66` | `def log_message(self)` |
| `test_envelope_matches_lazyc2_wire_format` | method | `tests/test_lazyc2_link.py:20` | `def test_envelope_matches_lazyc2_wire_format(self)` |
| `test_envelope_roundtrip` | method | `tests/test_lazyc2_link.py:14` | `def test_envelope_roundtrip(self)` |
| `test_key_loading` | method | `tests/test_lazyc2_link.py:36` | `def test_key_loading(self)` |
| `test_report_reaches_lazyc2_wire_protocol` | method | `tests/test_lazyc2_link.py:49` | `def test_report_reaches_lazyc2_wire_protocol(self)` |
| `ManifestTests` | class | `tests/test_manifest.py:25` | `class ManifestTests(TestCase)` |
| `test_merkle_root_is_order_independent` | method | `tests/test_manifest.py:37` | `def test_merkle_root_is_order_independent(self)` |
| `test_minimal_manifest_valid` | method | `tests/test_manifest.py:26` | `def test_minimal_manifest_valid(self)` |
| `test_pack_binding_detects_tamper` | method | `tests/test_manifest.py:42` | `def test_pack_binding_detects_tamper(self)` |
| `test_rejects_bad_profile` | method | `tests/test_manifest.py:29` | `def test_rejects_bad_profile(self)` |
| `test_rejects_missing_fields` | method | `tests/test_manifest.py:33` | `def test_rejects_missing_fields(self)` |
| `test_sign_verify_when_available` | method | `tests/test_manifest.py:59` | `def test_sign_verify_when_available(self)` |
| `NativeBeaconTests` | class | `tests/test_native_beacon.py:36` | `class NativeBeaconTests(TestCase)` |
| `_beacon` | method | `tests/test_native_beacon.py:44` | `def _beacon(self, port)` |
| `_free_port` | function | `tests/test_native_beacon.py:15` | `def _free_port()` |
| `_server` | function | `tests/test_native_beacon.py:21` | `def _server(port, key_hex)` |
| `setUp` | method | `tests/test_native_beacon.py:37` | `def setUp(self)` |
| `test_exit_command_reports_to_mock` | method | `tests/test_native_beacon.py:63` | `def test_exit_command_reports_to_mock(self)` |
| `test_hmac_signed_poll` | method | `tests/test_native_beacon.py:87` | `def test_hmac_signed_poll(self)` |
| `test_remote_payload_staged_in_memfd` | method | `tests/test_native_beacon.py:107` | `def test_remote_payload_staged_in_memfd(self)` |
| `test_unknown_command_is_rejected` | method | `tests/test_native_beacon.py:76` | `def test_unknown_command_is_rejected(self)` |
| `test_wrong_rat_key_is_visible` | method | `tests/test_native_beacon.py:97` | `def test_wrong_rat_key_is_visible(self)` |
| `ReportTests` | class | `tests/test_report.py:26` | `class ReportTests(TestCase)` |
| `test_matrix_markdown` | method | `tests/test_report.py:37` | `def test_matrix_markdown(self)` |
| `test_signals` | method | `tests/test_report.py:27` | `def test_signals(self)` |
| `RulePackTests` | class | `tests/test_rules.py:12` | `class RulePackTests(TestCase)` |
| `test_attack_layer_json` | method | `tests/test_rules.py:43` | `def test_attack_layer_json(self)` |
| `test_scenario_expected_detections_are_namespaced` | method | `tests/test_rules.py:49` | `def test_scenario_expected_detections_are_namespaced(self)` |
| `test_sigma_yaml_parses` | method | `tests/test_rules.py:18` | `def test_sigma_yaml_parses(self)` |
| `test_suricata_rules_have_real_magic` | method | `tests/test_rules.py:13` | `def test_suricata_rules_have_real_magic(self)` |
| `test_volatility_plugin_compiles` | method | `tests/test_rules.py:38` | `def test_volatility_plugin_compiles(self)` |
| `test_yara_compiles` | method | `tests/test_rules.py:30` | `def test_yara_compiles(self)` |
| `RunnerYamlTests` | class | `tests/test_runner.py:25` | `class RunnerYamlTests(TestCase)` |
| `test_fallback_agrees_with_loader_on_real_scenarios` | method | `tests/test_runner.py:40` | `def test_fallback_agrees_with_loader_on_real_scenarios(self)` |
| `test_fallback_fails_loudly_on_garbage` | method | `tests/test_runner.py:36` | `def test_fallback_fails_loudly_on_garbage(self)` |
| `test_fallback_parses_maps_sequences_and_block_scalars` | method | `tests/test_runner.py:26` | `def test_fallback_parses_maps_sequences_and_block_scalars(self)` |
| `TaskingTests` | class | `tests/test_tasking.py:17` | `class TaskingTests(TestCase)` |
| `test_aes_requires_key` | method | `tests/test_tasking.py:32` | `def test_aes_requires_key(self)` |
| `test_bad_magic` | method | `tests/test_tasking.py:36` | `def test_bad_magic(self)` |
| `test_c_interop_when_built` | method | `tests/test_tasking.py:45` | `def test_c_interop_when_built(self)` |
| `test_c_rejects_orig_zero_with_payload` | method | `tests/test_tasking.py:77` | `def test_c_rejects_orig_zero_with_payload(self)` |
| `test_c_unpack_interop_when_built` | method | `tests/test_tasking.py:57` | `def test_c_unpack_interop_when_built(self)` |
| `test_frame_roundtrip_all_modes` | method | `tests/test_tasking.py:24` | `def test_frame_roundtrip_all_modes(self)` |
| `test_lying_orig_rejected` | method | `tests/test_tasking.py:90` | `def test_lying_orig_rejected(self)` |
| `test_lzss_roundtrip` | method | `tests/test_tasking.py:18` | `def test_lzss_roundtrip(self)` |
| `test_truncated` | method | `tests/test_tasking.py:40` | `def test_truncated(self)` |
| `BenignSemanticsTests` | class | `tests/test_validate.py:21` | `class BenignSemanticsTests(TestCase)` |
| `_yaml_available` | function | `tests/test_validate.py:13` | `def _yaml_available()` |
| `test_expectations_cross_check_passes_when_supported` | method | `tests/test_validate.py:57` | `def test_expectations_cross_check_passes_when_supported(self)` |
| `test_expectations_cross_check_warns_without_signal` | method | `tests/test_validate.py:39` | `def test_expectations_cross_check_warns_without_signal(self)` |
| `test_precision_reported_with_and_without_known_fp` | method | `tests/test_validate.py:72` | `def test_precision_reported_with_and_without_known_fp(self)` |
| `test_sigma_fp_on_benign_profile_is_not_a_failure` | method | `tests/test_validate.py:22` | `def test_sigma_fp_on_benign_profile_is_not_a_failure(self)` |
| `MAX_COMMANDS` | macro | `tools/ww_mock_c2.c:16` | `#define MAX_COMMANDS` |
| `_GNU_SOURCE` | macro | `tools/ww_mock_c2.c:2` | `#define _GNU_SOURCE` |
| `key_from_spec` | function | `tools/ww_mock_c2.c:24` | `static int key_from_spec(const char *spec, uint8_t key[32])` |
| `main` | function | `tools/ww_mock_c2.c:110` | `int main(int argc, char **argv)` |
| `read_request` | function | `tools/ww_mock_c2.c:39` | `static int read_request(int fd, char *method, size_t mlen, char *path, size_t plen,              ...` |
| `respond` | function | `tools/ww_mock_c2.c:99` | `static void respond(int fd, int code, const char *body, size_t blen)` |
| `hexval` | function | `tools/ww_morph.c:4` | `static int hexval(int c)` |
| `main` | function | `tools/ww_morph.c:15` | `int main(int argc, char **argv)` |
| `_ensure_key` | function | `ww/cli.py:25` | `def _ensure_key(path)` |
| `_key` | function | `ww/cli.py:21` | `def _key(arg)` |
| `build_parser` | function | `ww/cli.py:176` | `def build_parser()` |
| `cmd_build` | function | `ww/cli.py:33` | `def cmd_build(args)` |
| `cmd_cbeacon` | function | `ww/cli.py:159` | `def cmd_cbeacon(argv)` |
| `cmd_collect` | function | `ww/cli.py:130` | `def cmd_collect(args)` |
| `cmd_keygen` | function | `ww/cli.py:49` | `def cmd_keygen(args)` |
| `cmd_lazyc2` | function | `ww/cli.py:139` | `def cmd_lazyc2(args)` |
| `cmd_pack` | function | `ww/cli.py:40` | `def cmd_pack(args)` |
| `cmd_ratkey` | function | `ww/cli.py:149` | `def cmd_ratkey(args)` |
| `cmd_report` | function | `ww/cli.py:105` | `def cmd_report(args)` |
| `cmd_run` | function | `ww/cli.py:63` | `def cmd_run(args)` |
| `cmd_validate` | function | `ww/cli.py:92` | `def cmd_validate(args)` |
| `cmd_verify` | function | `ww/cli.py:117` | `def cmd_verify(args)` |
| `main` | function | `ww/cli.py:251` | `def main(argv)` |
| `CollectResult` | class | `ww/collector.py:28` | `class CollectResult` |
| `_backed_from_fd` | function | `ww/collector.py:42` | `def _backed_from_fd(fd)` |
| `_read_pcap` | function | `ww/collector.py:132` | `def _read_pcap(path)` |
| `merged` | method | `ww/collector.py:37` | `def merged(self)` |
| `parse_strace` | function | `ww/collector.py:53` | `def parse_strace(text, t0_ns, run_dir)` |
| `run` | function | `ww/collector.py:191` | `def run(cmd, outdir, capture, iface, timeout, env)` |
| `CvmHost` | class | `ww/hostctl.py:26` | `class CvmHost` |
| `CvmHostError` | class | `ww/hostctl.py:22` | `class CvmHostError(RuntimeError)` |
| `__init__` | method | `ww/hostctl.py:29` | `def __init__(self, binary)` |
| `_read` | method | `ww/hostctl.py:47` | `def _read(self)` |
| `call` | method | `ww/hostctl.py:65` | `def call(self, slot, func, args)` |
| `compile_cvm` | function | `ww/hostctl.py:103` | `def compile_cvm(source, pack, emit)` |
| `drop` | method | `ww/hostctl.py:69` | `def drop(self, slot)` |
| `jit` | method | `ww/hostctl.py:72` | `def jit(self, slot, enabled)` |
| `list` | method | `ww/hostctl.py:75` | `def list(self)` |
| `load` | method | `ww/hostctl.py:62` | `def load(self, slot, data)` |
| `request` | method | `ww/hostctl.py:54` | `def request(self, line)` |
| `start` | method | `ww/hostctl.py:33` | `def start(self)` |
| `stop` | method | `ww/hostctl.py:89` | `def stop(self)` |
| `LazyC2Link` | class | `ww/lazyc2_link.py:137` | `class LazyC2Link` |
| `__init__` | method | `ww/lazyc2_link.py:138` | `def __init__(self, url, client_id, key, key_path, rat_key, verify_tls, timeout)` |
| `_cfb` | function | `ww/lazyc2_link.py:26` | `def _cfb()` |
| `_is_sealed` | function | `ww/lazyc2_link.py:65` | `def _is_sealed(value)` |
| `_load_payload_rat_key` | function | `ww/lazyc2_link.py:69` | `def _load_payload_rat_key(path)` |
| `_local_ips` | function | `ww/lazyc2_link.py:124` | `def _local_ips()` |
| `_request` | method | `ww/lazyc2_link.py:158` | `def _request(self, path, body, method)` |
| `decrypt` | function | `ww/lazyc2_link.py:42` | `def decrypt(body, key)` |
| `encrypt` | function | `ww/lazyc2_link.py:34` | `def encrypt(data, key)` |
| `load_key` | function | `ww/lazyc2_link.py:51` | `def load_key(path)` |
| `load_rat_key` | function | `ww/lazyc2_link.py:100` | `def load_rat_key(spec)` |
| `poll` | method | `ww/lazyc2_link.py:170` | `def poll(self)` |
| `report` | method | `ww/lazyc2_link.py:180` | `def report(self, command, output, extra)` |
| `report_manifest` | method | `ww/lazyc2_link.py:199` | `def report_manifest(self, manifest_path, command)` |
| `have_ssh_keygen` | function | `ww/manifest.py:162` | `def have_ssh_keygen()` |
| `keygen` | function | `ww/manifest.py:40` | `def keygen(key_path)` |
| `load_schema` | function | `ww/manifest.py:17` | `def load_schema()` |
| `merkle_root` | function | `ww/manifest.py:114` | `def merkle_root(leaves)` |
| `pack_binding` | function | `ww/manifest.py:142` | `def pack_binding(run_dir)` |
| `pack_files` | function | `ww/manifest.py:128` | `def pack_files(run_dir)` |
| `sha256_file` | function | `ww/manifest.py:101` | `def sha256_file(path)` |
| `sign` | function | `ww/manifest.py:60` | `def sign(path, key_path, namespace)` |
| `validate` | function | `ww/manifest.py:21` | `def validate(manifest)` |
| `verify` | function | `ww/manifest.py:77` | `def verify(path, allowed_signers, identity, namespace)` |
| `verify_pack` | function | `ww/manifest.py:147` | `def verify_pack(manifest, run_dir)` |
| `write` | function | `ww/manifest.py:31` | `def write(manifest, path)` |
| `_is_vdso` | function | `ww/report.py:24` | `def _is_vdso(ev_by_addr, addr)` |
| `matrix` | function | `ww/report.py:79` | `def matrix(run_dir)` |
| `signals` | function | `ww/report.py:29` | `def signals(man)` |
| `to_markdown` | function | `ww/report.py:88` | `def to_markdown(m)` |
| `Scenario` | class | `ww/runner.py:33` | `class Scenario` |
| `_fallback_yaml` | function | `ww/runner.py:59` | `def _fallback_yaml(text)` |
| `_scalar` | function | `ww/runner.py:107` | `def _scalar(v)` |
| `_simple_yaml` | function | `ww/runner.py:49` | `def _simple_yaml(text)` |
| `latest_run` | function | `ww/runner.py:434` | `def latest_run(scenario_id, artifacts_root)` |
| `load_key` | function | `ww/runner.py:145` | `def load_key(path)` |
| `load_scenario` | function | `ww/runner.py:119` | `def load_scenario(path)` |
| `manifests_in` | function | `ww/runner.py:442` | `def manifests_in(run_dir)` |
| `parse_block` | function | `ww/runner.py:68` | `def parse_block(i, indent)` |
| `profile_label` | function | `ww/runner.py:141` | `def profile_label(profile, c_mode)` |
| `run_benign_scenario` | function | `ww/runner.py:323` | `def run_benign_scenario(scenario, outroot, sign_key, capture, sample_ms, lazyc2_url, lazyc2_key)` |
| `run_host_scenario` | function | `ww/runner.py:258` | `def run_host_scenario(scenario, outroot, sign_key, capture, lazyc2_url, lazyc2_key)` |
| `run_profile` | function | `ww/runner.py:154` | `def run_profile(scenario, profile, c_mode, outdir, tasking_mode, key, sign_key, capture, lazyc2_url, lazyc2_key)` |
| `run_scenario` | function | `ww/runner.py:389` | `def run_scenario(scenario, outroot, tasking_mode, key, sign_key, profiles, c_modes, capture, lazyc2_url, lazyc2_key)` |
| `_BitReader` | class | `ww/tasking.py:52` | `class _BitReader` |
| `_BitWriter` | class | `ww/tasking.py:30` | `class _BitWriter` |
| `__init__` | method | `ww/tasking.py:31` | `def __init__(self)` |
| `__init__` | method | `ww/tasking.py:53` | `def __init__(self, data)` |
| `_aes_cfb_decrypt` | function | `ww/tasking.py:183` | `def _aes_cfb_decrypt(cipher, key, iv)` |
| `_aes_cfb_encrypt` | function | `ww/tasking.py:176` | `def _aes_cfb_encrypt(plain, key, iv)` |
| `_cfb` | function | `ww/tasking.py:168` | `def _cfb()` |
| `bit` | method | `ww/tasking.py:36` | `def bit(self, one)` |
| `bits` | method | `ww/tasking.py:59` | `def bits(self, n)` |
| `flush` | method | `ww/tasking.py:45` | `def flush(self)` |
| `lzss_decode` | function | `ww/tasking.py:133` | `def lzss_decode(data, outlen)` |
| `lzss_encode` | function | `ww/tasking.py:75` | `def lzss_encode(data)` |
| `pack` | function | `ww/tasking.py:190` | `def pack(data, mode, key)` |
| `unpack` | function | `ww/tasking.py:208` | `def unpack(frame, key)` |
| `Report` | class | `ww/validate.py:33` | `class Report` |
| `RuleResult` | class | `ww/validate.py:19` | `class RuleResult` |
| `_event_matches` | function | `ww/validate.py:180` | `def _event_matches(ev, selection)` |
| `_expected` | function | `ww/validate.py:101` | `def _expected(man, engine, rule)` |
| `_load_manifests` | function | `ww/validate.py:88` | `def _load_manifests(run_dir, scenario_id)` |
| `_normalized_events` | function | `ww/validate.py:209` | `def _normalized_events(man)` |
| `_suricata_content` | function | `ww/validate.py:284` | `def _suricata_content(rule_text)` |
| `add` | method | `ww/validate.py:36` | `def add(self, r)` |
| `as_dict` | method | `ww/validate.py:28` | `def as_dict(self)` |
| `failed` | method | `ww/validate.py:65` | `def failed(self)` |
| `run_validation` | function | `ww/validate.py:475` | `def run_validation(run_dir, scenario_id, rules_dir)` |
| `summary` | method | `ww/validate.py:39` | `def summary(self)` |
| `to_markdown` | method | `ww/validate.py:68` | `def to_markdown(self)` |
| `validate_canary_contract` | function | `ww/validate.py:379` | `def validate_canary_contract(manifests, report)` |
| `validate_expectations` | function | `ww/validate.py:412` | `def validate_expectations(manifests, report)` |
| `validate_other` | function | `ww/validate.py:352` | `def validate_other(manifests, report, rules_dir)` |
| `validate_pack` | function | `ww/validate.py:442` | `def validate_pack(manifests, report)` |
| `validate_schema` | function | `ww/validate.py:458` | `def validate_schema(manifests, report)` |
| `validate_sigma` | function | `ww/validate.py:245` | `def validate_sigma(manifests, report, rules_dir)` |
| `validate_suricata` | function | `ww/validate.py:307` | `def validate_suricata(manifests, report, rules_dir)` |
| `validate_yara` | function | `ww/validate.py:105` | `def validate_yara(manifests, report, rules_dir)` |
