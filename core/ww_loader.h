#ifndef WW_LOADER_H
#define WW_LOADER_H

#include <stddef.h>
#include <stdint.h>

struct ww_bof_ctx {
    size_t len;
    uint8_t *img;
    uint8_t *map;
    size_t maplen;
    size_t *sec_off;
    uintptr_t entry;
};

void ww_bof_release(struct ww_bof_ctx *ctx);
int ww_bof_load(uint8_t *img, size_t len, struct ww_bof_ctx *ctx);
int ww_bof_load_file(const char *path, struct ww_bof_ctx *ctx);
int ww_bof_invoke(struct ww_bof_ctx *ctx, int argc, char **argv);

int ww_elf_load(int fd, uintptr_t *entry_out, uintptr_t *sp_out);
const char *ww_elf_last_error(void);
void ww_elf_jump(uintptr_t entry, uintptr_t sp) __attribute__((noreturn));

#endif
