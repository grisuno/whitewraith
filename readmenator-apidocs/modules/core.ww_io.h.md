# `core/ww_io.h`

> Source: [core/ww_io.h:1](../../core/ww_io.h#L1) | language `h` | coverage 0.0% | [API index](../index.md)

## Contents

- **Functions:** [`ww_memfd_new`](#ww_memfd_new), [`ww_write_all`](#ww_write_all), [`ww_read_fd_all`](#ww_read_fd_all), [`ww_read_file`](#ww_read_file)

## Functions

<a id="ww_memfd_new"></a>

### `ww_memfd_new`

`function` | [core/ww_io.h:7](../../core/ww_io.h#L7)

```c
int ww_memfd_new(const char *name);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `name` | `char *` |  |  |

**Returns:** `int`

*Called by:* [`ww_pipeline_compile`](core.ww_pipeline.c.md#ww_pipeline_compile)

---

<a id="ww_write_all"></a>

### `ww_write_all`

`function` | [core/ww_io.h:8](../../core/ww_io.h#L8)

```c
int ww_write_all(int fd, const void *buf, size_t len);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `fd` | `int` |  |  |
| `buf` | `void *` |  |  |
| `len` | `size_t` |  |  |

**Returns:** `int`

*Called by:* [`ww_pipeline_compile`](core.ww_pipeline.c.md#ww_pipeline_compile)

---

<a id="ww_read_fd_all"></a>

### `ww_read_fd_all`

`function` | [core/ww_io.h:9](../../core/ww_io.h#L9)

```c
uint8_t *ww_read_fd_all(int fd, size_t *out_len);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `fd` | `int` |  |  |
| `out_len` | `size_t *` |  |  |

**Returns:** `uint8_t *`

*Called by:* [`ww_pipeline_compile`](core.ww_pipeline.c.md#ww_pipeline_compile)

---

<a id="ww_read_file"></a>

### `ww_read_file`

`function` | [core/ww_io.h:10](../../core/ww_io.h#L10)

```c
uint8_t *ww_read_file(const char *path, size_t *out_len);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `path` | `char *` |  |  |
| `out_len` | `size_t *` |  |  |

**Returns:** `uint8_t *`

*Called by:* [`ww_key_load`](core.ww_crypto.c.md#ww_key_load), [`ww_rat_key_resolve`](core.ww_crypto.c.md#ww_rat_key_resolve)

---
