# `ww.cli`

> Source: [ww/cli.py:1](../../ww/cli.py#L1) | language `py` | coverage 7.1% | [API index](../index.md)

ww CLI: build, pack, run, validate, report, keygen, verify.

## Contents

- **Functions:** [`cmd_build`](#cmd_build), [`cmd_pack`](#cmd_pack), [`cmd_keygen`](#cmd_keygen), [`cmd_run`](#cmd_run), [`cmd_validate`](#cmd_validate), [`cmd_report`](#cmd_report), [`cmd_verify`](#cmd_verify), [`cmd_collect`](#cmd_collect), [`cmd_lazyc2`](#cmd_lazyc2), [`cmd_ratkey`](#cmd_ratkey), [`cmd_cbeacon`](#cmd_cbeacon), [`build_parser`](#build_parser), [`main`](#main)
- **Constants:** [`ROOT`](#root), [`ARTIFACTS`](#artifacts), [`KEYS`](#keys)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_ww_cli_py__main(["main"])
    n_ww_cli_py__build_parser(["build_parser"])
    n_ww_cli_py__cmd_cbeacon(["cmd_cbeacon"])
    n_ww_cli_py__cmd_pack(["cmd_pack"])
    n_ww_tasking_py__pack["tasking.pack"]
    n_ww_cli_py__cmd_run(["cmd_run"])
    n_ww_runner_py__load_scenario["runner.load_scenario"]
    n_ww_runner_py__run_scenario["runner.run_scenario"]
    n_ww_cli_py__cmd_validate(["cmd_validate"])
    n_ww_validate_py__run_validation["validate.run_validation"]
    n_ww_cli_py__cmd_report(["cmd_report"])
    n_ww_report_py__matrix["report.matrix"]
    n_ww_runner_py__latest_run["runner.latest_run"]
    n_ww_cli_py__cmd_lazyc2(["cmd_lazyc2"])
    n_ww_lazyc2_link_py__LazyC2Link___init__["lazyc2_link.LazyC2Link.__init__"]
    n_ww_lazyc2_link_py__LazyC2Link_poll["lazyc2_link.LazyC2Link.poll"]
    n_ww_lazyc2_link_py__LazyC2Link_report_manifest["lazyc2_link.LazyC2Link.report_manifest"]
    n_ww_cli_py__cmd_ratkey(["cmd_ratkey"])
    n_ww_lazyc2_link_py__load_rat_key["lazyc2_link.load_rat_key"]
    n_ww_cli_py__main --> n_ww_cli_py__build_parser
    n_ww_cli_py__main --> n_ww_cli_py__cmd_cbeacon
    n_ww_cli_py__cmd_pack -.-> n_ww_tasking_py__pack
    n_ww_cli_py__cmd_run -.-> n_ww_runner_py__load_scenario
    n_ww_cli_py__cmd_run -.-> n_ww_runner_py__run_scenario
    n_ww_cli_py__cmd_validate -.-> n_ww_validate_py__run_validation
    n_ww_cli_py__cmd_report -.-> n_ww_report_py__matrix
    n_ww_cli_py__cmd_report -.-> n_ww_runner_py__latest_run
    n_ww_cli_py__cmd_lazyc2 -.-> n_ww_lazyc2_link_py__LazyC2Link___init__
    n_ww_cli_py__cmd_lazyc2 -.-> n_ww_lazyc2_link_py__LazyC2Link_poll
    n_ww_cli_py__cmd_lazyc2 -.-> n_ww_lazyc2_link_py__LazyC2Link_report_manifest
    n_ww_cli_py__cmd_ratkey -.-> n_ww_lazyc2_link_py__load_rat_key
    n_ww_cli_py__cmd_cbeacon -.-> n_ww_lazyc2_link_py__load_rat_key
```

## Functions

<a id="cmd_build"></a>

### `cmd_build`

`function` | [ww/cli.py:33](../../ww/cli.py#L33)

```python
def cmd_build(args: argparse.Namespace) -> int
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `args` | `argparse.Namespace` |  |  |

**Returns:** `int`

---

<a id="cmd_pack"></a>

### `cmd_pack`

`function` | [ww/cli.py:40](../../ww/cli.py#L40)

```python
def cmd_pack(args: argparse.Namespace) -> int
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `args` | `argparse.Namespace` |  |  |

**Returns:** `int`

*Calls:* [`pack`](ww.tasking.py.md#pack)

---

<a id="cmd_keygen"></a>

### `cmd_keygen`

`function` | [ww/cli.py:49](../../ww/cli.py#L49)

```python
def cmd_keygen(args: argparse.Namespace) -> int
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `args` | `argparse.Namespace` |  |  |

**Returns:** `int`

---

<a id="cmd_run"></a>

### `cmd_run`

`function` | [ww/cli.py:63](../../ww/cli.py#L63)

```python
def cmd_run(args: argparse.Namespace) -> int
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `args` | `argparse.Namespace` |  |  |

**Returns:** `int`

**Raises**

- `SystemExit`: (raised in the body, not documented)

*Calls:* [`load_scenario`](ww.runner.py.md#load_scenario), [`run_scenario`](ww.runner.py.md#run_scenario)

---

<a id="cmd_validate"></a>

### `cmd_validate`

`function` | [ww/cli.py:92](../../ww/cli.py#L92)

```python
def cmd_validate(args: argparse.Namespace) -> int
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `args` | `argparse.Namespace` |  |  |

**Returns:** `int`

*Calls:* [`run_validation`](ww.validate.py.md#run_validation)

---

<a id="cmd_report"></a>

### `cmd_report`

`function` | [ww/cli.py:105](../../ww/cli.py#L105)

```python
def cmd_report(args: argparse.Namespace) -> int
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `args` | `argparse.Namespace` |  |  |

**Returns:** `int`

**Raises**

- `SystemExit`: (raised in the body, not documented)

*Calls:* [`matrix`](ww.report.py.md#matrix), [`latest_run`](ww.runner.py.md#latest_run)

---

<a id="cmd_verify"></a>

### `cmd_verify`

`function` | [ww/cli.py:117](../../ww/cli.py#L117)

```python
def cmd_verify(args: argparse.Namespace) -> int
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `args` | `argparse.Namespace` |  |  |

**Returns:** `int`

---

<a id="cmd_collect"></a>

### `cmd_collect`

`function` | [ww/cli.py:130](../../ww/cli.py#L130)

```python
def cmd_collect(args: argparse.Namespace) -> int
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `args` | `argparse.Namespace` |  |  |

**Returns:** `int`

---

<a id="cmd_lazyc2"></a>

### `cmd_lazyc2`

`function` | [ww/cli.py:139](../../ww/cli.py#L139)

```python
def cmd_lazyc2(args: argparse.Namespace) -> int
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `args` | `argparse.Namespace` |  |  |

**Returns:** `int`

*Calls:* [`LazyC2Link.__init__`](ww.lazyc2_link.py.md#lazyc2link-__init__), [`LazyC2Link.poll`](ww.lazyc2_link.py.md#lazyc2link-poll), [`LazyC2Link.report_manifest`](ww.lazyc2_link.py.md#lazyc2link-report_manifest)

---

<a id="cmd_ratkey"></a>

### `cmd_ratkey`

`function` | [ww/cli.py:149](../../ww/cli.py#L149)

```python
def cmd_ratkey(args: argparse.Namespace) -> int
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `args` | `argparse.Namespace` |  |  |

**Returns:** `int`

**Raises**

- `SystemExit`: (raised in the body, not documented)

*Calls:* [`load_rat_key`](ww.lazyc2_link.py.md#load_rat_key)

---

<a id="cmd_cbeacon"></a>

### `cmd_cbeacon`

`function` | [ww/cli.py:159](../../ww/cli.py#L159)

```python
def cmd_cbeacon(argv: list[str]) -> int
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `argv` | `list[str]` |  |  |

**Returns:** `int`

**Raises**

- `SystemExit`: (raised in the body, not documented)

*Calls:* [`load_rat_key`](ww.lazyc2_link.py.md#load_rat_key)

*Called by:* [`main`](#main)

---

<a id="build_parser"></a>

### `build_parser`

`function` | [ww/cli.py:176](../../ww/cli.py#L176)

```python
def build_parser() -> argparse.ArgumentParser
```

**Returns:** `argparse.ArgumentParser`

*Called by:* [`main`](#main)

---

<a id="main"></a>

### `main`

`function` | [ww/cli.py:251](../../ww/cli.py#L251)

```python
def main(argv: list[str] | None = None) -> int
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `argv` | `list[str] \| None` | `None` |  |

**Returns:** `int`

*Calls:* [`build_parser`](#build_parser), [`cmd_cbeacon`](#cmd_cbeacon)

---

## Constants

<a id="root"></a>

### `ROOT`

`constant` | [ww/cli.py:16](../../ww/cli.py#L16)

```python
ROOT = Path(__file__).resolve().parent.parent
```

---

<a id="artifacts"></a>

### `ARTIFACTS`

`constant` | [ww/cli.py:17](../../ww/cli.py#L17)

```python
ARTIFACTS = ROOT / 'artifacts'
```

---

<a id="keys"></a>

### `KEYS`

`constant` | [ww/cli.py:18](../../ww/cli.py#L18)

```python
KEYS = ARTIFACTS / 'keys'
```

---
