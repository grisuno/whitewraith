# API

## core/ww_beacon.c
Depends on: `core/ww_crypto.h`, `core/ww_http.h`, `core/ww_io.h`, `core/ww_loader.h`, `core/ww_pipeline.h`, `core/ww_slot.h`
- `on_signal` (function) `core/ww_beacon.c:77` `static void on_signal(int sig)`
- `now_ms` (function) `core/ww_beacon.c:83` `static unsigned long long now_ms(void)`
- `sleep_jitter` (function) `core/ww_beacon.c:90` `static void sleep_jitter(void)`
- `xor_apply` (function) `core/ww_beacon.c:103` `static void xor_apply(uint8_t *buf, size_t len)`
- `c2_poll` (function) `core/ww_beacon.c:110` `static int c2_poll(char **cmd_out)`
- `local_ips` (function) `core/ww_beacon.c:150` `static char *local_ips(void)`
- `c2_report` (function) `core/ww_beacon.c:178` `static int c2_report(const char *command, const char *output, const char *status)`
- `out_printf` (function) `core/ww_beacon.c:247` `static void out_printf(struct outbuf *o, const char *fmt, ...)`
- `compile_source` (function) `core/ww_beacon.c:266` `static int compile_source(const uint8_t *src, size_t len, uint8_t **cvm_out, size_t *cvm_len)`
- `op_execute` (function) `core/ww_beacon.c:281` `static int op_execute(const uint8_t *src, size_t len, struct outbuf *o)`
- `op_load` (function) `core/ww_beacon.c:309` `static int op_load(const char *slot, const uint8_t *src, size_t len, struct outbuf *o)`
- `capture_output` (function) `core/ww_beacon.c:330` `static void capture_output(FILE *cap, struct outbuf *o)`
- `op_bof` (function) `core/ww_beacon.c:344` `static int op_bof(const uint8_t *data, size_t len, struct outbuf *o)`
- `op_elf` (function) `core/ww_beacon.c:396` `static int op_elf(const uint8_t *data, size_t len, struct outbuf *o)`
- `setting_get` (function) `core/ww_beacon.c:438` `static const char *setting_get(const char *key)`
- `setting_set` (function) `core/ww_beacon.c:446` `static void setting_set(const char *key, const char *value)`
- `c2_add` (function) `core/ww_beacon.c:460` `static int c2_add(const char *url)`
- `dispatch` (function) `core/ww_beacon.c:469` `static int dispatch(const char *cmd, struct outbuf *o)`
- `usage` (function) `core/ww_beacon.c:651` `static void usage(const char *argv0)`
- `main` (function) `core/ww_beacon.c:660` `int main(int argc, char **argv)`

## core/ww_crypto.c
Depends on: `core/ww_crypto.h`, `core/ww_io.h`
- `hexval` (function) `core/ww_crypto.c:17` `static int hexval(int c)`
- `ww_hex_decode` (function) `core/ww_crypto.c:28` `uint8_t *ww_hex_decode(const char *hex, size_t *out_len)`
- `ww_b64_encode` (function) `core/ww_crypto.c:49` `char *ww_b64_encode(const uint8_t *in, size_t len)`
- `ww_b64_decode` (function) `core/ww_crypto.c:65` `uint8_t *ww_b64_decode(const char *in, size_t *out_len)`
- `ww_xor_apply` (function) `core/ww_crypto.c:91` `void ww_xor_apply(uint8_t *buf, size_t len, const uint8_t *key, size_t keylen)`
- `ww_key_load` (function) `core/ww_crypto.c:99` `int ww_key_load(const char *path, uint8_t key[32])`
- `ww_envelope_encrypt` (function) `core/ww_crypto.c:142` `char *ww_envelope_encrypt(const uint8_t key[32], const uint8_t *plain, size_t len)`
- `ww_envelope_decrypt` (function) `core/ww_crypto.c:167` `uint8_t *ww_envelope_decrypt(const uint8_t key[32], const char *b64, size_t *out_len)`
- `ww_hmac_sha256_hex` (function) `core/ww_crypto.c:186` `int ww_hmac_sha256_hex(const char *key, const uint8_t *data, size_t len, char *out,
             ...`
- `json_string` (function) `core/ww_crypto.c:202` `static int json_string(const char *json, const char *key, char *out, size_t outlen)`
- `aes_gcm_decrypt` (function) `core/ww_crypto.c:230` `static int aes_gcm_decrypt(const uint8_t key[32], const uint8_t *data, size_t len,
              ...`
