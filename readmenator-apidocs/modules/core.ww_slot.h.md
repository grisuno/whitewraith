# `core/ww_slot.h`

> Source: [core/ww_slot.h:1](../../core/ww_slot.h#L1) | language `h` | coverage 0.0% | [API index](../index.md)

## Contents

- **Structs:** [`ww_slot`](#ww_slot)
- **Functions:** [`ww_slot_find`](#ww_slot_find), [`ww_slot_load`](#ww_slot_load), [`ww_slot_call`](#ww_slot_call), [`ww_slot_drop`](#ww_slot_drop), [`ww_slot_destroy_all`](#ww_slot_destroy_all), [`ww_slot_list`](#ww_slot_list)
- **Macros:** [`WW_MAX_SLOTS`](#ww_max_slots)

## Structs

<a id="ww_slot"></a>

### `ww_slot`

`struct` | [core/ww_slot.h:12](../../core/ww_slot.h#L12)

```c
struct ww_slot
```

---

## Functions

<a id="ww_slot_find"></a>

### `ww_slot_find`

`function` | [core/ww_slot.h:18](../../core/ww_slot.h#L18)

```c
struct ww_slot *ww_slot_find(struct ww_slot *slots, int max, const char *name);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `slots` | `struct ww_slot *` |  |  |
| `max` | `int` |  |  |
| `name` | `char *` |  |  |

**Returns:** `ww_slot *`

---

<a id="ww_slot_load"></a>

### `ww_slot_load`

`function` | [core/ww_slot.h:19](../../core/ww_slot.h#L19)

```c
int ww_slot_load(struct ww_slot *slots, int max, const char *name, const uint8_t *data, size_t len, char *err, size_t errlen);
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

---

<a id="ww_slot_call"></a>

### `ww_slot_call`

`function` | [core/ww_slot.h:21](../../core/ww_slot.h#L21)

```c
int ww_slot_call(struct ww_slot *slots, int max, const char *name, const char *func, int argc, uint64_t *args, int64_t *ret, char *err, size_t errlen);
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

---

<a id="ww_slot_drop"></a>

### `ww_slot_drop`

`function` | [core/ww_slot.h:23](../../core/ww_slot.h#L23)

```c
int ww_slot_drop(struct ww_slot *slots, int max, const char *name);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `slots` | `struct ww_slot *` |  |  |
| `max` | `int` |  |  |
| `name` | `char *` |  |  |

**Returns:** `int`

*Called by:* [`main`](core.ww_host.c.md#main)

---

<a id="ww_slot_destroy_all"></a>

### `ww_slot_destroy_all`

`function` | [core/ww_slot.h:24](../../core/ww_slot.h#L24)

```c
void ww_slot_destroy_all(struct ww_slot *slots, int max);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `slots` | `struct ww_slot *` |  |  |
| `max` | `int` |  |  |

*Called by:* [`main`](core.ww_beacon.c.md#main), [`main`](core.ww_host.c.md#main)

---

<a id="ww_slot_list"></a>

### `ww_slot_list`

`function` | [core/ww_slot.h:25](../../core/ww_slot.h#L25)

```c
int ww_slot_list(struct ww_slot *slots, int max, FILE *out);
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `slots` | `struct ww_slot *` |  |  |
| `max` | `int` |  |  |
| `out` | `FILE *` |  |  |

**Returns:** `int`

*Called by:* [`main`](core.ww_host.c.md#main)

---

## Macros

<a id="ww_max_slots"></a>

### `WW_MAX_SLOTS`

`macro` | [core/ww_slot.h:10](../../core/ww_slot.h#L10)

```c
#define WW_MAX_SLOTS
```

---
