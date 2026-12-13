#ifndef WW_LZSS_H
#define WW_LZSS_H

#include <stddef.h>
#include <stdint.h>

size_t ww_lzss_encode(const uint8_t *in, size_t inlen, uint8_t *out, size_t outcap);
size_t ww_lzss_decode(const uint8_t *in, size_t inlen, uint8_t *out, size_t outcap);
void ww_lzss_scrub(void);

#endif