- `ww_rat_key_resolve` (function) `core/ww_crypto.c:266` `int ww_rat_key_resolve(const char *spec, const char *aes_key_file, char *out, size_t outlen)`
- `ww_json_escape` (function) `core/ww_crypto.c:320` `void ww_json_escape(const char *in, char *out, size_t outlen)`

## core/ww_crypto.h
Imported by: `core/ww_beacon.c`, `core/ww_crypto.c`, `core/ww_http.c`, `tools/ww_mock_c2.c`
- `ww_hex_decode` (function) `core/ww_crypto.h:7` `uint8_t *ww_hex_decode(const char *hex, size_t *out_len);`
- `ww_b64_encode` (function) `core/ww_crypto.h:8` `char *ww_b64_encode(const uint8_t *in, size_t len);`
- `ww_b64_decode` (function) `core/ww_crypto.h:9` `uint8_t *ww_b64_decode(const char *in, size_t *out_len);`
- `ww_xor_apply` (function) `core/ww_crypto.h:10` `void ww_xor_apply(uint8_t *buf, size_t len, const uint8_t *key, size_t keylen);`
- `ww_key_load` (function) `core/ww_crypto.h:11` `int ww_key_load(const char *path, uint8_t key[32]);`
- `ww_envelope_encrypt` (function) `core/ww_crypto.h:12` `char *ww_envelope_encrypt(const uint8_t key[32], const uint8_t *plain, size_t len);`
- `ww_envelope_decrypt` (function) `core/ww_crypto.h:13` `uint8_t *ww_envelope_decrypt(const uint8_t key[32], const char *b64, size_t *out_len);`
- `ww_hmac_sha256_hex` (function) `core/ww_crypto.h:14` `int ww_hmac_sha256_hex(const char *key, const uint8_t *data, size_t len, char *out, size_t outlen);`
- `ww_json_escape` (function) `core/ww_crypto.h:16` `void ww_json_escape(const char *in, char *out, size_t outlen);`
- `ww_rat_key_resolve` (function) `core/ww_crypto.h:17` `int ww_rat_key_resolve(const char *spec, const char *aes_key_file, char *out, size_t outlen);`

## core/ww_host.c
Depends on: `core/ww_slot.h`
- `hexval` (function) `core/ww_host.c:18` `static int hexval(int c)`
- `hex_decode` (function) `core/ww_host.c:29` `static uint8_t *hex_decode(const char *hex, size_t *out_len)`
- `cmd_load` (function) `core/ww_host.c:50` `static void cmd_load(char *args)`
- `cmd_call` (function) `core/ww_host.c:85` `static void cmd_call(char *args)`
- `cmd_jit` (function) `core/ww_host.c:107` `static void cmd_jit(char *args)`
- `main` (function) `core/ww_host.c:124` `int main(void)`

## core/ww_http.c
Depends on: `core/ww_crypto.h`, `core/ww_http.h`
- `parse_url` (function) `core/ww_http.c:25` `static int parse_url(const char *u, struct url *out)`
- `tcp_connect` (function) `core/ww_http.c:76` `static int tcp_connect(const char *host, const char *port)`
- `io_write` (function) `core/ww_http.c:98` `static int io_write(SSL *ssl, int fd, const uint8_t *buf, size_t len)`
- `io_read` (function) `core/ww_http.c:112` `static ssize_t io_read(SSL *ssl, int fd, uint8_t *buf, size_t len)`
- `ww_http_request` (function) `core/ww_http.c:119` `int ww_http_request(const char *url_str, const char *method, const uint8_t *body,
               ...`

## core/ww_http.h
Imported by: `core/ww_beacon.c`, `core/ww_http.c`
- `ww_http_request` (function) `core/ww_http.h:13` `int ww_http_request(const char *url, const char *method, const uint8_t *body, size_t blen, const char *rat_key, int...`

## core/ww_io.c
Depends on: `core/ww_io.h`
- `ww_memfd_new` (function) `core/ww_io.c:14` `int ww_memfd_new(const char *name)`
- `ww_write_all` (function) `core/ww_io.c:19` `int ww_write_all(int fd, const void *buf, size_t len)`
- `ww_read_fd_all` (function) `core/ww_io.c:35` `uint8_t *ww_read_fd_all(int fd, size_t *out_len)`
- `ww_read_file` (function) `core/ww_io.c:73` `uint8_t *ww_read_file(const char *path, size_t *out_len)`

