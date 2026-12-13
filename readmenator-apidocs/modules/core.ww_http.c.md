# `core/ww_http.c`

> Source: [core/ww_http.c:1](../../core/ww_http.c#L1) | language `c` | coverage 0.0% | [API index](../index.md)

## Contents

- **Structs:** [`url`](#url)
- **Functions:** [`ww_http_request`](#ww_http_request)
- **Macros:** [`_GNU_SOURCE`](#_gnu_source)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_core_ww_http_c__ww_http_request(["ww_http_request"])
    n_core_ww_crypto_h__ww_hmac_sha256_hex["ww_crypto.ww_hmac_sha256_hex"]
    n_core_ww_http_c__ww_http_request -.-> n_core_ww_crypto_h__ww_hmac_sha256_hex
```

## Structs

<a id="url"></a>

### `url`

`struct` | [core/ww_http.c:18](../../core/ww_http.c#L18)

```c
struct url
```

---

## Functions

<a id="ww_http_request"></a>

### `ww_http_request`

`function` | [core/ww_http.c:103](../../core/ww_http.c#L103)

```c
int ww_http_request(const char *url_str, const char *method, const uint8_t *body, size_t blen, const char *rat_key, int verify_tls, struct ww_http_resp *out)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `url_str` | `char *` |  |  |
| `method` | `char *` |  |  |
| `body` | `uint8_t *` |  |  |
| `blen` | `size_t` |  |  |
| `rat_key` | `char *` |  |  |
| `verify_tls` | `int` |  |  |
| `out` | `struct ww_http_resp *` |  |  |

**Returns:** `int`

*Calls:* [`ww_hmac_sha256_hex`](core.ww_crypto.h.md#ww_hmac_sha256_hex)

---

## Macros

<a id="_gnu_source"></a>

### `_GNU_SOURCE`

`macro` | [core/ww_http.c:2](../../core/ww_http.c#L2)

```c
#define _GNU_SOURCE
```

---
