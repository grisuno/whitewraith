# `core/ww_http.h`

> Source: [core/ww_http.h:1](../../core/ww_http.h#L1) | language `h` | coverage 0.0% | [API index](../index.md)

## Contents

- **Structs:** [`ww_http_resp`](#ww_http_resp)
- **Functions:** [`ww_http_request`](#ww_http_request)

## Structs

<a id="ww_http_resp"></a>

### `ww_http_resp`

`struct` | [core/ww_http.h:7](../../core/ww_http.h#L7)

```c
struct ww_http_resp
```

---

## Functions

<a id="ww_http_request"></a>

### `ww_http_request`

`function` | [core/ww_http.h:13](../../core/ww_http.h#L13)

```c
int ww_http_request(const char *url, const char *method, const uint8_t *body, size_t blen, const char *rat_key, int verify_tls, struct ww_http_resp *out);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `url` | `char *` |  |  |
| `method` | `char *` |  |  |
| `body` | `uint8_t *` |  |  |
| `blen` | `size_t` |  |  |
| `rat_key` | `char *` |  |  |
| `verify_tls` | `int` |  |  |
| `out` | `struct ww_http_resp *` |  |  |

**Returns:** `int`

---