## core/ww_io.h
Imported by: `core/ww_beacon.c`, `core/ww_crypto.c`, `core/ww_io.c`, `core/ww_pipeline.c`
- `ww_memfd_new` (function) `core/ww_io.h:7` `int ww_memfd_new(const char *name);`
- `ww_write_all` (function) `core/ww_io.h:8` `int ww_write_all(int fd, const void *buf, size_t len);`
- `ww_read_fd_all` (function) `core/ww_io.h:9` `uint8_t *ww_read_fd_all(int fd, size_t *out_len);`
- `ww_read_file` (function) `core/ww_io.h:10` `uint8_t *ww_read_file(const char *path, size_t *out_len);`

## core/ww_jump.S
- `ww_elf_jump` (function) `core/ww_jump.S:4`

## core/ww_launch.c
Depends on: `core/ww_loader.h`, `core/ww_lzss.h`, `core/ww_tasking.h`
- `ww_execveat` (function) `core/ww_launch.c:39` `static int ww_execveat(int dirfd, const char *path, char *const argv[], char *const envp[],
     ...` -- if defined(__GLIBC__) && (__GLIBC__ < 2 || (__GLIBC__ == 2 && __GLIBC_MINOR__ < 34))
- `now_ns` (function) `core/ww_launch.c:75` `static uint64_t now_ns(void)`
- `ev` (function) `core/ww_launch.c:82` `static void ev(const char *fmt, ...)`
- `jesc` (function) `core/ww_launch.c:96` `static const char *jesc(const char *s)`
- `die` (function) `core/ww_launch.c:143` `static void die(const char *msg)`
- `memfd_new` (function) `core/ww_launch.c:149` `static int memfd_new(const char *name)`
- `write_all` (function) `core/ww_launch.c:157` `static void write_all(int fd, const void *buf, size_t len)`
- `read_fd_all` (function) `core/ww_launch.c:172` `static uint8_t *read_fd_all(int fd, size_t *out_len)`
- `read_file` (function) `core/ww_launch.c:205` `static uint8_t *read_file(const char *path, size_t *out_len)`
- `load_key` (function) `core/ww_launch.c:216` `static int load_key(const char *path, uint8_t key[32])`
- `canary_seg` (function) `core/ww_launch.c:260` `static int canary_seg(const char **p)`
- `canary_contract_ok` (function) `core/ww_launch.c:268` `static int canary_contract_ok(const char *t)`
- `find_canary` (function) `core/ww_launch.c:283` `static void find_canary(const uint8_t *src, size_t len)`
- `wait_child` (function) `core/ww_launch.c:311` `static int wait_child(pid_t pid, int *status)`
- `run_tool` (function) `core/ww_launch.c:322` `static int run_tool(char *const argv[], int stdout_fd, const char *stage)`
- `backed_kind` (function) `core/ww_launch.c:343` `static const char *backed_kind(const char *path)`
- `seen_region` (function) `core/ww_launch.c:360` `static int seen_region(struct seen *s, int *n, uintptr_t addr, const char *perms,
               ...`
- `seen_magic` (function) `core/ww_launch.c:378` `static int seen_magic(struct seen *s, int *n, uintptr_t addr, int kind)`
- `scan_should` (function) `core/ww_launch.c:392` `static int scan_should(struct seen *s, int *n, uintptr_t addr, int *done, size_t budget)`
- `scan_mark_done` (function) `core/ww_launch.c:415` `static void scan_mark_done(struct seen *s, int n, uintptr_t addr)`
- `memmem_find` (function) `core/ww_launch.c:424` `static long memmem_find(const uint8_t *hay, size_t hlen, const uint8_t *needle, size_t nlen)`
- `dump_mem` (function) `core/ww_launch.c:435` `static void dump_mem(const char *tag, pid_t pid, uintptr_t addr, const uint8_t *buf, size_t len,
...`
- `scan_region` (function) `core/ww_launch.c:457` `static void scan_region(int memfd, pid_t pid, uintptr_t start, size_t len, const char *perms,
   ...`
- `proc_alive` (function) `core/ww_launch.c:519` `static int proc_alive(pid_t pid)`
- `sample_child` (function) `core/ww_launch.c:540` `static int sample_child(pid_t pid, int expect_exec)`
- `wipe_canary` (function) `core/ww_launch.c:632` `static void wipe_canary(void)`
- `run_bof` (function) `core/ww_launch.c:640` `static int run_bof(const struct opts *o)`
- `spawn_profile` (function) `core/ww_launch.c:717` `static int spawn_profile(const struct opts *o, int cvm_fd, int elf_fd, pid_t *pid_out)`
- `run_sample` (function) `core/ww_launch.c:773` `static int run_sample(const struct opts *o)`
- `run_profile` (function) `core/ww_launch.c:803` `static int run_profile(const struct opts *o, int cvm_fd, int elf_fd)`
- `dump_artifact` (function) `core/ww_launch.c:848` `static void dump_artifact(const char *dir, const char *name, int fd)`
- `env_or` (function) `core/ww_launch.c:871` `static const char *env_or(const char *v, const char *name)`
- `usage` (function) `core/ww_launch.c:878` `static void usage(const char *argv0)`
- `main` (function) `core/ww_launch.c:891` `int main(int argc, char **argv)`

