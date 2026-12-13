# `core/ww_launch.c`

> Source: [core/ww_launch.c:1](../../core/ww_launch.c#L1) | language `c` | coverage 0.0% | [API index](../index.md)

## Contents

- **Structs:** [`opts`](#opts), [`seen`](#seen)
- **Functions:** [`main`](#main)
- **Macros:** [`_GNU_SOURCE`](#_gnu_source), [`MAX_SEEN`](#max_seen), [`SAMPLE_SLEEP_US`](#sample_sleep_us), [`GATE_SAMPLES`](#gate_samples), [`GATE_MAX_ROUNDS`](#gate_max_rounds), [`SAMPLE_BYTE_CAP`](#sample_byte_cap), [`SCAN_WINDOW`](#scan_window), [`SCAN_WINDOWS`](#scan_windows), [`SCAN_TRIES`](#scan_tries), [`CANARY_PREFIX`](#canary_prefix), [`CANARY_MAX`](#canary_max), [`ww_execveat`](#ww_execveat)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class opts
    <<struct>> opts
    class seen
    <<struct>> seen
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_core_ww_launch_c__main(["main"])
    n_core_ww_tasking_h__ww_tasking_pack["ww_tasking.ww_tasking_pack"]
    n_core_ww_tasking_h__ww_tasking_unpack["ww_tasking.ww_tasking_unpack"]
    n_ww_runner_py__run_profile["runner.run_profile"]
    n_core_ww_launch_c__main -.-> n_core_ww_tasking_h__ww_tasking_pack
    n_core_ww_launch_c__main -.-> n_core_ww_tasking_h__ww_tasking_unpack
    n_core_ww_launch_c__main -.-> n_ww_runner_py__run_profile
```

## Structs

<a id="opts"></a>

### `opts`

`struct` | [core/ww_launch.c:48](../../core/ww_launch.c#L48)

```c
struct opts
```

---

<a id="seen"></a>

### `seen`

`struct` | [core/ww_launch.c:343](../../core/ww_launch.c#L343)

```c
struct seen
```

---

## Functions

<a id="main"></a>

### `main`

`function` | [core/ww_launch.c:849](../../core/ww_launch.c#L849)

```c
int main(int argc, char **argv)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `argc` | `int` |  |  |
| `argv` | `char **` |  |  |

**Returns:** `int`

*Calls:* [`ww_tasking_pack`](core.ww_tasking.h.md#ww_tasking_pack), [`ww_tasking_unpack`](core.ww_tasking.h.md#ww_tasking_unpack), [`run_profile`](ww.runner.py.md#run_profile)

---

## Macros

<a id="_gnu_source"></a>

### `_GNU_SOURCE`

`macro` | [core/ww_launch.c:2](../../core/ww_launch.c#L2)

```c
#define _GNU_SOURCE
```

---

<a id="max_seen"></a>

### `MAX_SEEN`

`macro` | [core/ww_launch.c:27](../../core/ww_launch.c#L27)

```c
#define MAX_SEEN
```

---

<a id="sample_sleep_us"></a>

### `SAMPLE_SLEEP_US`

`macro` | [core/ww_launch.c:28](../../core/ww_launch.c#L28)

```c
#define SAMPLE_SLEEP_US
```

---

<a id="gate_samples"></a>

### `GATE_SAMPLES`

`macro` | [core/ww_launch.c:29](../../core/ww_launch.c#L29)

```c
#define GATE_SAMPLES
```

---

<a id="gate_max_rounds"></a>

### `GATE_MAX_ROUNDS`

`macro` | [core/ww_launch.c:30](../../core/ww_launch.c#L30)

```c
#define GATE_MAX_ROUNDS
```

---

<a id="sample_byte_cap"></a>

### `SAMPLE_BYTE_CAP`

`macro` | [core/ww_launch.c:31](../../core/ww_launch.c#L31)

```c
#define SAMPLE_BYTE_CAP
```

---

<a id="scan_window"></a>

### `SCAN_WINDOW`

`macro` | [core/ww_launch.c:32](../../core/ww_launch.c#L32)

```c
#define SCAN_WINDOW
```

---

<a id="scan_windows"></a>

### `SCAN_WINDOWS`

`macro` | [core/ww_launch.c:33](../../core/ww_launch.c#L33)

```c
#define SCAN_WINDOWS
```

---

<a id="scan_tries"></a>

### `SCAN_TRIES`

`macro` | [core/ww_launch.c:34](../../core/ww_launch.c#L34)

```c
#define SCAN_TRIES
```

---

<a id="canary_prefix"></a>

### `CANARY_PREFIX`

`macro` | [core/ww_launch.c:35](../../core/ww_launch.c#L35)

```c
#define CANARY_PREFIX
```

---

<a id="canary_max"></a>

### `CANARY_MAX`

`macro` | [core/ww_launch.c:36](../../core/ww_launch.c#L36)

```c
#define CANARY_MAX
```

---

<a id="ww_execveat"></a>

### `ww_execveat`

`macro` | [core/ww_launch.c:45](../../core/ww_launch.c#L45)

```c
#define ww_execveat
```

---
