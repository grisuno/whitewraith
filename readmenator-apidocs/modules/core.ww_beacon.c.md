# `core/ww_beacon.c`

> Source: [core/ww_beacon.c:1](../../core/ww_beacon.c#L1) | language `c` | coverage 0.0% | [API index](../index.md)

## Contents

- **Structs:** [`c2_entry`](#c2_entry), [`ww_settings`](#ww_settings), [`outbuf`](#outbuf)
- **Functions:** [`main`](#main)
- **Macros:** [`_GNU_SOURCE`](#_gnu_source), [`WW_MAX_C2`](#ww_max_c2), [`WW_MAX_SETTINGS`](#ww_max_settings), [`WW_OUT_MAX`](#ww_out_max)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class c2_entry
    <<struct>> c2_entry
    class ww_settings
    <<struct>> ww_settings
    class outbuf
    <<struct>> outbuf
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_core_ww_beacon_c__main(["main"])
    n_core_ww_crypto_h__ww_key_load["ww_crypto.ww_key_load"]
    n_core_ww_crypto_h__ww_rat_key_resolve["ww_crypto.ww_rat_key_resolve"]
    n_core_ww_slot_h__ww_slot_destroy_all["ww_slot.ww_slot_destroy_all"]
    n_core_ww_beacon_c__main -.-> n_core_ww_crypto_h__ww_key_load
    n_core_ww_beacon_c__main -.-> n_core_ww_crypto_h__ww_rat_key_resolve
    n_core_ww_beacon_c__main -.-> n_core_ww_slot_h__ww_slot_destroy_all
```

## Structs

<a id="c2_entry"></a>

### `c2_entry`

`struct` | [core/ww_beacon.c:45](../../core/ww_beacon.c#L45)

```c
struct c2_entry
```

---

<a id="ww_settings"></a>

### `ww_settings`

`struct` | [core/ww_beacon.c:49](../../core/ww_beacon.c#L49)

```c
struct ww_settings
```

---

<a id="outbuf"></a>

### `outbuf`

`struct` | [core/ww_beacon.c:235](../../core/ww_beacon.c#L235)

```c
struct outbuf
```

---

## Functions

<a id="main"></a>

### `main`

`function` | [core/ww_beacon.c:622](../../core/ww_beacon.c#L622)

```c
int main(int argc, char **argv)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `argc` | `int` |  |  |
| `argv` | `char **` |  |  |

**Returns:** `int`

*Calls:* [`ww_key_load`](core.ww_crypto.h.md#ww_key_load), [`ww_rat_key_resolve`](core.ww_crypto.h.md#ww_rat_key_resolve), [`ww_slot_destroy_all`](core.ww_slot.h.md#ww_slot_destroy_all)

---

## Macros

<a id="_gnu_source"></a>

### `_GNU_SOURCE`

`macro` | [core/ww_beacon.c:12](../../core/ww_beacon.c#L12)

```c
#define _GNU_SOURCE
```

---

<a id="ww_max_c2"></a>

### `WW_MAX_C2`

`macro` | [core/ww_beacon.c:41](../../core/ww_beacon.c#L41)

```c
#define WW_MAX_C2
```

---

<a id="ww_max_settings"></a>

### `WW_MAX_SETTINGS`

`macro` | [core/ww_beacon.c:42](../../core/ww_beacon.c#L42)

```c
#define WW_MAX_SETTINGS
```

---

<a id="ww_out_max"></a>

### `WW_OUT_MAX`

`macro` | [core/ww_beacon.c:43](../../core/ww_beacon.c#L43)

```c
#define WW_OUT_MAX
```

---
