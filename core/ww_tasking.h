#ifndef WW_TASKING_H
#define WW_TASKING_H

#include <stddef.h>
#include <stdint.h>
#include <sys/types.h>

#define WW_TASKING_MAGIC "WWT1"
#define WW_TASKING_HDR 16
#define WW_TASKING_VERSION 1

enum {
    WW_MODE_LZSS = 0,
    WW_MODE_AES = 1,
    WW_MODE_AES_LZSS = 2,
};

ssize_t ww_tasking_unpack(const uint8_t *frame, size_t flen, const uint8_t *key,
                          uint8_t *out, size_t outcap);
size_t ww_tasking_pack(uint8_t mode, const uint8_t *in, size_t inlen, const uint8_t *key,
                      uint8_t *out, size_t outcap);

#endif
