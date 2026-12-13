# `core/ww_crypto.c`

> Source: [core/ww_crypto.c:1](../../core/ww_crypto.c#L1) | language `c` | coverage 0.0% | [API index](../index.md)

## Contents

- **Functions:** [`ww_hex_decode`](#ww_hex_decode), [`ww_b64_encode`](#ww_b64_encode), [`ww_b64_decode`](#ww_b64_decode), [`ww_xor_apply`](#ww_xor_apply), [`ww_key_load`](#ww_key_load), [`ww_envelope_encrypt`](#ww_envelope_encrypt), [`ww_envelope_decrypt`](#ww_envelope_decrypt), [`ww_hmac_sha256_hex`](#ww_hmac_sha256_hex), [`ww_rat_key_resolve`](#ww_rat_key_resolve), [`ww_json_escape`](#ww_json_escape)
- **Macros:** [`_GNU_SOURCE`](#_gnu_source)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_core_ww_crypto_c__ww_envelope_encrypt(["ww_envelope_encrypt"])
    n_core_ww_crypto_c__ww_b64_encode(["ww_b64_encode"])
    n_core_ww_crypto_c__ww_envelope_decrypt(["ww_envelope_decrypt"])
    n_core_ww_crypto_c__ww_b64_decode(["ww_b64_decode"])
    n_core_ww_crypto_c__ww_rat_key_resolve(["ww_rat_key_resolve"])
    n_core_ww_crypto_c__ww_key_load(["ww_key_load"])
    n_core_ww_io_h__ww_read_file["ww_io.ww_read_file"]
    n_core_ww_crypto_c__ww_envelope_encrypt --> n_core_ww_crypto_c__ww_b64_encode
    n_core_ww_crypto_c__ww_envelope_decrypt --> n_core_ww_crypto_c__ww_b64_decode
    n_core_ww_crypto_c__ww_rat_key_resolve --> n_core_ww_crypto_c__ww_b64_decode
    n_core_ww_crypto_c__ww_rat_key_resolve --> n_core_ww_crypto_c__ww_key_load
    n_core_ww_crypto_c__ww_key_load -.-> n_core_ww_io_h__ww_read_file
    n_core_ww_crypto_c__ww_rat_key_resolve -.-> n_core_ww_io_h__ww_read_file
```

## Functions

<a id="ww_hex_decode"></a>

### `ww_hex_decode`

`function` | [core/ww_crypto.c:29](../../core/ww_crypto.c#L29)

```c
uint8_t *ww_hex_decode(const char *hex, size_t *out_len)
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

`function` | [core/ww_crypto.c:50](../../core/ww_crypto.c#L50)

```c
char *ww_b64_encode(const uint8_t *in, size_t len)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `in` | `uint8_t *` |  |  |
| `len` | `size_t` |  |  |

**Returns:** `char *`

*Called by:* [`ww_envelope_encrypt`](#ww_envelope_encrypt)

---

<a id="ww_b64_decode"></a>

### `ww_b64_decode`

`function` | [core/ww_crypto.c:66](../../core/ww_crypto.c#L66)

```c
uint8_t *ww_b64_decode(const char *in, size_t *out_len)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `in` | `char *` |  |  |
| `out_len` | `size_t *` |  |  |

**Returns:** `uint8_t *`

*Called by:* [`ww_envelope_decrypt`](#ww_envelope_decrypt), [`ww_rat_key_resolve`](#ww_rat_key_resolve)

---

<a id="ww_xor_apply"></a>

### `ww_xor_apply`

`function` | [core/ww_crypto.c:92](../../core/ww_crypto.c#L92)

```c
void ww_xor_apply(uint8_t *buf, size_t len, const uint8_t *key, size_t keylen)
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

`function` | [core/ww_crypto.c:100](../../core/ww_crypto.c#L100)

```c
int ww_key_load(const char *path, uint8_t key[32])
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `path` | `char *` |  |  |
| `key` | `uint8_t [32]` |  |  |

**Returns:** `int`

*Calls:* [`ww_read_file`](core.ww_io.h.md#ww_read_file)

*Called by:* [`ww_rat_key_resolve`](#ww_rat_key_resolve)

---

<a id="ww_envelope_encrypt"></a>

### `ww_envelope_encrypt`

`function` | [core/ww_crypto.c:143](../../core/ww_crypto.c#L143)

```c
char *ww_envelope_encrypt(const uint8_t key[32], const uint8_t *plain, size_t len)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `uint8_t [32]` |  |  |
| `plain` | `uint8_t *` |  |  |
| `len` | `size_t` |  |  |

**Returns:** `char *`

*Calls:* [`ww_b64_encode`](#ww_b64_encode)

---

<a id="ww_envelope_decrypt"></a>

### `ww_envelope_decrypt`

`function` | [core/ww_crypto.c:168](../../core/ww_crypto.c#L168)

```c
uint8_t *ww_envelope_decrypt(const uint8_t key[32], const char *b64, size_t *out_len)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key` | `uint8_t [32]` |  |  |
| `b64` | `char *` |  |  |
| `out_len` | `size_t *` |  |  |

**Returns:** `uint8_t *`

*Calls:* [`ww_b64_decode`](#ww_b64_decode)

---

<a id="ww_hmac_sha256_hex"></a>

### `ww_hmac_sha256_hex`

`function` | [core/ww_crypto.c:187](../../core/ww_crypto.c#L187)

```c
int ww_hmac_sha256_hex(const char *key, const uint8_t *data, size_t len, char *out, size_t outlen)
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

---

<a id="ww_rat_key_resolve"></a>

### `ww_rat_key_resolve`

`function` | [core/ww_crypto.c:265](../../core/ww_crypto.c#L265)

```c
int ww_rat_key_resolve(const char *spec, const char *aes_key_file, char *out, size_t outlen)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `spec` | `char *` |  |  |
| `aes_key_file` | `char *` |  |  |
| `out` | `char *` |  |  |
| `outlen` | `size_t` |  |  |

**Returns:** `int`

*Calls:* [`ww_b64_decode`](#ww_b64_decode), [`ww_key_load`](#ww_key_load), [`ww_read_file`](core.ww_io.h.md#ww_read_file)

---

<a id="ww_json_escape"></a>

### `ww_json_escape`

`function` | [core/ww_crypto.c:318](../../core/ww_crypto.c#L318)

```c
void ww_json_escape(const char *in, char *out, size_t outlen)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `in` | `char *` |  |  |
| `out` | `char *` |  |  |
| `outlen` | `size_t` |  |  |

---

## Macros

<a id="_gnu_source"></a>

### `_GNU_SOURCE`

`macro` | [core/ww_crypto.c:2](../../core/ww_crypto.c#L2)

```c
#define _GNU_SOURCE
```

---
