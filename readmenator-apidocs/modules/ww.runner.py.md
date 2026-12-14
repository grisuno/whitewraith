# `ww.runner`

> Source: [ww/runner.py:1](../../ww/runner.py#L1) | language `py` | coverage 18.2% | [API index](../index.md)

Scenario runner: tasking -> launcher -> collector -> signed oracle manifest.

## Contents

- **Classes:** [`Scenario`](#scenario)
- **Functions:** [`load_scenario`](#load_scenario), [`profile_label`](#profile_label), [`load_key`](#load_key), [`run_profile`](#run_profile), [`run_host_scenario`](#run_host_scenario), [`run_benign_scenario`](#run_benign_scenario), [`run_scenario`](#run_scenario), [`latest_run`](#latest_run), [`manifests_in`](#manifests_in)
- **Constants:** [`ROOT`](#root), [`LAUNCHER`](#launcher), [`BIN`](#bin), [`PROFILE_KINDS`](#profile_kinds)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_ww_runner_py__load_scenario(["load_scenario"])
    n_ww_runner_py__Scenario(["Scenario"])
    n_ww_runner_py__run_profile(["run_profile"])
    n_ww_runner_py__profile_label(["profile_label"])
    n_ww_runner_py__run_scenario(["run_scenario"])
    n_ww_runner_py__run_benign_scenario(["run_benign_scenario"])
    n_ww_runner_py__run_host_scenario(["run_host_scenario"])
    n_ww_lazyc2_link_py__LazyC2Link___init__["lazyc2_link.LazyC2Link.__init__"]
    n_ww_lazyc2_link_py__LazyC2Link_report_manifest["lazyc2_link.LazyC2Link.report_manifest"]
    n_ww_tasking_py__pack["tasking.pack"]
    n_ww_runner_py__load_scenario --> n_ww_runner_py__Scenario
    n_ww_runner_py__run_profile --> n_ww_runner_py__profile_label
    n_ww_runner_py__run_scenario --> n_ww_runner_py__run_benign_scenario
    n_ww_runner_py__run_scenario --> n_ww_runner_py__run_host_scenario
    n_ww_runner_py__run_scenario --> n_ww_runner_py__run_profile
    n_ww_runner_py__run_profile -.-> n_ww_lazyc2_link_py__LazyC2Link___init__
    n_ww_runner_py__run_profile -.-> n_ww_lazyc2_link_py__LazyC2Link_report_manifest
    n_ww_runner_py__run_profile -.-> n_ww_tasking_py__pack
    n_ww_runner_py__run_host_scenario -.-> n_ww_lazyc2_link_py__LazyC2Link___init__
    n_ww_runner_py__run_host_scenario -.-> n_ww_lazyc2_link_py__LazyC2Link_report_manifest
    n_ww_runner_py__run_benign_scenario -.-> n_ww_lazyc2_link_py__LazyC2Link___init__
    n_ww_runner_py__run_benign_scenario -.-> n_ww_lazyc2_link_py__LazyC2Link_report_manifest
```

## Classes

<a id="scenario"></a>

### `Scenario`

`class` `dataclass` | [ww/runner.py:33](../../ww/runner.py#L33)

Decorators: `@dataclass`

```python
class Scenario
```

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`id`](#scenario-id) | `str` |  |  |
| [`name`](#scenario-name) | `str` |  |  |
| [`payload`](#scenario-payload) | `Path` |  |  |
| [`profiles`](#scenario-profiles) | `list[str]` | `field(default_factory=lambda: ['A', 'B', 'C'])` |  |
| [`c_modes`](#scenario-c_modes) | `list[str]` | `field(default_factory=lambda: ['exec', 'reflect'])` |  |
| [`tasking_mode`](#scenario-tasking_mode) | `str` | `'lzss'` |  |
| [`expected_exit`](#scenario-expected_exit) | `int` | `0` |  |
| [`expected_detections`](#scenario-expected_detections) | `dict[str, list[str]]` | `field(default_factory=dict)` |  |
| [`description`](#scenario-description) | `str` | `''` |  |
| [`kind`](#scenario-kind) | `str` | `'compile'` |  |
| [`driver`](#scenario-driver) | `Path \| None` | `None` |  |
| [`sample_ms`](#scenario-sample_ms) | `int` | `1000` |  |
| [`dir`](#scenario-dir) | `Path \| None` | `None` |  |

---

## Functions

<a id="load_scenario"></a>

### `load_scenario`

`function` | [ww/runner.py:119](../../ww/runner.py#L119)

```python
def load_scenario(path: str | Path) -> Scenario
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `path` | `str \| Path` |  |  |

**Returns:** `Scenario`

*Calls:* [`Scenario`](#scenario)

*Called by:* [`cmd_run`](ww.cli.py.md#cmd_run)

---

<a id="profile_label"></a>

### `profile_label`

`function` | [ww/runner.py:141](../../ww/runner.py#L141)

```python
def profile_label(profile: str, c_mode: str) -> str
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `profile` | `str` |  |  |
| `c_mode` | `str` |  |  |

**Returns:** `str`

*Called by:* [`run_profile`](#run_profile)

---

<a id="load_key"></a>

### `load_key`

`function` | [ww/runner.py:145](../../ww/runner.py#L145)

```python
def load_key(path: Path | None) -> bytes | None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `path` | `Path \| None` |  |  |

**Returns:** `bytes | None`

---

<a id="run_profile"></a>

### `run_profile`

`function` | [ww/runner.py:154](../../ww/runner.py#L154)

```python
def run_profile(scenario: Scenario, profile: str, c_mode: str, outdir: Path, tasking_mode: str, key: bytes | None, sign_key: Path | None, capture: bool = False, lazyc2_url: str | None = None, lazyc2_key: Path | None = None) -> Path
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `scenario` | `Scenario` |  |  |
| `profile` | `str` |  |  |
| `c_mode` | `str` |  |  |
| `outdir` | `Path` |  |  |
| `tasking_mode` | `str` |  |  |
| `key` | `bytes \| None` |  |  |
| `sign_key` | `Path \| None` |  |  |
| `capture` | `bool` | `False` |  |
| `lazyc2_url` | `str \| None` | `None` |  |
| `lazyc2_key` | `Path \| None` | `None` |  |

**Returns:** `Path`

**Raises**

- `RuntimeError`: (raised in the body, not documented)

*Calls:* [`LazyC2Link.__init__`](ww.lazyc2_link.py.md#lazyc2link-__init__), [`LazyC2Link.report_manifest`](ww.lazyc2_link.py.md#lazyc2link-report_manifest), [`profile_label`](#profile_label), [`pack`](ww.tasking.py.md#pack)

*Called by:* [`main`](core.ww_launch.c.md#main), [`run_scenario`](#run_scenario)

---

<a id="run_host_scenario"></a>

### `run_host_scenario`

`function` | [ww/runner.py:258](../../ww/runner.py#L258)

```python
def run_host_scenario(scenario: Scenario, outroot: Path, sign_key: Path | None, capture: bool = False, lazyc2_url: str | None = None, lazyc2_key: Path | None = None) -> Path
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `scenario` | `Scenario` |  |  |
| `outroot` | `Path` |  |  |
| `sign_key` | `Path \| None` |  |  |
| `capture` | `bool` | `False` |  |
| `lazyc2_url` | `str \| None` | `None` |  |
| `lazyc2_key` | `Path \| None` | `None` |  |

**Returns:** `Path`

**Raises**

- `RuntimeError`: (raised in the body, not documented)

*Calls:* [`LazyC2Link.__init__`](ww.lazyc2_link.py.md#lazyc2link-__init__), [`LazyC2Link.report_manifest`](ww.lazyc2_link.py.md#lazyc2link-report_manifest)

*Called by:* [`run_scenario`](#run_scenario)

---

<a id="run_benign_scenario"></a>

### `run_benign_scenario`

`function` | [ww/runner.py:323](../../ww/runner.py#L323)

```python
def run_benign_scenario(scenario: Scenario, outroot: Path, sign_key: Path | None, capture: bool = False, sample_ms: int | None = None, lazyc2_url: str | None = None, lazyc2_key: Path | None = None) -> Path
```

Sample a benign workload with the same sampler: a negative corpus for the rule pack.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `scenario` | `Scenario` |  |  |
| `outroot` | `Path` |  |  |
| `sign_key` | `Path \| None` |  |  |
| `capture` | `bool` | `False` |  |
| `sample_ms` | `int \| None` | `None` |  |
| `lazyc2_url` | `str \| None` | `None` |  |
| `lazyc2_key` | `Path \| None` | `None` |  |

**Returns:** `Path`

**Raises**

- `RuntimeError`: (raised in the body, not documented)

*Calls:* [`LazyC2Link.__init__`](ww.lazyc2_link.py.md#lazyc2link-__init__), [`LazyC2Link.report_manifest`](ww.lazyc2_link.py.md#lazyc2link-report_manifest)

*Called by:* [`run_scenario`](#run_scenario)

---

<a id="run_scenario"></a>

### `run_scenario`

`function` | [ww/runner.py:389](../../ww/runner.py#L389)

```python
def run_scenario(scenario: Scenario, outroot: Path, tasking_mode: str | None = None, key: bytes | None = None, sign_key: Path | None = None, profiles: list[str] | None = None, c_modes: list[str] | None = None, capture: bool = False, lazyc2_url: str | None = None, lazyc2_key: Path | None = None) -> list[Path]
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `scenario` | `Scenario` |  |  |
| `outroot` | `Path` |  |  |
| `tasking_mode` | `str \| None` | `None` |  |
| `key` | `bytes \| None` | `None` |  |
| `sign_key` | `Path \| None` | `None` |  |
| `profiles` | `list[str] \| None` | `None` |  |
| `c_modes` | `list[str] \| None` | `None` |  |
| `capture` | `bool` | `False` |  |
| `lazyc2_url` | `str \| None` | `None` |  |
| `lazyc2_key` | `Path \| None` | `None` |  |

**Returns:** `list[Path]`

*Calls:* [`run_benign_scenario`](#run_benign_scenario), [`run_host_scenario`](#run_host_scenario), [`run_profile`](#run_profile)

*Called by:* [`cmd_run`](ww.cli.py.md#cmd_run)

---

<a id="latest_run"></a>

### `latest_run`

`function` | [ww/runner.py:434](../../ww/runner.py#L434)

```python
def latest_run(scenario_id: str, artifacts_root: Path) -> Path | None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `scenario_id` | `str` |  |  |
| `artifacts_root` | `Path` |  |  |

**Returns:** `Path | None`

*Called by:* [`cmd_report`](ww.cli.py.md#cmd_report)

---

<a id="manifests_in"></a>

### `manifests_in`

`function` | [ww/runner.py:442](../../ww/runner.py#L442)

```python
def manifests_in(run_dir: Path) -> list[Path]
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `run_dir` | `Path` |  |  |

**Returns:** `list[Path]`

*Called by:* [`matrix`](ww.report.py.md#matrix)

---

## Constants

<a id="root"></a>

### `ROOT`

`constant` | [ww/runner.py:20](../../ww/runner.py#L20)

```python
ROOT = Path(__file__).resolve().parent.parent
```

---

<a id="launcher"></a>

### `LAUNCHER`

`constant` | [ww/runner.py:21](../../ww/runner.py#L21)

```python
LAUNCHER = ROOT / 'build' / 'bin' / 'ww_launch'
```

---

<a id="bin"></a>

### `BIN`

`constant` | [ww/runner.py:22](../../ww/runner.py#L22)

```python
BIN = ROOT / 'build' / 'bin'
```

---

<a id="profile_kinds"></a>

### `PROFILE_KINDS`

`constant` | [ww/runner.py:24](../../ww/runner.py#L24)

```python
PROFILE_KINDS
```

---
