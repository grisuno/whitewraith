# `core/ww_pipeline.c`

> Source: [core/ww_pipeline.c:1](../../core/ww_pipeline.c#L1) | language `c` | coverage 0.0% | [API index](../index.md)

## Contents

- **Functions:** [`ww_pipeline_compile`](#ww_pipeline_compile), [`ww_compile_free`](#ww_compile_free)
- **Macros:** [`_GNU_SOURCE`](#_gnu_source)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_core_ww_pipeline_c__ww_pipeline_compile(["ww_pipeline_compile"])
    n_core_ww_pipeline_c__ww_compile_free(["ww_compile_free"])
    n_core_ww_io_h__ww_memfd_new["ww_io.ww_memfd_new"]
    n_core_ww_io_h__ww_read_fd_all["ww_io.ww_read_fd_all"]
    n_core_ww_io_h__ww_write_all["ww_io.ww_write_all"]
    n_core_ww_pipeline_c__ww_pipeline_compile --> n_core_ww_pipeline_c__ww_compile_free
    n_core_ww_pipeline_c__ww_pipeline_compile -.-> n_core_ww_io_h__ww_memfd_new
    n_core_ww_pipeline_c__ww_pipeline_compile -.-> n_core_ww_io_h__ww_read_fd_all
    n_core_ww_pipeline_c__ww_pipeline_compile -.-> n_core_ww_io_h__ww_write_all
```

## Functions

<a id="ww_pipeline_compile"></a>

### `ww_pipeline_compile`

`function` | [core/ww_pipeline.c:64](../../core/ww_pipeline.c#L64)

```c
int ww_pipeline_compile(const uint8_t *src, size_t srclen, const char *minigcc, const char *ld, struct ww_compile *out)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `src` | `uint8_t *` |  |  |
| `srclen` | `size_t` |  |  |
| `minigcc` | `char *` |  |  |
| `ld` | `char *` |  |  |
| `out` | `struct ww_compile *` |  |  |

**Returns:** `int`

*Calls:* [`ww_memfd_new`](core.ww_io.h.md#ww_memfd_new), [`ww_read_fd_all`](core.ww_io.h.md#ww_read_fd_all), [`ww_write_all`](core.ww_io.h.md#ww_write_all), [`ww_compile_free`](#ww_compile_free)

---

<a id="ww_compile_free"></a>

### `ww_compile_free`

`function` | [core/ww_pipeline.c:116](../../core/ww_pipeline.c#L116)

```c
void ww_compile_free(struct ww_compile *c)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `c` | `struct ww_compile *` |  |  |

*Called by:* [`ww_pipeline_compile`](#ww_pipeline_compile)

---

## Macros

<a id="_gnu_source"></a>

### `_GNU_SOURCE`

`macro` | [core/ww_pipeline.c:2](../../core/ww_pipeline.c#L2)

```c
#define _GNU_SOURCE
```

---
