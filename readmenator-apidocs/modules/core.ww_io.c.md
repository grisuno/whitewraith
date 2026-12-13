# `core/ww_io.c`

> Source: [core/ww_io.c:1](../../core/ww_io.c#L1) | language `c` | coverage 0.0% | [API index](../index.md)

## Contents

- **Functions:** [`ww_memfd_new`](#ww_memfd_new), [`ww_write_all`](#ww_write_all), [`ww_read_fd_all`](#ww_read_fd_all), [`ww_read_file`](#ww_read_file)
- **Macros:** [`_GNU_SOURCE`](#_gnu_source)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_core_ww_io_c__ww_read_file(["ww_read_file"])
    n_core_ww_io_c__ww_read_fd_all(["ww_read_fd_all"])
    n_core_ww_io_c__ww_write_all(["ww_write_all"])
    n_ww_manifest_py__write["manifest.write"]
    n_core_ww_io_c__ww_read_file --> n_core_ww_io_c__ww_read_fd_all
    n_core_ww_io_c__ww_write_all -.-> n_ww_manifest_py__write
```

## Functions

<a id="ww_memfd_new"></a>

### `ww_memfd_new`

`function` | [core/ww_io.c:14](../../core/ww_io.c#L14)

```c
int ww_memfd_new(const char *name)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `name` | `char *` |  |  |

**Returns:** `int`

---

<a id="ww_write_all"></a>

### `ww_write_all`

`function` | [core/ww_io.c:19](../../core/ww_io.c#L19)

```c
int ww_write_all(int fd, const void *buf, size_t len)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `fd` | `int` |  |  |
| `buf` | `void *` |  |  |
| `len` | `size_t` |  |  |

**Returns:** `int`

*Calls:* [`write`](ww.manifest.py.md#write)

---

<a id="ww_read_fd_all"></a>

### `ww_read_fd_all`

`function` | [core/ww_io.c:35](../../core/ww_io.c#L35)

```c
uint8_t *ww_read_fd_all(int fd, size_t *out_len)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `fd` | `int` |  |  |
| `out_len` | `size_t *` |  |  |

**Returns:** `uint8_t *`

*Called by:* [`ww_read_file`](#ww_read_file)

---

<a id="ww_read_file"></a>

### `ww_read_file`

`function` | [core/ww_io.c:73](../../core/ww_io.c#L73)

```c
uint8_t *ww_read_file(const char *path, size_t *out_len)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `path` | `char *` |  |  |
| `out_len` | `size_t *` |  |  |

**Returns:** `uint8_t *`

*Calls:* [`ww_read_fd_all`](#ww_read_fd_all)

---

## Macros

<a id="_gnu_source"></a>

### `_GNU_SOURCE`

`macro` | [core/ww_io.c:2](../../core/ww_io.c#L2)

```c
#define _GNU_SOURCE
```

---