## core/ww_loader.c
Depends on: `core/ww_loader.h`
- `ww_now_ns` (function) `core/ww_loader.c:20` `static unsigned long ww_now_ns(void)`
- `range_ok` (function) `core/ww_loader.c:27` `static int range_ok(size_t off, size_t size, size_t len)`
- `read_fd_all` (function) `core/ww_loader.c:32` `static uint8_t *read_fd_all(int fd, size_t *out_len)`
- `ww_print` (function) `core/ww_loader.c:66` `static void ww_print(const char *s, int len)`
- `ww_read` (function) `core/ww_loader.c:80` `static int ww_read(char *buf, int len)`
- `ww_exit` (function) `core/ww_loader.c:85` `static void ww_exit(int code)`
- `ww_now_ns_export` (function) `core/ww_loader.c:90` `static unsigned long ww_now_ns_export(void)`
- `ww_bof_sym_lookup` (function) `core/ww_loader.c:108` `static uintptr_t ww_bof_sym_lookup(const char *name)`
- `ww_bof_release` (function) `core/ww_loader.c:116` `void ww_bof_release(struct ww_bof_ctx *ctx)`
- `ww_bof_load` (function) `core/ww_loader.c:128` `int ww_bof_load(uint8_t *img, size_t len, struct ww_bof_ctx *ctx)`
- `ww_bof_load_file` (function) `core/ww_loader.c:354` `int ww_bof_load_file(const char *path, struct ww_bof_ctx *ctx)`
- `ww_bof_invoke` (function) `core/ww_loader.c:370` `int ww_bof_invoke(struct ww_bof_ctx *ctx, int argc, char **argv)`
- `ww_elf_set_error` (function) `core/ww_loader.c:379` `static void ww_elf_set_error(const char *why)`
- `ww_elf_last_error` (function) `core/ww_loader.c:384` `const char *ww_elf_last_error(void)`
- `ww_elf_load` (function) `core/ww_loader.c:391` `int ww_elf_load(int fd, uintptr_t *entry_out, uintptr_t *sp_out)`

## core/ww_loader.h
Imported by: `core/ww_beacon.c`, `core/ww_launch.c`, `core/ww_loader.c`
- `ww_bof_release` (function) `core/ww_loader.h:16` `void ww_bof_release(struct ww_bof_ctx *ctx);`
- `ww_bof_load` (function) `core/ww_loader.h:17` `int ww_bof_load(uint8_t *img, size_t len, struct ww_bof_ctx *ctx);`
- `ww_bof_load_file` (function) `core/ww_loader.h:18` `int ww_bof_load_file(const char *path, struct ww_bof_ctx *ctx);`
- `ww_bof_invoke` (function) `core/ww_loader.h:19` `int ww_bof_invoke(struct ww_bof_ctx *ctx, int argc, char **argv);`
- `ww_elf_load` (function) `core/ww_loader.h:21` `int ww_elf_load(int fd, uintptr_t *entry_out, uintptr_t *sp_out);`
- `ww_elf_last_error` (function) `core/ww_loader.h:22` `const char *ww_elf_last_error(void);`
- `ww_elf_jump` (function) `core/ww_loader.h:23` `void ww_elf_jump(uintptr_t entry, uintptr_t sp) __attribute__((noreturn));`

## core/ww_lzss.c
Depends on: `core/ww_lzss.h`
- `bw_bit` (function) `core/ww_lzss.c:20` `static void bw_bit(bitw *w, int one)`
- `bw_flush` (function) `core/ww_lzss.c:35` `static void bw_flush(bitw *w)`
- `ww_lzss_encode` (function) `core/ww_lzss.c:47` `size_t ww_lzss_encode(const uint8_t *in, size_t inlen, uint8_t *out, size_t outcap)`
- `br_bit` (function) `core/ww_lzss.c:122` `static int br_bit(bitr *r, int n)`
- `ww_lzss_scrub` (function) `core/ww_lzss.c:142` `void ww_lzss_scrub(void)`
- `ww_lzss_decode` (function) `core/ww_lzss.c:147` `size_t ww_lzss_decode(const uint8_t *in, size_t inlen, uint8_t *out, size_t outcap)`

