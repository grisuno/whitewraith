# `core/ww_tasking.h`

> Source: [core/ww_tasking.h:1](../../core/ww_tasking.h#L1) | language `h` | coverage 0.0% | [API index](../index.md)

## Contents

- **Functions:** [`ww_tasking_unpack`](#ww_tasking_unpack), [`ww_tasking_pack`](#ww_tasking_pack)
- **Macros:** [`WW_TASKING_MAGIC`](#ww_tasking_magic), [`WW_TASKING_HDR`](#ww_tasking_hdr), [`WW_TASKING_VERSION`](#ww_tasking_version)

## Functions

<a id="ww_tasking_unpack"></a>

### `ww_tasking_unpack`

`function` | [core/ww_tasking.h:18](../../core/ww_tasking.h#L18)

```c
ssize_t ww_tasking_unpack(const uint8_t *frame, size_t flen, const uint8_t *key, uint8_t *out, size_t outcap);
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

*Called by:* [`main`](core.ww_launch.c.md#main)

---

<a id="ww_tasking_pack"></a>

### `ww_tasking_pack`

`function` | [core/ww_tasking.h:20](../../core/ww_tasking.h#L20)

```c
size_t ww_tasking_pack(uint8_t mode, const uint8_t *in, size_t inlen, const uint8_t *key, uint8_t *out, size_t outcap);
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

*Called by:* [`main`](core.ww_launch.c.md#main)

---

## Macros

<a id="ww_tasking_magic"></a>

### `WW_TASKING_MAGIC`

`macro` | [core/ww_tasking.h:8](../../core/ww_tasking.h#L8)

```c
#define WW_TASKING_MAGIC
```

---

<a id="ww_tasking_hdr"></a>

### `WW_TASKING_HDR`

`macro` | [core/ww_tasking.h:9](../../core/ww_tasking.h#L9)

```c
#define WW_TASKING_HDR
```

---

<a id="ww_tasking_version"></a>

### `WW_TASKING_VERSION`

`macro` | [core/ww_tasking.h:10](../../core/ww_tasking.h#L10)

```c
#define WW_TASKING_VERSION
```

---
