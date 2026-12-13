#ifndef WW_PIPELINE_H
#define WW_PIPELINE_H

#include <stddef.h>
#include <stdint.h>

struct ww_compile {
    uint8_t *src;
    size_t src_len;
    uint8_t *asm_text;
    size_t asm_len;
    uint8_t *cvm;
    size_t cvm_len;
    uint8_t *elf;
    size_t elf_len;
};

int ww_pipeline_compile(const uint8_t *src, size_t srclen, const char *minigcc,
                        const char *ld, struct ww_compile *out);
void ww_compile_free(struct ww_compile *c);

#endif
