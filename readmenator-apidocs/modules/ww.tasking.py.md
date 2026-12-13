# `ww.tasking`

> Source: [ww/tasking.py:1](../../ww/tasking.py#L1) | language `py` | coverage 20.0% | [API index](../index.md)

WWT1 tasking frame: LZSS (Okumura EI=11/EJ=4), AES-256-CFB, or both.

## Contents

- **Functions:** [`lzss_encode`](#lzss_encode), [`lzss_decode`](#lzss_decode), [`pack`](#pack), [`unpack`](#unpack)
- **Constants:** [`MAGIC`](#magic), [`HDR`](#hdr), [`VERSION`](#version), [`MODE_LZSS`](#mode_lzss), [`MODE_AES`](#mode_aes), [`MODE_AES_LZSS`](#mode_aes_lzss), [`MODE_NAMES`](#mode_names), [`NAME_MODES`](#name_modes), [`EI`](#ei), [`EJ`](#ej), [`P`](#p), [`N`](#n), [`F`](#f)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_ww_tasking_py__pack(["pack"])
    n_ww_tasking_py__lzss_encode(["lzss_encode"])
    n_ww_tasking_py__unpack(["unpack"])
    n_ww_tasking_py__lzss_decode(["lzss_decode"])
    n_ww_tasking_py__pack --> n_ww_tasking_py__lzss_encode
    n_ww_tasking_py__unpack --> n_ww_tasking_py__lzss_decode
```

## Functions

<a id="lzss_encode"></a>

### `lzss_encode`

`function` | [ww/tasking.py:75](../../ww/tasking.py#L75)

```python
def lzss_encode(data: bytes) -> bytes
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `data` | `bytes` |  |  |

**Returns:** `bytes`

*Called by:* [`pack`](#pack)

---

<a id="lzss_decode"></a>

### `lzss_decode`

`function` | [ww/tasking.py:130](../../ww/tasking.py#L130)

```python
def lzss_decode(data: bytes, outlen: int | None = None) -> bytes
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `data` | `bytes` |  |  |
| `outlen` | `int \| None` | `None` |  |

**Returns:** `bytes`

*Called by:* [`unpack`](#unpack)

---

<a id="pack"></a>

### `pack`

`function` | [ww/tasking.py:179](../../ww/tasking.py#L179)

```python
def pack(data: bytes, mode: int = MODE_LZSS, key: bytes | None = None) -> bytes
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `data` | `bytes` |  |  |
| `mode` | `int` | `MODE_LZSS` |  |
| `key` | `bytes \| None` | `None` |  |

**Returns:** `bytes`

**Raises**

- `ValueError`: (raised in the body, not documented)

*Calls:* [`lzss_encode`](#lzss_encode)

*Called by:* [`cmd_pack`](ww.cli.py.md#cmd_pack), [`compile_cvm`](ww.hostctl.py.md#compile_cvm), [`run_profile`](ww.runner.py.md#run_profile)

---

<a id="unpack"></a>

### `unpack`

`function` | [ww/tasking.py:197](../../ww/tasking.py#L197)

```python
def unpack(frame: bytes, key: bytes | None = None) -> bytes
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `frame` | `bytes` |  |  |
| `key` | `bytes \| None` | `None` |  |

**Returns:** `bytes`

**Raises**

- `ValueError`: (raised in the body, not documented)

*Calls:* [`lzss_decode`](#lzss_decode)

---

## Constants

<a id="magic"></a>

### `MAGIC`

`constant` | [ww/tasking.py:8](../../ww/tasking.py#L8)

```python
MAGIC = b'WWT1'
```

---

<a id="hdr"></a>

### `HDR`

`constant` | [ww/tasking.py:9](../../ww/tasking.py#L9)

```python
HDR = 16
```

---

<a id="version"></a>

### `VERSION`

`constant` | [ww/tasking.py:10](../../ww/tasking.py#L10)

```python
VERSION = 1
```

---

<a id="mode_lzss"></a>

### `MODE_LZSS`

`constant` | [ww/tasking.py:12](../../ww/tasking.py#L12)

```python
MODE_LZSS = 0
```

---

<a id="mode_aes"></a>

### `MODE_AES`

`constant` | [ww/tasking.py:13](../../ww/tasking.py#L13)

```python
MODE_AES = 1
```

---

<a id="mode_aes_lzss"></a>

### `MODE_AES_LZSS`

`constant` | [ww/tasking.py:14](../../ww/tasking.py#L14)

```python
MODE_AES_LZSS = 2
```

---

<a id="mode_names"></a>

### `MODE_NAMES`

`constant` | [ww/tasking.py:16](../../ww/tasking.py#L16)

```python
MODE_NAMES = {'lzss': MODE_LZSS, 'aes': MODE_AES, 'aes-lzss': MODE_AES_LZSS}
```

---

<a id="name_modes"></a>

### `NAME_MODES`

`constant` | [ww/tasking.py:21](../../ww/tasking.py#L21)

```python
NAME_MODES = {v: k for k, v in MODE_NAMES.items()}
```

---

<a id="ei"></a>

### `EI`

`constant` | [ww/tasking.py:23](../../ww/tasking.py#L23)

```python
EI = 11
```

---

<a id="ej"></a>

### `EJ`

`constant` | [ww/tasking.py:24](../../ww/tasking.py#L24)

```python
EJ = 4
```

---

<a id="p"></a>

### `P`

`constant` | [ww/tasking.py:25](../../ww/tasking.py#L25)

```python
P = 1
```

---

<a id="n"></a>

### `N`

`constant` | [ww/tasking.py:26](../../ww/tasking.py#L26)

```python
N = 1 << EI
```

---

<a id="f"></a>

### `F`

`constant` | [ww/tasking.py:27](../../ww/tasking.py#L27)

```python
F = (1 << EJ) + P
```

---
