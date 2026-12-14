#include "ww_tasking.h"

#include <stdlib.h>
#include <string.h>
#include <sys/random.h>

#include "aes_cfb.h"
#include "ww_lzss.h"

static uint32_t rd32(const uint8_t *p)
{
    return (uint32_t)p[0] | ((uint32_t)p[1] << 8) | ((uint32_t)p[2] << 16) | ((uint32_t)p[3] << 24);
}

static void wr32(uint8_t *p, uint32_t v)
{
    p[0] = (uint8_t)v;
    p[1] = (uint8_t)(v >> 8);
    p[2] = (uint8_t)(v >> 16);
    p[3] = (uint8_t)(v >> 24);
}

ssize_t ww_tasking_unpack(const uint8_t *frame, size_t flen, const uint8_t *key,
                          uint8_t *out, size_t outcap)
{
    uint8_t mode, ver;
    uint32_t plen, orig;
    const uint8_t *p;
    uint8_t *tmp = NULL;
    size_t n;

    if (flen < WW_TASKING_HDR || memcmp(frame, WW_TASKING_MAGIC, 4) != 0)
        return -1;
    mode = frame[4];
    ver = frame[5];
    if (ver != WW_TASKING_VERSION)
        return -1;
    plen = rd32(frame + 8);
    orig = rd32(frame + 12);
    if ((uint64_t)WW_TASKING_HDR + plen > flen)
        return -1;
    p = frame + WW_TASKING_HDR;
    if (mode == WW_MODE_AES || mode == WW_MODE_AES_LZSS) {
        int olen = 0;
        if (!key || plen < 16)
            return -1;
        tmp = aes256_cfb_decrypt(key, p, p + 16, plen - 16, &olen);
        if (!tmp || olen < 0)
            return -1;
        p = tmp;
        plen = (size_t)olen;
    }
    if (mode == WW_MODE_LZSS || mode == WW_MODE_AES_LZSS) {
        n = ww_lzss_decode(p, plen, out, outcap);
        if (n != orig) {
            if (tmp) {
                memset(tmp, 0, plen);
                free(tmp);
            }
            return -1;
        }
    } else if (mode == WW_MODE_AES) {
        if (plen > outcap) {
            free(tmp);
            return -1;
        }
        memcpy(out, p, plen);
        n = plen;
    } else {
        free(tmp);
        return -1;
    }
    if (tmp) {
        memset(tmp, 0, plen);
        free(tmp);
    }
    return (ssize_t)n;
}

size_t ww_tasking_pack(uint8_t mode, const uint8_t *in, size_t inlen, const uint8_t *key,
                       uint8_t *out, size_t outcap)
{
    size_t cap = inlen * 2 + 128;
    uint8_t *payload = malloc(cap);
    uint8_t *lz = NULL;
    size_t lzlen = 0;
    size_t plen = 0;
    uint32_t orig = (uint32_t)inlen;
    size_t total;

    if (!payload)
        return 0;
    if (mode == WW_MODE_LZSS || mode == WW_MODE_AES_LZSS) {
        lz = malloc(cap);
        if (!lz) {
            free(payload);
            return 0;
        }
        lzlen = inlen ? ww_lzss_encode(in, inlen, lz, cap) : 0;
        if (inlen && !lzlen) {
            free(lz);
            free(payload);
            return 0;
        }
    }
    if (mode == WW_MODE_LZSS) {
        memcpy(payload, lz, lzlen);
        plen = lzlen;
    } else if (mode == WW_MODE_AES || mode == WW_MODE_AES_LZSS) {
        int olen = 0;
        const uint8_t *src = (mode == WW_MODE_AES_LZSS) ? lz : in;
        size_t srclen = (mode == WW_MODE_AES_LZSS) ? lzlen : inlen;
        uint8_t *enc;
        if (!key || getrandom(payload, 16, 0) != 16) {
            free(lz);
            free(payload);
            return 0;
        }
        enc = aes256_cfb_encrypt(key, payload, src, srclen, &olen);
        if (!enc || olen < 0) {
            free(lz);
            free(payload);
            return 0;
        }
        memcpy(payload + 16, enc, (size_t)olen);
        plen = 16 + (size_t)olen;
        free(enc);
    } else {
        free(lz);
        free(payload);
        return 0;
    }
    total = WW_TASKING_HDR + plen;
    if (total > outcap) {
        free(lz);
        free(payload);
        return 0;
    }
    memcpy(out, WW_TASKING_MAGIC, 4);
    out[4] = mode;
    out[5] = WW_TASKING_VERSION;
    out[6] = 0;
    out[7] = 0;
    wr32(out + 8, (uint32_t)plen);
    wr32(out + 12, orig);
    memcpy(out + WW_TASKING_HDR, payload, plen);
    free(lz);
    free(payload);
    return total;
}
