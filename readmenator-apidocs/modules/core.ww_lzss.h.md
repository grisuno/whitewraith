# `core/ww_lzss.h`

> Source: [core/ww_lzss.h:1](../../core/ww_lzss.h#L1) | language `h` | coverage 0.0% | [API index](../index.md)

## Contents

- **Functions:** [`ww_lzss_encode`](#ww_lzss_encode), [`ww_lzss_decode`](#ww_lzss_decode), [`ww_lzss_scrub`](#ww_lzss_scrub)

## Functions

<a id="ww_lzss_encode"></a>

### `ww_lzss_encode`

`function` | [core/ww_lzss.h:7](../../core/ww_lzss.h#L7)

```c
size_t ww_lzss_encode(const uint8_t *in, size_t inlen, uint8_t *out, size_t outcap);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `in` | `uint8_t *` |  |  |
| `inlen` | `size_t` |  |  |
| `out` | `uint8_t *` |  |  |
| `outcap` | `size_t` |  |  |

**Returns:** `size_t`

*Called by:* [`ww_tasking_pack`](core.ww_tasking.c.md#ww_tasking_pack)

---

<a id="ww_lzss_decode"></a>

### `ww_lzss_decode`

`function` | [core/ww_lzss.h:8](../../core/ww_lzss.h#L8)

```c
size_t ww_lzss_decode(const uint8_t *in, size_t inlen, uint8_t *out, size_t outcap);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `in` | `uint8_t *` |  |  |
| `inlen` | `size_t` |  |  |
| `out` | `uint8_t *` |  |  |
| `outcap` | `size_t` |  |  |

**Returns:** `size_t`

*Called by:* [`ww_tasking_unpack`](core.ww_tasking.c.md#ww_tasking_unpack)

---

<a id="ww_lzss_scrub"></a>

### `ww_lzss_scrub`

`function` | [core/ww_lzss.h:9](../../core/ww_lzss.h#L9)

```c
void ww_lzss_scrub(void);
```

---
