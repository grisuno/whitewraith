#ifndef WW_CRYPTO_H
#define WW_CRYPTO_H

#include <stddef.h>
#include <stdint.h>

uint8_t *ww_hex_decode(const char *hex, size_t *out_len);
char *ww_b64_encode(const uint8_t *in, size_t len);
uint8_t *ww_b64_decode(const char *in, size_t *out_len);
void ww_xor_apply(uint8_t *buf, size_t len, const uint8_t *key, size_t keylen);
int ww_key_load(const char *path, uint8_t key[32]);
char *ww_envelope_encrypt(const uint8_t key[32], const uint8_t *plain, size_t len);
uint8_t *ww_envelope_decrypt(const uint8_t key[32], const char *b64, size_t *out_len);
int ww_hmac_sha256_hex(const char *key, const uint8_t *data, size_t len, char *out,
                      size_t outlen);
void ww_json_escape(const char *in, char *out, size_t outlen);
int ww_rat_key_resolve(const char *spec, const char *aes_key_file, char *out, size_t outlen);

#endif
