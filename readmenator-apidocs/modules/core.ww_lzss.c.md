# `core/ww_lzss.c`

> Source: [core/ww_lzss.c:1](../../core/ww_lzss.c#L1) | language `c` | coverage 0.0% | [API index](../index.md)

## Contents

- **Structs:** [`bitw`](#bitw), [`bitr`](#bitr)
- **Functions:** [`ww_lzss_encode`](#ww_lzss_encode), [`ww_lzss_scrub`](#ww_lzss_scrub), [`ww_lzss_decode`](#ww_lzss_decode)
- **Macros:** [`EI`](#ei), [`EJ`](#ej), [`P`](#p), [`N`](#n), [`F`](#f)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class bitw
    <<struct>> bitw
    class bitr
    <<struct>> bitr
```

## Structs

<a id="bitw"></a>

### `bitw`

`struct` | [core/ww_lzss.c:11](../../core/ww_lzss.c#L11)

```c
typedef struct
```

---

<a id="bitr"></a>

### `bitr`

`struct` | [core/ww_lzss.c:114](../../core/ww_lzss.c#L114)

```c
typedef struct
```

---

## Functions

<a id="ww_lzss_encode"></a>

### `ww_lzss_encode`

`function` | [core/ww_lzss.c:47](../../core/ww_lzss.c#L47)

```c
size_t ww_lzss_encode(const uint8_t *in, size_t inlen, uint8_t *out, size_t outcap)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `in` | `uint8_t *` |  |  |
| `inlen` | `size_t` |  |  |
| `out` | `uint8_t *` |  |  |
| `outcap` | `size_t` |  |  |

**Returns:** `size_t`

---

<a id="ww_lzss_scrub"></a>

### `ww_lzss_scrub`

`function` | [core/ww_lzss.c:142](../../core/ww_lzss.c#L142)

```c
void ww_lzss_scrub(void)
```

---

<a id="ww_lzss_decode"></a>

### `ww_lzss_decode`

`function` | [core/ww_lzss.c:147](../../core/ww_lzss.c#L147)

```c
size_t ww_lzss_decode(const uint8_t *in, size_t inlen, uint8_t *out, size_t outcap)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `in` | `uint8_t *` |  |  |
| `inlen` | `size_t` |  |  |
| `out` | `uint8_t *` |  |  |
| `outcap` | `size_t` |  |  |

**Returns:** `size_t`

---

## Macros

<a id="ei"></a>

### `EI`

`macro` | [core/ww_lzss.c:5](../../core/ww_lzss.c#L5)

```c
#define EI
```

---

<a id="ej"></a>

### `EJ`

`macro` | [core/ww_lzss.c:6](../../core/ww_lzss.c#L6)

```c
#define EJ
```

---

<a id="p"></a>

### `P`

`macro` | [core/ww_lzss.c:7](../../core/ww_lzss.c#L7)

```c
#define P
```

---

<a id="n"></a>

### `N`

`macro` | [core/ww_lzss.c:8](../../core/ww_lzss.c#L8)

```c
#define N
```

---

<a id="f"></a>

### `F`

`macro` | [core/ww_lzss.c:9](../../core/ww_lzss.c#L9)

```c
#define F
```

---
