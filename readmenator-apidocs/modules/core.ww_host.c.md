# `core/ww_host.c`

> Source: [core/ww_host.c:1](../../core/ww_host.c#L1) | language `c` | coverage 0.0% | [API index](../index.md)

## Contents

- **Functions:** [`main`](#main)
- **Macros:** [`_GNU_SOURCE`](#_gnu_source)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_core_ww_host_c__main(["main"])
    n_core_ww_slot_h__ww_slot_destroy_all["ww_slot.ww_slot_destroy_all"]
    n_core_ww_slot_h__ww_slot_drop["ww_slot.ww_slot_drop"]
    n_core_ww_slot_h__ww_slot_list["ww_slot.ww_slot_list"]
    n_core_ww_host_c__main -.-> n_core_ww_slot_h__ww_slot_destroy_all
    n_core_ww_host_c__main -.-> n_core_ww_slot_h__ww_slot_drop
    n_core_ww_host_c__main -.-> n_core_ww_slot_h__ww_slot_list
```

## Functions

<a id="main"></a>

### `main`

`function` | [core/ww_host.c:124](../../core/ww_host.c#L124)

```c
int main(void)
```

**Returns:** `int`

*Calls:* [`ww_slot_destroy_all`](core.ww_slot.h.md#ww_slot_destroy_all), [`ww_slot_drop`](core.ww_slot.h.md#ww_slot_drop), [`ww_slot_list`](core.ww_slot.h.md#ww_slot_list)

---

## Macros

<a id="_gnu_source"></a>

### `_GNU_SOURCE`

`macro` | [core/ww_host.c:2](../../core/ww_host.c#L2)

```c
#define _GNU_SOURCE
```

---
