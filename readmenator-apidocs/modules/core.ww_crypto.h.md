# `core/ww_crypto.h`

> Source: [core/ww_crypto.h:1](../../core/ww_crypto.h#L1) | language `h` | coverage 0.0% | [API index](../index.md)

## Contents

- **Functions:** [`ww_hex_decode`](#ww_hex_decode), [`ww_b64_encode`](#ww_b64_encode), [`ww_b64_decode`](#ww_b64_decode), [`ww_xor_apply`](#ww_xor_apply), [`ww_key_load`](#ww_key_load), [`ww_envelope_encrypt`](#ww_envelope_encrypt), [`ww_envelope_decrypt`](#ww_envelope_decrypt), [`ww_hmac_sha256_hex`](#ww_hmac_sha256_hex), [`ww_json_escape`](#ww_json_escape), [`ww_rat_key_resolve`](#ww_rat_key_resolve)

## Functions

<a id="ww_hex_decode"></a>

### `ww_hex_decode`

`function` | [core/ww_crypto.h:7](../../core/ww_crypto.h#L7)

```c
uint8_t *ww_hex_decode(const char *hex, size_t *out_len);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `hex` | `char *` |  |  |
| `out_len` | `size_t *` |  |  |

**Returns:** `uint8_t *`

---

<a id="ww_b64_encode"></a>

### `ww_b64_encode`

`function` | [core/ww_crypto.h:8](../../core/ww_crypto.h#L8)

```c
char *ww_b64_encode(const uint8_t *in, size_t len);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `in` | `uint8_t *` |  |  |
| `len` | `size_t` |  |  |

**Returns:** `char *`

---

<a id="ww_b64_decode"></a>

### `ww_b64_decode`

`function` | [core/ww_crypto.h:9](../../core/ww_crypto.h#L9)

```c
uint8_t *ww_b64_decode(const char *in, size_t *out_len);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `in` | `char *` |  |  |
| `out_len` | `size_t *` |  |  |

**Returns:** `uint8_t *`

---

<a id="ww_xor_apply"></a>

### `ww_xor_apply`

`function` | [core/ww_crypto.h:10](../../core/ww_crypto.h#L10)

```c
void ww_xor_apply(uint8_t *buf, size_t len, const uint8_t *key, size_t keylen);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `buf` | `uint8_t *` |  |  |
| `len` | `size_t` |  |  |
| `key` | `uint8_t *` |  |  |
| `keylen` | `size_t` |  |  |

---

<a id="ww_key_load"></a>

### `ww_key_load`

`function` | [core/ww_crypto.h:11](../../core/ww_crypto.h#L11)

```c
int ww_key_load(const char *path, uint8_t key[32]);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `path` | `char *` |  |  |
| `key` | `uint8_t [32]` |  |  |

**Returns:** `int`

*Called by:* [`main`](core.ww_beacon.c.md#main)

---

<a id="ww_envelope_encrypt"></a>

### `ww_envelope_encrypt`

`function` | [core/ww_crypto.h:12](../../core/ww_crypto.h#L12)

```c
char *ww_envelope_encrypt(const uint8_t key[32], const uint8_t *plain, size_t len);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `uint8_t [32]` |  |  |
| `plain` | `uint8_t *` |  |  |
| `len` | `size_t` |  |  |

**Returns:** `char *`

*Called by:* [`main`](tools.ww_mock_c2.c.md#main)

---

<a id="ww_envelope_decrypt"></a>

### `ww_envelope_decrypt`

`function` | [core/ww_crypto.h:13](../../core/ww_crypto.h#L13)

```c
uint8_t *ww_envelope_decrypt(const uint8_t key[32], const char *b64, size_t *out_len);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `uint8_t [32]` |  |  |
| `b64` | `char *` |  |  |
| `out_len` | `size_t *` |  |  |

**Returns:** `uint8_t *`

*Called by:* [`main`](tools.ww_mock_c2.c.md#main)

---

<a id="ww_hmac_sha256_hex"></a>

### `ww_hmac_sha256_hex`

`function` | [core/ww_crypto.h:14](../../core/ww_crypto.h#L14)

```c
int ww_hmac_sha256_hex(const char *key, const uint8_t *data, size_t len, char *out, size_t outlen);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `char *` |  |  |
| `data` | `uint8_t *` |  |  |
| `len` | `size_t` |  |  |
| `out` | `char *` |  |  |
| `outlen` | `size_t` |  |  |

**Returns:** `int`

*Called by:* [`ww_http_request`](core.ww_http.c.md#ww_http_request), [`main`](tools.ww_mock_c2.c.md#main)

---

<a id="ww_json_escape"></a>

### `ww_json_escape`

`function` | [core/ww_crypto.h:16](../../core/ww_crypto.h#L16)

```c
void ww_json_escape(const char *in, char *out, size_t outlen);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `in` | `char *` |  |  |
| `out` | `char *` |  |  |
| `outlen` | `size_t` |  |  |

---

<a id="ww_rat_key_resolve"></a>

### `ww_rat_key_resolve`

`function` | [core/ww_crypto.h:17](../../core/ww_crypto.h#L17)

```c
int ww_rat_key_resolve(const char *spec, const char *aes_key_file, char *out, size_t outlen);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `spec` | `char *` |  |  |
| `aes_key_file` | `char *` |  |  |
| `out` | `char *` |  |  |
| `outlen` | `size_t` |  |  |

**Returns:** `int`

*Called by:* [`main`](core.ww_beacon.c.md#main)

---
