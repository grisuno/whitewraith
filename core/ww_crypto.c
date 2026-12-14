#ifndef _GNU_SOURCE
#define _GNU_SOURCE
#endif

#include "ww_crypto.h"

#include <openssl/evp.h>
#include <openssl/hmac.h>
#include <openssl/rand.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "aes_cfb.h"
#include "ww_io.h"

static int hexval(int c)
{
    if (c >= '0' && c <= '9')
        return c - '0';
    if (c >= 'a' && c <= 'f')
        return c - 'a' + 10;
    if (c >= 'A' && c <= 'F')
        return c - 'A' + 10;
    return -1;
}

uint8_t *ww_hex_decode(const char *hex, size_t *out_len)
{
    size_t n = strlen(hex);
    uint8_t *buf;
    if ((n & 1) || !n)
        return NULL;
    buf = malloc(n / 2);
    if (!buf)
        return NULL;
    for (size_t i = 0; i < n / 2; i++) {
        int hi = hexval(hex[i * 2]), lo = hexval(hex[i * 2 + 1]);
        if (hi < 0 || lo < 0) {
            free(buf);
            return NULL;
        }
        buf[i] = (uint8_t)((hi << 4) | lo);
    }
    *out_len = n / 2;
    return buf;
}

char *ww_b64_encode(const uint8_t *in, size_t len)
{
    size_t cap = 4 * ((len + 2) / 3) + 1;
    char *out = malloc(cap);
    int n;
    if (!out)
        return NULL;
    n = EVP_EncodeBlock((unsigned char *)out, in, (int)len);
    if (n < 0) {
        free(out);
        return NULL;
    }
    out[n] = 0;
    return out;
}

uint8_t *ww_b64_decode(const char *in, size_t *out_len)
{
    size_t len = strlen(in);
    size_t cap = len / 4 * 3 + 3;
    uint8_t *out;
    int n, pad = 0;
    while (len && (in[len - 1] == '\n' || in[len - 1] == '\r' || in[len - 1] == ' '))
        len--;
    if (!len)
        return NULL;
    out = malloc(cap);
    if (!out)
        return NULL;
    n = EVP_DecodeBlock(out, (const unsigned char *)in, (int)len);
    if (n < 0) {
        free(out);
        return NULL;
    }
    if (in[len - 1] == '=')
        pad++;
    if (len >= 2 && in[len - 2] == '=')
        pad++;
    *out_len = (size_t)n - (size_t)pad;
    return out;
}

void ww_xor_apply(uint8_t *buf, size_t len, const uint8_t *key, size_t keylen)
{
    if (!keylen)
        return;
    for (size_t i = 0; i < len; i++)
        buf[i] ^= key[i % keylen];
}

int ww_key_load(const char *path, uint8_t key[32])
{
    size_t len = 0;
    uint8_t *buf = ww_read_file(path, &len);
    int rc = -1;
    if (!buf)
        return -1;
    if (len == 32) {
        memcpy(key, buf, 32);
        rc = 0;
    } else {
        char *hex = malloc(len + 1);
        if (hex) {
            char *s = hex;
            size_t hlen;
            memcpy(hex, buf, len);
            hex[len] = 0;
            while (*s == ' ' || *s == '\n' || *s == '\t' || *s == '\r')
                s++;
            hlen = strlen(s);
            while (hlen && (s[hlen - 1] == ' ' || s[hlen - 1] == '\n' || s[hlen - 1] == '\t' ||
                            s[hlen - 1] == '\r'))
                s[--hlen] = 0;
            if (hlen == 64) {
                rc = 0;
                for (int i = 0; i < 32; i++) {
                    unsigned v;
                    if (sscanf(s + i * 2, "%2x", &v) != 1) {
                        rc = -1;
                        break;
                    }
                    key[i] = (uint8_t)v;
                }
            }
            explicit_bzero(hex, len + 1);
            free(hex);
        }
    }
    explicit_bzero(buf, len);
    free(buf);
    return rc;
}

char *ww_envelope_encrypt(const uint8_t key[32], const uint8_t *plain, size_t len)
{
    uint8_t iv[16];
    int olen = 0;
    uint8_t *ct, *raw;
    char *b64;
    if (RAND_bytes(iv, sizeof(iv)) != 1)
        return NULL;
    ct = aes256_cfb_encrypt(key, iv, plain, len, &olen);
    if (!ct || olen < 0)
        return NULL;
    raw = malloc(16 + (size_t)olen);
    if (!raw) {
        free(ct);
        return NULL;
    }
    memcpy(raw, iv, 16);
    memcpy(raw + 16, ct, (size_t)olen);
    b64 = ww_b64_encode(raw, 16 + (size_t)olen);
    memset(raw, 0, 16 + (size_t)olen);
    free(raw);
    free(ct);
    return b64;
}

uint8_t *ww_envelope_decrypt(const uint8_t key[32], const char *b64, size_t *out_len)
{
    uint8_t *raw, *pt;
    size_t rawlen = 0;
    int olen = 0;
    raw = ww_b64_decode(b64, &rawlen);
    if (!raw || rawlen < 17) {
        free(raw);
        return NULL;
    }
    pt = aes256_cfb_decrypt(key, raw, raw + 16, rawlen - 16, &olen);
    memset(raw, 0, rawlen);
    free(raw);
    if (!pt || olen < 0)
        return NULL;
    *out_len = (size_t)olen;
    return pt;
}