## core/ww_lzss.h
Imported by: `core/ww_launch.c`, `core/ww_lzss.c`, `core/ww_tasking.c`
- `ww_lzss_encode` (function) `core/ww_lzss.h:7` `size_t ww_lzss_encode(const uint8_t *in, size_t inlen, uint8_t *out, size_t outcap);`
- `ww_lzss_decode` (function) `core/ww_lzss.h:8` `size_t ww_lzss_decode(const uint8_t *in, size_t inlen, uint8_t *out, size_t outcap);`
- `ww_lzss_scrub` (function) `core/ww_lzss.h:9` `void ww_lzss_scrub(void);`

## core/ww_pipeline.c
Depends on: `core/ww_io.h`, `core/ww_pipeline.h`
- `wait_child` (function) `core/ww_pipeline.c:17` `static int wait_child(pid_t pid, int *status)`
- `run_tool` (function) `core/ww_pipeline.c:28` `static int run_tool(char *const argv[], int stdout_fd)`
- `run_ld` (function) `core/ww_pipeline.c:47` `static int run_ld(const char *ld, const char *fmt, int in_fd, int out_fd)`
- `ww_pipeline_compile` (function) `core/ww_pipeline.c:64` `int ww_pipeline_compile(const uint8_t *src, size_t srclen, const char *minigcc,
                 ...`
- `ww_compile_free` (function) `core/ww_pipeline.c:116` `void ww_compile_free(struct ww_compile *c)`

## core/ww_pipeline.h
Imported by: `core/ww_beacon.c`, `core/ww_pipeline.c`
- `ww_pipeline_compile` (function) `core/ww_pipeline.h:18` `int ww_pipeline_compile(const uint8_t *src, size_t srclen, const char *minigcc, const char *ld, struct ww_compile *out);`
- `ww_compile_free` (function) `core/ww_pipeline.h:20` `void ww_compile_free(struct ww_compile *c);`

## core/ww_slot.c
Depends on: `core/ww_slot.h`
- `func_name` (function) `core/ww_slot.c:14` `static const char *func_name(CvmState *vm, uint32_t idx)`
- `resolve_func` (function) `core/ww_slot.c:25` `static int resolve_func(CvmState *vm, const char *name, uint32_t *out)`
- `data_r64` (function) `core/ww_slot.c:46` `static uint64_t data_r64(CvmState *vm, size_t off)`
- `data_w64` (function) `core/ww_slot.c:54` `static void data_w64(CvmState *vm, size_t off, uint64_t v)`
- `ensure_guest_stack` (function) `core/ww_slot.c:60` `static void ensure_guest_stack(CvmState *vm)`
- `reset_frames` (function) `core/ww_slot.c:82` `static void reset_frames(CvmState *vm)`
- `call_func` (function) `core/ww_slot.c:91` `static int call_func(CvmState *vm, uint32_t idx, int argc, uint64_t *args, int64_t *ret)`
- `ww_slot_find` (function) `core/ww_slot.c:128` `struct ww_slot *ww_slot_find(struct ww_slot *slots, int max, const char *name)`
- `free_slot` (function) `core/ww_slot.c:136` `static struct ww_slot *free_slot(struct ww_slot *slots, int max)`
- `ww_slot_load` (function) `core/ww_slot.c:144` `int ww_slot_load(struct ww_slot *slots, int max, const char *name, const uint8_t *data,
         ...`
- `ww_slot_call` (function) `core/ww_slot.c:172` `int ww_slot_call(struct ww_slot *slots, int max, const char *name, const char *func, int argc,
  ...`
- `ww_slot_drop` (function) `core/ww_slot.c:219` `int ww_slot_drop(struct ww_slot *slots, int max, const char *name)`
- `ww_slot_destroy_all` (function) `core/ww_slot.c:229` `void ww_slot_destroy_all(struct ww_slot *slots, int max)`
- `ww_slot_list` (function) `core/ww_slot.c:238` `int ww_slot_list(struct ww_slot *slots, int max, FILE *out)`

