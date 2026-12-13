# `core/ww_slot.c`

> Source: [core/ww_slot.c:1](../../core/ww_slot.c#L1) | language `c` | coverage 0.0% | [API index](../index.md)

## Contents

- **Functions:** [`ww_slot_find`](#ww_slot_find), [`ww_slot_load`](#ww_slot_load), [`ww_slot_call`](#ww_slot_call), [`ww_slot_drop`](#ww_slot_drop), [`ww_slot_destroy_all`](#ww_slot_destroy_all), [`ww_slot_list`](#ww_slot_list)
- **Macros:** [`_GNU_SOURCE`](#_gnu_source)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_core_ww_slot_c__ww_slot_load(["ww_slot_load"])
    n_core_ww_slot_c__ww_slot_find(["ww_slot_find"])
    n_core_ww_slot_c__ww_slot_call(["ww_slot_call"])
    n_core_ww_slot_c__ww_slot_drop(["ww_slot_drop"])
    n_core_ww_slot_c__ww_slot_load --> n_core_ww_slot_c__ww_slot_find
    n_core_ww_slot_c__ww_slot_call --> n_core_ww_slot_c__ww_slot_find
    n_core_ww_slot_c__ww_slot_drop --> n_core_ww_slot_c__ww_slot_find
```

## Functions

<a id="ww_slot_find"></a>

### `ww_slot_find`

`function` | [core/ww_slot.c:128](../../core/ww_slot.c#L128)

```c
struct ww_slot *ww_slot_find(struct ww_slot *slots, int max, const char *name)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `slots` | `struct ww_slot *` |  |  |
| `max` | `int` |  |  |
| `name` | `char *` |  |  |

**Returns:** `ww_slot *`

*Called by:* [`ww_slot_call`](#ww_slot_call), [`ww_slot_drop`](#ww_slot_drop), [`ww_slot_load`](#ww_slot_load)

---

<a id="ww_slot_load"></a>

### `ww_slot_load`

`function` | [core/ww_slot.c:144](../../core/ww_slot.c#L144)

```c
int ww_slot_load(struct ww_slot *slots, int max, const char *name, const uint8_t *data, size_t len, char *err, size_t errlen)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `slots` | `struct ww_slot *` |  |  |
| `max` | `int` |  |  |
| `name` | `char *` |  |  |
| `data` | `uint8_t *` |  |  |
| `len` | `size_t` |  |  |
| `err` | `char *` |  |  |
| `errlen` | `size_t` |  |  |

**Returns:** `int`

*Calls:* [`ww_slot_find`](#ww_slot_find)

---

<a id="ww_slot_call"></a>

### `ww_slot_call`

`function` | [core/ww_slot.c:172](../../core/ww_slot.c#L172)

```c
int ww_slot_call(struct ww_slot *slots, int max, const char *name, const char *func, int argc, uint64_t *args, int64_t *ret, char *err, size_t errlen)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `slots` | `struct ww_slot *` |  |  |
| `max` | `int` |  |  |
| `name` | `char *` |  |  |
| `func` | `char *` |  |  |
| `argc` | `int` |  |  |
| `args` | `uint64_t *` |  |  |
| `ret` | `int64_t *` |  |  |
| `err` | `char *` |  |  |
| `errlen` | `size_t` |  |  |

**Returns:** `int`

*Calls:* [`ww_slot_find`](#ww_slot_find)

---

<a id="ww_slot_drop"></a>

### `ww_slot_drop`

`function` | [core/ww_slot.c:219](../../core/ww_slot.c#L219)

```c
int ww_slot_drop(struct ww_slot *slots, int max, const char *name)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `slots` | `struct ww_slot *` |  |  |
| `max` | `int` |  |  |
| `name` | `char *` |  |  |

**Returns:** `int`

*Calls:* [`ww_slot_find`](#ww_slot_find)

---

<a id="ww_slot_destroy_all"></a>

### `ww_slot_destroy_all`

`function` | [core/ww_slot.c:229](../../core/ww_slot.c#L229)

```c
void ww_slot_destroy_all(struct ww_slot *slots, int max)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `slots` | `struct ww_slot *` |  |  |
| `max` | `int` |  |  |

---

<a id="ww_slot_list"></a>

### `ww_slot_list`

`function` | [core/ww_slot.c:238](../../core/ww_slot.c#L238)

```c
int ww_slot_list(struct ww_slot *slots, int max, FILE *out)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `slots` | `struct ww_slot *` |  |  |
| `max` | `int` |  |  |
| `out` | `FILE *` |  |  |

**Returns:** `int`

---

## Macros

<a id="_gnu_source"></a>

### `_GNU_SOURCE`

`macro` | [core/ww_slot.c:2](../../core/ww_slot.c#L2)

```c
#define _GNU_SOURCE
```

---
