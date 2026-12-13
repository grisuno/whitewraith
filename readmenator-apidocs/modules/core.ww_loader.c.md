# `core/ww_loader.c`

> Source: [core/ww_loader.c:1](../../core/ww_loader.c#L1) | language `c` | coverage 0.0% | [API index](../index.md)

## Contents

- **Structs:** [`ww_bof_sym`](#ww_bof_sym)
- **Functions:** [`ww_bof_release`](#ww_bof_release), [`ww_bof_load`](#ww_bof_load), [`ww_bof_load_file`](#ww_bof_load_file), [`ww_bof_invoke`](#ww_bof_invoke), [`ww_elf_last_error`](#ww_elf_last_error), [`ww_elf_load`](#ww_elf_load), [`ww_elf_jump`](#ww_elf_jump)
- **Macros:** [`_GNU_SOURCE`](#_gnu_source), [`ELF_FAIL`](#elf_fail)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_core_ww_loader_c__ww_bof_load_file(["ww_bof_load_file"])
    n_core_ww_loader_c__ww_bof_load(["ww_bof_load"])
    n_core_ww_loader_c__ww_bof_release(["ww_bof_release"])
    n_core_ww_loader_c__ww_elf_load(["ww_elf_load"])
    n_core_ww_loader_c__ELF_FAIL(["ELF_FAIL"])
    n_core_ww_loader_c__ww_bof_load_file --> n_core_ww_loader_c__ww_bof_load
    n_core_ww_loader_c__ww_bof_load_file --> n_core_ww_loader_c__ww_bof_release
    n_core_ww_loader_c__ww_elf_load --> n_core_ww_loader_c__ELF_FAIL
```

## Structs

<a id="ww_bof_sym"></a>

### `ww_bof_sym`

`struct` | [core/ww_loader.c:83](../../core/ww_loader.c#L83)

```c
struct ww_bof_sym
```

---

## Functions

<a id="ww_bof_release"></a>

### `ww_bof_release`

`function` | [core/ww_loader.c:104](../../core/ww_loader.c#L104)

```c
void ww_bof_release(struct ww_bof_ctx *ctx)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `struct ww_bof_ctx *` |  |  |

*Called by:* [`ww_bof_load_file`](#ww_bof_load_file)

---

<a id="ww_bof_load"></a>

### `ww_bof_load`

`function` | [core/ww_loader.c:116](../../core/ww_loader.c#L116)

```c
int ww_bof_load(uint8_t *img, size_t len, struct ww_bof_ctx *ctx)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `img` | `uint8_t *` |  |  |
| `len` | `size_t` |  |  |
| `ctx` | `struct ww_bof_ctx *` |  |  |

**Returns:** `int`

*Called by:* [`ww_bof_load_file`](#ww_bof_load_file)

---

<a id="ww_bof_load_file"></a>

### `ww_bof_load_file`

`function` | [core/ww_loader.c:317](../../core/ww_loader.c#L317)

```c
int ww_bof_load_file(const char *path, struct ww_bof_ctx *ctx)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `path` | `char *` |  |  |
| `ctx` | `struct ww_bof_ctx *` |  |  |

**Returns:** `int`

*Calls:* [`ww_bof_load`](#ww_bof_load), [`ww_bof_release`](#ww_bof_release)

---

<a id="ww_bof_invoke"></a>

### `ww_bof_invoke`

`function` | [core/ww_loader.c:333](../../core/ww_loader.c#L333)

```c
int ww_bof_invoke(struct ww_bof_ctx *ctx, int argc, char **argv)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `ctx` | `struct ww_bof_ctx *` |  |  |
| `argc` | `int` |  |  |
| `argv` | `char **` |  |  |

**Returns:** `int`

---

<a id="ww_elf_last_error"></a>

### `ww_elf_last_error`

`function` `const` | [core/ww_loader.c:347](../../core/ww_loader.c#L347)

```c
const char *ww_elf_last_error(void)
```

**Returns:** `char *`

---

<a id="ww_elf_load"></a>

### `ww_elf_load`

`function` | [core/ww_loader.c:354](../../core/ww_loader.c#L354)

```c
int ww_elf_load(int fd, uintptr_t *entry_out, uintptr_t *sp_out)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `fd` | `int` |  |  |
| `entry_out` | `uintptr_t *` |  |  |
| `sp_out` | `uintptr_t *` |  |  |

**Returns:** `int`

*Calls:* [`ELF_FAIL`](#elf_fail)

---

<a id="ww_elf_jump"></a>

### `ww_elf_jump`

`function` | [core/ww_loader.c:507](../../core/ww_loader.c#L507)

```c
void ww_elf_jump(uintptr_t entry, uintptr_t sp)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `entry` | `uintptr_t` |  |  |
| `sp` | `uintptr_t` |  |  |

---

## Macros

<a id="_gnu_source"></a>

### `_GNU_SOURCE`

`macro` | [core/ww_loader.c:2](../../core/ww_loader.c#L2)

```c
#define _GNU_SOURCE
```

---

<a id="elf_fail"></a>

### `ELF_FAIL`

`macro` | [core/ww_loader.c:352](../../core/ww_loader.c#L352)

```c
#define ELF_FAIL(why)
```

*Called by:* [`ww_elf_load`](#ww_elf_load)

---