## core/ww_slot.h
Imported by: `core/ww_beacon.c`, `core/ww_host.c`, `core/ww_slot.c`
- `ww_slot_find` (function) `core/ww_slot.h:18` `struct ww_slot *ww_slot_find(struct ww_slot *slots, int max, const char *name);`
- `ww_slot_load` (function) `core/ww_slot.h:19` `int ww_slot_load(struct ww_slot *slots, int max, const char *name, const uint8_t *data, size_t len, char *err...`
- `ww_slot_call` (function) `core/ww_slot.h:21` `int ww_slot_call(struct ww_slot *slots, int max, const char *name, const char *func, int argc, uint64_t *args...`
- `ww_slot_drop` (function) `core/ww_slot.h:23` `int ww_slot_drop(struct ww_slot *slots, int max, const char *name);`
- `ww_slot_destroy_all` (function) `core/ww_slot.h:24` `void ww_slot_destroy_all(struct ww_slot *slots, int max);`
- `ww_slot_list` (function) `core/ww_slot.h:25` `int ww_slot_list(struct ww_slot *slots, int max, FILE *out);`

## core/ww_tasking.c
Depends on: `core/ww_lzss.h`, `core/ww_tasking.h`
- `rd32` (function) `core/ww_tasking.c:10` `static uint32_t rd32(const uint8_t *p)`
- `wr32` (function) `core/ww_tasking.c:15` `static void wr32(uint8_t *p, uint32_t v)`
- `ww_tasking_unpack` (function) `core/ww_tasking.c:23` `ssize_t ww_tasking_unpack(const uint8_t *frame, size_t flen, const uint8_t *key,
                ...`
- `ww_tasking_pack` (function) `core/ww_tasking.c:80` `size_t ww_tasking_pack(uint8_t mode, const uint8_t *in, size_t inlen, const uint8_t *key,
       ...`

## core/ww_tasking.h
Imported by: `core/ww_launch.c`, `core/ww_tasking.c`
- `ww_tasking_unpack` (function) `core/ww_tasking.h:18` `ssize_t ww_tasking_unpack(const uint8_t *frame, size_t flen, const uint8_t *key, uint8_t *out, size_t outcap);`
- `ww_tasking_pack` (function) `core/ww_tasking.h:20` `size_t ww_tasking_pack(uint8_t mode, const uint8_t *in, size_t inlen, const uint8_t *key, uint8_t *out, size_t outcap);`