int ww_hmac_sha256_hex(const char *key, const uint8_t *data, size_t len, char *out,
                      size_t outlen)
{
    unsigned char md[EVP_MAX_MD_SIZE];
    unsigned int mdlen = 0;
    if (!key || outlen < 65)
        return -1;
    if (!HMAC(EVP_sha256(), key, (int)strlen(key), data ? data : (const uint8_t *)"", len, md,
              &mdlen))
        return -1;
    for (unsigned i = 0; i < mdlen; i++)
        sprintf(out + i * 2, "%02x", md[i]);
    out[mdlen * 2] = 0;
    return 0;
}

static int json_string(const char *json, const char *key, char *out, size_t outlen)
{
    char pat[128];
    const char *p, *q;
    size_t k = 0;
    snprintf(pat, sizeof(pat), "\"%s\"", key);
    p = strstr(json, pat);
    if (!p)
        return -1;
    p = strchr(p + strlen(pat), ':');
    if (!p)
        return -1;
    p++;
    while (*p == ' ' || *p == '\t')
        p++;
    if (*p != '"')
        return -1;
    p++;
    q = p;
    while (*q && *q != '"' && k + 1 < outlen) {
        if (*q == '\\' && q[1])
            q++;
        out[k++] = *q++;
    }
    out[k] = 0;
    return *q == '"' ? 0 : -1;
}

static int aes_gcm_decrypt(const uint8_t key[32], const uint8_t *data, size_t len,
                           uint8_t **plain_out, size_t *plain_len)
{
    const uint8_t *nonce = data;
    const uint8_t *ct = data + 12;
    size_t ctlen = len - 12 - 16;
    const uint8_t *tag = data + len - 16;
    EVP_CIPHER_CTX *ctx = EVP_CIPHER_CTX_new();
    uint8_t *plain = malloc(ctlen + 1);
    int outl = 0, flen = 0, ok = 0;
    if (!ctx || !plain)
        goto done;
    if (EVP_DecryptInit_ex(ctx, EVP_aes_256_gcm(), NULL, NULL, NULL) != 1)
        goto done;
    if (EVP_CIPHER_CTX_ctrl(ctx, EVP_CTRL_GCM_SET_IVLEN, 12, NULL) != 1)
        goto done;
    if (EVP_DecryptInit_ex(ctx, NULL, NULL, key, nonce) != 1)
        goto done;
    if (ctlen && EVP_DecryptUpdate(ctx, plain, &outl, ct, (int)ctlen) != 1)
        goto done;
    if (EVP_CIPHER_CTX_ctrl(ctx, EVP_CTRL_GCM_SET_TAG, 16, (void *)tag) != 1)
        goto done;
    if (EVP_DecryptFinal_ex(ctx, plain + outl, &flen) != 1)
        goto done;
    plain[outl + flen] = 0;
    *plain_out = plain;
    *plain_len = (size_t)(outl + flen);
    plain = NULL;
    ok = 1;
done:
    free(plain);
    if (ctx)
        EVP_CIPHER_CTX_free(ctx);
    return ok ? 0 : -1;
}

int ww_rat_key_resolve(const char *spec, const char *aes_key_file, char *out, size_t outlen)
{
    static const char marker[] = "TEFaWU9XTl9WQVVMVF9WMTo=";
    char value[1024] = "";
    if (!spec)
        return -1;
    if (spec[0] != '@') {
        snprintf(out, outlen, "%s", spec);
        return 0;
    }
    {
        size_t len = 0;
        uint8_t *buf = ww_read_file(spec + 1, &len);
        int rc;
        if (!buf)
            return -1;
        rc = json_string((const char *)buf, "rat_key", value, sizeof(value));
        memset(buf, 0, len);
        free(buf);
        if (rc != 0)
            return -1;
    }
    if (strncmp(value, marker, strlen(marker)) != 0) {
        snprintf(out, outlen, "%s", value);
        return 0;
    }
    {
        uint8_t key[32];
        size_t rawlen = 0;
        uint8_t *raw;
        uint8_t *plain = NULL;
        size_t plain_len = 0;
        if (!aes_key_file || ww_key_load(aes_key_file, key) != 0)
            return -1;
        raw = ww_b64_decode(value + strlen(marker), &rawlen);
        if (!raw || rawlen < 29) {
            free(raw);
            return -1;
        }
        if (aes_gcm_decrypt(key, raw, rawlen, &plain, &plain_len) != 0) {
            memset(raw, 0, rawlen);
            free(raw);
            return -1;
        }
        memset(raw, 0, rawlen);
        free(raw);
        snprintf(out, outlen, "%s", (char *)plain);
        explicit_bzero(plain, plain_len);
        free(plain);
        explicit_bzero(key, sizeof(key));
        return 0;
    }
}

void ww_json_escape(const char *in, char *out, size_t outlen)
{
    size_t k = 0;
    if (!in)
        in = "";
    for (; *in && k + 8 < outlen; in++) {
        unsigned char c = (unsigned char)*in;
        if (c == '"' || c == '\\') {
            out[k++] = '\\';
            out[k++] = (char)c;
        } else if (c == '\n') {
            out[k++] = '\\';
            out[k++] = 'n';
        } else if (c == '\r') {
            out[k++] = '\\';
            out[k++] = 'r';
        } else if (c == '\t') {
            out[k++] = '\\';
            out[k++] = 't';
        } else if (c < 0x20) {
            k += (size_t)snprintf(out + k, outlen - k, "\\u%04x", c);
        } else {
            out[k++] = (char)c;
        }
    }
    out[k] = 0;
}
