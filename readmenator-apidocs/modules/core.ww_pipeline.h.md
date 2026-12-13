# `core/ww_pipeline.h`

> Source: [core/ww_pipeline.h:1](../../core/ww_pipeline.h#L1) | language `h` | coverage 0.0% | [API index](../index.md)

## Contents

- **Structs:** [`ww_compile`](#ww_compile)
- **Functions:** [`ww_pipeline_compile`](#ww_pipeline_compile), [`ww_compile_free`](#ww_compile_free)

## Structs

<a id="ww_compile"></a>

### `ww_compile`

`struct` | [core/ww_pipeline.h:7](../../core/ww_pipeline.h#L7)

```c
struct ww_compile
```

---

## Functions

<a id="ww_pipeline_compile"></a>

### `ww_pipeline_compile`

`function` | [core/ww_pipeline.h:18](../../core/ww_pipeline.h#L18)

```c
int ww_pipeline_compile(const uint8_t *src, size_t srclen, const char *minigcc, const char *ld, struct ww_compile *out);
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

---

<a id="ww_compile_free"></a>

### `ww_compile_free`

`function` | [core/ww_pipeline.h:20](../../core/ww_pipeline.h#L20)

```c
void ww_compile_free(struct ww_compile *c);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `c` | `struct ww_compile *` |  |  |

---