## deploy.sh
- `ensure_pkg` (function) `deploy.sh:22` -- Install or update one package (best effort: works offline with current versions, on PEP 668 systems, and before the...

## oracle/canary.py
- `new_canary` (function) `oracle/canary.py:13` `def new_canary(scenario, profile, nonce)` -- Build one canary token: WW-CANARY-<scenario>-<profile>-<nonce8>.
- `extract` (function) `oracle/canary.py:19` `def extract(text)` -- Return every canary-looking token in text, deduplicated, in order.
- `validate` (function) `oracle/canary.py:29` `def validate(token)` -- Check the frozen contract shape (uppercase scenario/profile, hex nonce).

## rules/volatility/ww_cvm_scan.py
- `WWCvmScan.get_requirements` (method) `rules/volatility/ww_cvm_scan.py:27` `def get_requirements(cls)`
- `WWCvmScan.run` (method) `rules/volatility/ww_cvm_scan.py:66` `def run(self)`

## scenarios/S01_compile_on_victim/payload.c
- `main` (function) `scenarios/S01_compile_on_victim/payload.c:4` `int main(void)`

## scenarios/S02_encrypted_tasking/payload.c
- `main` (function) `scenarios/S02_encrypted_tasking/payload.c:4` `int main(void)`

## scenarios/S09_frosty_bridge/component.py
- `morph` (function) `scenarios/S09_frosty_bridge/component.py:25` `def morph(text, guid)`
- `jline` (function) `scenarios/S09_frosty_bridge/component.py:30` `def jline()`
- `main` (function) `scenarios/S09_frosty_bridge/component.py:46` `def main(role, name, guid)`
- `note` (function) `scenarios/S09_frosty_bridge/component.py:53` `def note(kind, payload)`

## scenarios/_template/payload.c
- `main` (function) `scenarios/_template/payload.c:4` `int main(void)`

## tools/ww_morph.c
- `hexval` (function) `tools/ww_morph.c:4` `static int hexval(int c)`
- `main` (function) `tools/ww_morph.c:15` `int main(int argc, char **argv)`

## ww/cli.py
Depends on: `ww/lazyc2_link.py`
- `cmd_build` (function) `ww/cli.py:33` `def cmd_build(args)`
- `cmd_pack` (function) `ww/cli.py:40` `def cmd_pack(args)`
- `cmd_keygen` (function) `ww/cli.py:49` `def cmd_keygen(args)`
- `cmd_run` (function) `ww/cli.py:63` `def cmd_run(args)`
- `cmd_validate` (function) `ww/cli.py:92` `def cmd_validate(args)`
- `cmd_report` (function) `ww/cli.py:105` `def cmd_report(args)`
- `cmd_verify` (function) `ww/cli.py:117` `def cmd_verify(args)`
- `cmd_collect` (function) `ww/cli.py:130` `def cmd_collect(args)`
- `cmd_lazyc2` (function) `ww/cli.py:139` `def cmd_lazyc2(args)`
- `cmd_ratkey` (function) `ww/cli.py:149` `def cmd_ratkey(args)`
- `cmd_cbeacon` (function) `ww/cli.py:159` `def cmd_cbeacon(argv)`
- `build_parser` (function) `ww/cli.py:176` `def build_parser()`
- `main` (function) `ww/cli.py:251` `def main(argv)`

## ww/collector.py
- `CollectResult.merged` (method) `ww/collector.py:37` `def merged(self)`
- `parse_strace` (function) `ww/collector.py:53` `def parse_strace(text, t0_ns, run_dir)`
- `run` (function) `ww/collector.py:191` `def run(cmd, outdir, capture, iface, timeout, env)` -- Run the launcher under strace and collect every observable event.

## ww/hostctl.py
Imported by: `tests/test_host.py`
- `CvmHost.__init__` (method) `ww/hostctl.py:29` `def __init__(self, binary)`
- `CvmHost.start` (method) `ww/hostctl.py:33` `def start(self)`
- `CvmHost.request` (method) `ww/hostctl.py:54` `def request(self, line)`
- `CvmHost.load` (method) `ww/hostctl.py:62` `def load(self, slot, data)`
- `CvmHost.call` (method) `ww/hostctl.py:65` `def call(self, slot, func, args)`
- `CvmHost.drop` (method) `ww/hostctl.py:69` `def drop(self, slot)`
- `CvmHost.jit` (method) `ww/hostctl.py:72` `def jit(self, slot, enabled)`
- `CvmHost.list` (method) `ww/hostctl.py:75` `def list(self)`
- `CvmHost.stop` (method) `ww/hostctl.py:89` `def stop(self)`
- `compile_cvm` (function) `ww/hostctl.py:103` `def compile_cvm(source, pack, emit)` -- Compile C source to CVM in memory; returns the module bytes.

## ww/lazyc2_link.py
Imported by: `ww/cli.py`, `ww/runner.py`
- `encrypt` (function) `ww/lazyc2_link.py:34` `def encrypt(data, key)`
- `decrypt` (function) `ww/lazyc2_link.py:42` `def decrypt(body, key)`
- `load_key` (function) `ww/lazyc2_link.py:51` `def load_key(path)`
- `load_rat_key` (function) `ww/lazyc2_link.py:100` `def load_rat_key(spec)` -- Resolve a rat key: literal, @payload.json, or WW_LAZYC2_RAT_KEY.
- `LazyC2Link.__init__` (method) `ww/lazyc2_link.py:138` `def __init__(self, url, client_id, key, key_path, rat_key, verify_tls, timeout)`
- `LazyC2Link.poll` (method) `ww/lazyc2_link.py:170` `def poll(self)` -- Fetch and decrypt the next queued command, if any.
- `LazyC2Link.report` (method) `ww/lazyc2_link.py:180` `def report(self, command, output, extra)` -- Send one report through the classic beacon channel.
- `LazyC2Link.report_manifest` (method) `ww/lazyc2_link.py:199` `def report_manifest(self, manifest_path, command)`

## ww/manifest.py
- `load_schema` (function) `ww/manifest.py:17` `def load_schema()`
- `validate` (function) `ww/manifest.py:21` `def validate(manifest)` -- Return a list of schema errors (empty when valid).
- `write` (function) `ww/manifest.py:31` `def write(manifest, path)`
- `keygen` (function) `ww/manifest.py:40` `def keygen(key_path)` -- Create an ed25519 signing key plus an allowed_signers file (idempotent).
- `sign` (function) `ww/manifest.py:60` `def sign(path, key_path, namespace)` -- Detach-sign a manifest: produces <path>.sig next to it.
- `verify` (function) `ww/manifest.py:77` `def verify(path, allowed_signers, identity, namespace)` -- Verify a detached signature against an allowed_signers file.
- `sha256_file` (function) `ww/manifest.py:101` `def sha256_file(path)`
- `merkle_root` (function) `ww/manifest.py:114` `def merkle_root(leaves)` -- sha256 binary Merkle root over sorted hex leaf digests.
- `pack_files` (function) `ww/manifest.py:128` `def pack_files(run_dir)` -- Hash every raw evidence file in a run directory (manifest/signature excluded).
- `pack_binding` (function) `ww/manifest.py:142` `def pack_binding(run_dir)`
- `verify_pack` (function) `ww/manifest.py:147` `def verify_pack(manifest, run_dir)` -- Return pack-binding errors: missing, modified or unbound evidence files.
- `have_ssh_keygen` (function) `ww/manifest.py:162` `def have_ssh_keygen()`

## ww/report.py
- `signals` (function) `ww/report.py:29` `def signals(man)`
- `matrix` (function) `ww/report.py:79` `def matrix(run_dir)`
- `to_markdown` (function) `ww/report.py:88` `def to_markdown(m)`

## ww/runner.py
Depends on: `ww/lazyc2_link.py`
Imported by: `tests/spec_check.py`
- `parse_block` (function) `ww/runner.py:68` `def parse_block(i, indent)`
- `load_scenario` (function) `ww/runner.py:119` `def load_scenario(path)`
- `profile_label` (function) `ww/runner.py:141` `def profile_label(profile, c_mode)`
- `load_key` (function) `ww/runner.py:145` `def load_key(path)`
- `run_profile` (function) `ww/runner.py:154` `def run_profile(scenario, profile, c_mode, outdir, tasking_mode, key, sign_key, capture, lazyc2_url, lazyc2_key)`
- `run_host_scenario` (function) `ww/runner.py:258` `def run_host_scenario(scenario, outroot, sign_key, capture, lazyc2_url, lazyc2_key)`
- `run_benign_scenario` (function) `ww/runner.py:323` `def run_benign_scenario(scenario, outroot, sign_key, capture, sample_ms, lazyc2_url, lazyc2_key)` -- Sample a benign workload with the same sampler: a negative corpus for the rule pack.
- `run_scenario` (function) `ww/runner.py:389` `def run_scenario(scenario, outroot, tasking_mode, key, sign_key, profiles, c_modes, capture, lazyc2_url, lazyc2_key)`
- `latest_run` (function) `ww/runner.py:434` `def latest_run(scenario_id, artifacts_root)`
- `manifests_in` (function) `ww/runner.py:442` `def manifests_in(run_dir)`

## ww/tasking.py
- `_BitWriter.__init__` (method) `ww/tasking.py:31` `def __init__(self)`
- `_BitWriter.bit` (method) `ww/tasking.py:36` `def bit(self, one)`
- `_BitWriter.flush` (method) `ww/tasking.py:45` `def flush(self)`
- `_BitReader.__init__` (method) `ww/tasking.py:53` `def __init__(self, data)`
- `_BitReader.bits` (method) `ww/tasking.py:59` `def bits(self, n)`
- `lzss_encode` (function) `ww/tasking.py:75` `def lzss_encode(data)`
- `lzss_decode` (function) `ww/tasking.py:133` `def lzss_decode(data, outlen)`
- `pack` (function) `ww/tasking.py:190` `def pack(data, mode, key)`
- `unpack` (function) `ww/tasking.py:208` `def unpack(frame, key)`

## ww/validate.py
- `RuleResult.as_dict` (method) `ww/validate.py:28` `def as_dict(self)`
- `Report.add` (method) `ww/validate.py:36` `def add(self, r)`
- `Report.summary` (method) `ww/validate.py:39` `def summary(self)`
- `Report.failed` (method) `ww/validate.py:65` `def failed(self)`
- `Report.to_markdown` (method) `ww/validate.py:68` `def to_markdown(self)`
- `validate_yara` (function) `ww/validate.py:105` `def validate_yara(manifests, report, rules_dir)`
- `validate_sigma` (function) `ww/validate.py:245` `def validate_sigma(manifests, report, rules_dir)`
- `validate_suricata` (function) `ww/validate.py:307` `def validate_suricata(manifests, report, rules_dir)`
- `validate_other` (function) `ww/validate.py:352` `def validate_other(manifests, report, rules_dir)`
- `validate_canary_contract` (function) `ww/validate.py:379` `def validate_canary_contract(manifests, report)`
- `validate_expectations` (function) `ww/validate.py:412` `def validate_expectations(manifests, report)` -- Cross-check hand-authored expected_detections against measured signals.
- `validate_pack` (function) `ww/validate.py:442` `def validate_pack(manifests, report)`
- `validate_schema` (function) `ww/validate.py:458` `def validate_schema(manifests, report)`
- `run_validation` (function) `ww/validate.py:475` `def run_validation(run_dir, scenario_id, rules_dir)`
