# `ww.hostctl`

> Source: [ww/hostctl.py:1](../../ww/hostctl.py#L1) | language `py` | coverage 23.1% | [API index](../index.md)

Resident CVM host client.

`build/bin/ww_host` keeps compiled CVM modules in memory; this wrapper drives
it over a line protocol and compiles C sources to CVM without touching disk
(WW deframes source -> memfd -> miniGCC -> ld -> CVM bytes).

## Contents

- **Classes:** [`CvmHost`](#cvmhost)
- **Exceptions:** [`CvmHostError`](#cvmhosterror)
- **Functions:** [`compile_cvm`](#compile_cvm)
- **Constants:** [`ROOT`](#root), [`BIN`](#bin), [`HOST_BIN`](#host_bin), [`LAUNCHER`](#launcher)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class CvmHostError
    <<exception>> CvmHostError
    class CvmHost
    CvmHost : __init__()
    CvmHost : start()
    CvmHost : request()
    CvmHost : load()
    CvmHost : call()
    CvmHost : drop()
    CvmHost : jit()
    CvmHost : list()
    CvmHost : stop()
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_ww_hostctl_py__CvmHost_start(["CvmHost.start"])
    n_ww_hostctl_py__CvmHostError(["CvmHostError"])
    n_ww_hostctl_py__CvmHost_request(["CvmHost.request"])
    n_ww_hostctl_py__CvmHost_load(["CvmHost.load"])
    n_ww_hostctl_py__CvmHost_call(["CvmHost.call"])
    n_ww_hostctl_py__CvmHost_drop(["CvmHost.drop"])
    n_ww_hostctl_py__CvmHost_jit(["CvmHost.jit"])
    n_ww_hostctl_py__CvmHost_list(["CvmHost.list"])
    n_ww_hostctl_py__CvmHost_stop(["CvmHost.stop"])
    n_ww_hostctl_py__compile_cvm(["compile_cvm"])
    n_ww_tasking_py__pack["tasking.pack"]
    n_ww_hostctl_py__CvmHost_start --> n_ww_hostctl_py__CvmHostError
    n_ww_hostctl_py__CvmHost_request --> n_ww_hostctl_py__CvmHost_start
    n_ww_hostctl_py__CvmHost_load --> n_ww_hostctl_py__CvmHost_request
    n_ww_hostctl_py__CvmHost_call --> n_ww_hostctl_py__CvmHost_request
    n_ww_hostctl_py__CvmHost_drop --> n_ww_hostctl_py__CvmHost_request
    n_ww_hostctl_py__CvmHost_jit --> n_ww_hostctl_py__CvmHost_request
    n_ww_hostctl_py__CvmHost_list --> n_ww_hostctl_py__CvmHost_start
    n_ww_hostctl_py__CvmHost_stop --> n_ww_hostctl_py__CvmHost_request
    n_ww_hostctl_py__compile_cvm --> n_ww_hostctl_py__CvmHostError
    n_ww_hostctl_py__compile_cvm -.-> n_ww_tasking_py__pack
```

## Classes

<a id="cvmhost"></a>

### `CvmHost`

`class` | [ww/hostctl.py:26](../../ww/hostctl.py#L26)

```python
class CvmHost
```

One long-lived ww_host process; module state survives between calls.

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#cvmhost-__init__) | constructor |  |
| [`start`](#cvmhost-start) | method |  |
| [`request`](#cvmhost-request) | method |  |
| [`load`](#cvmhost-load) | method |  |
| [`call`](#cvmhost-call) | method |  |
| [`drop`](#cvmhost-drop) | method |  |
| [`jit`](#cvmhost-jit) | method |  |
| [`list`](#cvmhost-list) | method |  |
| [`stop`](#cvmhost-stop) | method |  |

<a id="cvmhost-__init__"></a>

#### `CvmHost.__init__`

`constructor` | [ww/hostctl.py:29](../../ww/hostctl.py#L29)

```python
def __init__(self, binary: Path = HOST_BIN) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `binary` | `Path` | `HOST_BIN` |  |

<a id="cvmhost-start"></a>

#### `CvmHost.start`

`method` | [ww/hostctl.py:33](../../ww/hostctl.py#L33)

```python
def start(self) -> 'CvmHost'
```

**Returns:** `'CvmHost'`

**Raises**

- [`CvmHostError`](#cvmhosterror): (raised in the body, not documented)

*Calls:* [`CvmHostError`](#cvmhosterror)

*Called by:* [`CvmHost.list`](#cvmhost-list), [`CvmHost.request`](#cvmhost-request)

<a id="cvmhost-request"></a>

#### `CvmHost.request`

`method` | [ww/hostctl.py:54](../../ww/hostctl.py#L54)

```python
def request(self, line: str) -> str
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `line` | `str` |  |  |

**Returns:** `str`

*Calls:* [`CvmHost.start`](#cvmhost-start)

*Called by:* [`CvmHost.call`](#cvmhost-call), [`CvmHost.drop`](#cvmhost-drop), [`CvmHost.jit`](#cvmhost-jit), [`CvmHost.load`](#cvmhost-load), [`CvmHost.stop`](#cvmhost-stop)

<a id="cvmhost-load"></a>

#### `CvmHost.load`

`method` | [ww/hostctl.py:62](../../ww/hostctl.py#L62)

```python
def load(self, slot: str, data: bytes) -> str
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `slot` | `str` |  |  |
| `data` | `bytes` |  |  |

**Returns:** `str`

*Calls:* [`CvmHost.request`](#cvmhost-request)

<a id="cvmhost-call"></a>

#### `CvmHost.call`

`method` | [ww/hostctl.py:65](../../ww/hostctl.py#L65)

```python
def call(self, slot: str, func: str, args: tuple[int, ...] = ()) -> str
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `slot` | `str` |  |  |
| `func` | `str` |  |  |
| `args` | `tuple[int, ...]` | `()` |  |

**Returns:** `str`

*Calls:* [`CvmHost.request`](#cvmhost-request)

<a id="cvmhost-drop"></a>

#### `CvmHost.drop`

`method` | [ww/hostctl.py:69](../../ww/hostctl.py#L69)

```python
def drop(self, slot: str) -> str
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `slot` | `str` |  |  |

**Returns:** `str`

*Calls:* [`CvmHost.request`](#cvmhost-request)

<a id="cvmhost-jit"></a>

#### `CvmHost.jit`

`method` | [ww/hostctl.py:72](../../ww/hostctl.py#L72)

```python
def jit(self, slot: str, enabled: bool) -> str
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `slot` | `str` |  |  |
| `enabled` | `bool` |  |  |

**Returns:** `str`

*Calls:* [`CvmHost.request`](#cvmhost-request)

<a id="cvmhost-list"></a>

#### `CvmHost.list`

`method` | [ww/hostctl.py:75](../../ww/hostctl.py#L75)

```python
def list(self) -> str
```

**Returns:** `str`

*Calls:* [`CvmHost.start`](#cvmhost-start)

<a id="cvmhost-stop"></a>

#### `CvmHost.stop`

`method` | [ww/hostctl.py:89](../../ww/hostctl.py#L89)

```python
def stop(self) -> None
```

*Calls:* [`CvmHost.request`](#cvmhost-request)

---

## Exceptions

<a id="cvmhosterror"></a>

### `CvmHostError`

`exception` | [ww/hostctl.py:22](../../ww/hostctl.py#L22)

```python
class CvmHostError(RuntimeError)
```

Bases: `RuntimeError`

---

## Functions

<a id="compile_cvm"></a>

### `compile_cvm`

`function` | [ww/hostctl.py:103](../../ww/hostctl.py#L103)

```python
def compile_cvm(source: bytes, pack: bool = True, emit: str = 'cvm') -> bytes
```

Compile C source to CVM in memory; returns the module bytes.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `source` | `bytes` |  |  |
| `pack` | `bool` | `True` |  |
| `emit` | `str` | `'cvm'` |  |

**Returns:** `bytes`

**Raises**

- [`CvmHostError`](#cvmhosterror): (raised in the body, not documented)

*Calls:* [`CvmHostError`](#cvmhosterror), [`pack`](ww.tasking.py.md#pack)

---

## Constants

<a id="root"></a>

### `ROOT`

`constant` | [ww/hostctl.py:16](../../ww/hostctl.py#L16)

```python
ROOT = Path(__file__).resolve().parent.parent
```

---

<a id="bin"></a>

### `BIN`

`constant` | [ww/hostctl.py:17](../../ww/hostctl.py#L17)

```python
BIN = ROOT / 'build' / 'bin'
```

---

<a id="host_bin"></a>

### `HOST_BIN`

`constant` | [ww/hostctl.py:18](../../ww/hostctl.py#L18)

```python
HOST_BIN = BIN / 'ww_host'
```

---

<a id="launcher"></a>

### `LAUNCHER`

`constant` | [ww/hostctl.py:19](../../ww/hostctl.py#L19)

```python
LAUNCHER = BIN / 'ww_launch'
```

---
