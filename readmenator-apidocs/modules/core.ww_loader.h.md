# `core/ww_loader.h`

> Source: [core/ww_loader.h:1](../../core/ww_loader.h#L1) | language `h` | coverage 0.0% | [API index](../index.md)

## Contents

- **Structs:** [`ww_bof_ctx`](#ww_bof_ctx)
- **Functions:** [`ww_bof_release`](#ww_bof_release), [`ww_bof_load`](#ww_bof_load), [`ww_bof_load_file`](#ww_bof_load_file), [`ww_bof_invoke`](#ww_bof_invoke), [`ww_elf_load`](#ww_elf_load), [`ww_elf_last_error`](#ww_elf_last_error), [`ww_elf_jump`](#ww_elf_jump)

## Structs

<a id="ww_bof_ctx"></a>

### `ww_bof_ctx`

`struct` | [core/ww_loader.h:7](../../core/ww_loader.h#L7)

```c
struct ww_bof_ctx
```

---

## Functions

<a id="ww_bof_release"></a>

### `ww_bof_release`

`function` | [core/ww_loader.h:16](../../core/ww_loader.h#L16)

```c
void ww_bof_release(struct ww_bof_ctx *ctx);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `struct ww_bof_ctx *` |  |  |

---

<a id="ww_bof_load"></a>

### `ww_bof_load`

`function` | [core/ww_loader.h:17](../../core/ww_loader.h#L17)

```c
int ww_bof_load(uint8_t *img, size_t len, struct ww_bof_ctx *ctx);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `img` | `uint8_t *` |  |  |
| `len` | `size_t` |  |  |
| `ctx` | `struct ww_bof_ctx *` |  |  |

**Returns:** `int`

---

<a id="ww_bof_load_file"></a>

### `ww_bof_load_file`

`function` | [core/ww_loader.h:18](../../core/ww_loader.h#L18)

```c
int ww_bof_load_file(const char *path, struct ww_bof_ctx *ctx);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `path` | `char *` |  |  |
| `ctx` | `struct ww_bof_ctx *` |  |  |

**Returns:** `int`

---

<a id="ww_bof_invoke"></a>

### `ww_bof_invoke`

`function` | [core/ww_loader.h:19](../../core/ww_loader.h#L19)

```c
int ww_bof_invoke(struct ww_bof_ctx *ctx, int argc, char **argv);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `struct ww_bof_ctx *` |  |  |
| `argc` | `int` |  |  |
| `argv` | `char **` |  |  |

**Returns:** `int`

---

<a id="ww_elf_load"></a>

### `ww_elf_load`

`function` | [core/ww_loader.h:21](../../core/ww_loader.h#L21)

```c
int ww_elf_load(int fd, uintptr_t *entry_out, uintptr_t *sp_out);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `fd` | `int` |  |  |
| `entry_out` | `uintptr_t *` |  |  |
| `sp_out` | `uintptr_t *` |  |  |

**Returns:** `int`

---

<a id="ww_elf_last_error"></a>

### `ww_elf_last_error`

`function` `const` | [core/ww_loader.h:22](../../core/ww_loader.h#L22)

```c
const char *ww_elf_last_error(void);
```

**Returns:** `char *`

---

<a id="ww_elf_jump"></a>

### `ww_elf_jump`

`function` | [core/ww_loader.h:23](../../core/ww_loader.h#L23)

```c
void ww_elf_jump(uintptr_t entry, uintptr_t sp) __attribute__((noreturn));
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `entry` | `uintptr_t` |  |  |
| `sp` | `uintptr_t` |  |  |

---
