# `core/ww_tasking.c`

> Source: [core/ww_tasking.c:1](../../core/ww_tasking.c#L1) | language `c` | coverage 0.0% | [API index](../index.md)

## Contents

- **Functions:** [`ww_tasking_unpack`](#ww_tasking_unpack), [`ww_tasking_pack`](#ww_tasking_pack)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_core_ww_tasking_c__ww_tasking_unpack(["ww_tasking_unpack"])
    n_core_ww_lzss_h__ww_lzss_decode["ww_lzss.ww_lzss_decode"]
    n_core_ww_tasking_c__ww_tasking_pack(["ww_tasking_pack"])
    n_core_ww_lzss_h__ww_lzss_encode["ww_lzss.ww_lzss_encode"]
    n_core_ww_tasking_c__ww_tasking_unpack -.-> n_core_ww_lzss_h__ww_lzss_decode
    n_core_ww_tasking_c__ww_tasking_pack -.-> n_core_ww_lzss_h__ww_lzss_encode
```

## Functions

<a id="ww_tasking_unpack"></a>

### `ww_tasking_unpack`

`function` | [core/ww_tasking.c:23](../../core/ww_tasking.c#L23)

```c
ssize_t ww_tasking_unpack(const uint8_t *frame, size_t flen, const uint8_t *key, uint8_t *out, size_t outcap)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `frame` | `uint8_t *` |  |  |
| `flen` | `size_t` |  |  |
| `key` | `uint8_t *` |  |  |
| `out` | `uint8_t *` |  |  |
| `outcap` | `size_t` |  |  |

**Returns:** `ssize_t`

*Calls:* [`ww_lzss_decode`](core.ww_lzss.h.md#ww_lzss_decode)

---

<a id="ww_tasking_pack"></a>

### `ww_tasking_pack`

`function` | [core/ww_tasking.c:80](../../core/ww_tasking.c#L80)

```c
size_t ww_tasking_pack(uint8_t mode, const uint8_t *in, size_t inlen, const uint8_t *key, uint8_t *out, size_t outcap)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `mode` | `uint8_t` |  |  |
| `in` | `uint8_t *` |  |  |
| `inlen` | `size_t` |  |  |
| `key` | `uint8_t *` |  |  |
| `out` | `uint8_t *` |  |  |
| `outcap` | `size_t` |  |  |

**Returns:** `size_t`

*Calls:* [`ww_lzss_encode`](core.ww_lzss.h.md#ww_lzss_encode)

---
