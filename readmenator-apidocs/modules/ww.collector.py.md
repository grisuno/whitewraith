# `ww.collector`

> Source: [ww/collector.py:1](../../ww/collector.py#L1) | language `py` | coverage 40.0% | [API index](../index.md)

Ground-truth collector: strace syscall trace + launcher memory events (+ optional pcap).

## Contents

- **Classes:** [`CollectResult`](#collectresult)
- **Functions:** [`parse_strace`](#parse_strace), [`run`](#run)
- **Constants:** [`PROC_SYSCALLS`](#proc_syscalls), [`RE_PID`](#re_pid), [`RE_EXECVE`](#re_execve), [`RE_EXECVEAT`](#re_execveat), [`RE_MMAP`](#re_mmap), [`RE_MPROTECT`](#re_mprotect), [`RE_MEMFD`](#re_memfd), [`RE_UNLINK`](#re_unlink), [`RE_CLONE`](#re_clone), [`RE_OPENAT`](#re_openat)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_ww_collector_py__run(["run"])
    n_ww_collector_py__CollectResult(["CollectResult"])
    n_ww_collector_py__parse_strace(["parse_strace"])
    n_ww_collector_py__run --> n_ww_collector_py__CollectResult
    n_ww_collector_py__run --> n_ww_collector_py__parse_strace
```

## Classes

<a id="collectresult"></a>

### `CollectResult`

`class` `dataclass` | [ww/collector.py:28](../../ww/collector.py#L28)

Decorators: `@dataclass`

```python
class CollectResult
```

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`launcher_events`](#collectresult-launcher_events) | `list[dict]` | `field(default_factory=list)` |  |
| [`strace_events`](#collectresult-strace_events) | `list[dict]` | `field(default_factory=list)` |  |
| [`pcap_flows`](#collectresult-pcap_flows) | `list[dict]` | `field(default_factory=list)` |  |
| [`exit_code`](#collectresult-exit_code) | `int` | `0` |  |
| [`trace_path`](#collectresult-trace_path) | `Path \| None` | `None` |  |
| [`events_path`](#collectresult-events_path) | `Path \| None` | `None` |  |
| [`pcap_path`](#collectresult-pcap_path) | `Path \| None` | `None` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`merged`](#collectresult-merged) | method |  |

<a id="collectresult-merged"></a>

#### `CollectResult.merged`

`method` | [ww/collector.py:37](../../ww/collector.py#L37)

```python
def merged(self) -> list[dict]
```

**Returns:** `list[dict]`

---

## Functions

<a id="parse_strace"></a>

### `parse_strace`

`function` | [ww/collector.py:53](../../ww/collector.py#L53)

```python
def parse_strace(text: str, t0_ns: int, run_dir: Path | None = None) -> list[dict]
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `text` | `str` |  |  |
| `t0_ns` | `int` |  |  |
| `run_dir` | `Path \| None` | `None` |  |

**Returns:** `list[dict]`

*Called by:* [`run`](#run)

---

<a id="run"></a>

### `run`

`function` | [ww/collector.py:191](../../ww/collector.py#L191)

```python
def run(cmd: list[str], outdir: Path, capture: bool = False, iface: str = 'lo', timeout: int = 180, env: dict | None = None) -> CollectResult
```

Run the launcher under strace and collect every observable event.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `cmd` | `list[str]` |  |  |
| `outdir` | `Path` |  |  |
| `capture` | `bool` | `False` |  |
| `iface` | `str` | `'lo'` |  |
| `timeout` | `int` | `180` |  |
| `env` | `dict \| None` | `None` |  |

**Returns:** `CollectResult`

*Calls:* [`CollectResult`](#collectresult), [`parse_strace`](#parse_strace)

---

## Constants

<a id="proc_syscalls"></a>

### `PROC_SYSCALLS`

`constant` | [ww/collector.py:12](../../ww/collector.py#L12)

```python
PROC_SYSCALLS
```

---

<a id="re_pid"></a>

### `RE_PID`

`constant` | [ww/collector.py:14](../../ww/collector.py#L14)

```python
RE_PID = re.compile('^(\\d+)\\s+')
```

---

<a id="re_execve"></a>

### `RE_EXECVE`

`constant` | [ww/collector.py:15](../../ww/collector.py#L15)

```python
RE_EXECVE = re.compile('execve\\("([^"]*)",\\s*\\[([^\\]]*)\\]')
```

---

<a id="re_execveat"></a>

### `RE_EXECVEAT`

`constant` | [ww/collector.py:16](../../ww/collector.py#L16)

```python
RE_EXECVEAT = re.compile('execveat\\((\\d+)<([^>]*)>[^,]*,\\s*"([^"]*)",\\s*\\[([^\\]]*)\\]')
```

---

<a id="re_mmap"></a>

### `RE_MMAP`

`constant` | [ww/collector.py:17](../../ww/collector.py#L17)

```python
RE_MMAP
```

---

<a id="re_mprotect"></a>

### `RE_MPROTECT`

`constant` | [ww/collector.py:20](../../ww/collector.py#L20)

```python
RE_MPROTECT = re.compile('mprotect\\((0x[0-9a-f]+),\\s*(\\d+),\\s*([^)]+)\\)\\s*=\\s*0')
```

---

<a id="re_memfd"></a>

### `RE_MEMFD`

`constant` | [ww/collector.py:21](../../ww/collector.py#L21)

```python
RE_MEMFD = re.compile('memfd_create\\("([^"]*)"[^)]*\\)\\s*=\\s*(\\d+)')
```

---

<a id="re_unlink"></a>

### `RE_UNLINK`

`constant` | [ww/collector.py:22](../../ww/collector.py#L22)

```python
RE_UNLINK = re.compile('unlink(?:at)?\\((?:[^,]+,\\s*)?"([^"]*)"[^)]*\\)\\s*=\\s*0')
```

---

<a id="re_clone"></a>

### `RE_CLONE`

`constant` | [ww/collector.py:23](../../ww/collector.py#L23)

```python
RE_CLONE = re.compile('(?:clone3?|fork|vfork)\\([^)]*\\)\\s*=\\s*(\\d+)')
```

---

<a id="re_openat"></a>

### `RE_OPENAT`

`constant` | [ww/collector.py:24](../../ww/collector.py#L24)

```python
RE_OPENAT = re.compile('openat\\([^,]+, "([^"]*)"[^)]*\\)\\s*=\\s*(\\d+)')
```

---
