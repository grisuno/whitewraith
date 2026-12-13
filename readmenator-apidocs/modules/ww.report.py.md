# `ww.report`

> Source: [ww/report.py:1](../../ww/report.py#L1) | language `py` | coverage 25.0% | [API index](../index.md)

Differential coverage matrix across the three execution profiles.

## Contents

- **Functions:** [`signals`](#signals), [`matrix`](#matrix), [`to_markdown`](#to_markdown)
- **Constants:** [`SIGNALS`](#signals)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_ww_report_py__matrix(["matrix"])
    n_ww_report_py__signals(["signals"])
    n_ww_runner_py__manifests_in["runner.manifests_in"]
    n_ww_report_py__matrix --> n_ww_report_py__signals
    n_ww_report_py__matrix -.-> n_ww_runner_py__manifests_in
```

## Functions

<a id="signals"></a>

### `signals`

`function` | [ww/report.py:29](../../ww/report.py#L29)

```python
def signals(man: dict) -> dict[str, Any]
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `man` | `dict` |  |  |

**Returns:** `dict[str, Any]`

*Called by:* [`matrix`](#matrix)

---

<a id="matrix"></a>

### `matrix`

`function` | [ww/report.py:79](../../ww/report.py#L79)

```python
def matrix(run_dir: Path) -> dict[str, dict[str, Any]]
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `run_dir` | `Path` |  |  |

**Returns:** `dict[str, dict[str, Any]]`

*Calls:* [`signals`](#signals), [`manifests_in`](ww.runner.py.md#manifests_in)

*Called by:* [`cmd_report`](ww.cli.py.md#cmd_report)

---

<a id="to_markdown"></a>

### `to_markdown`

`function` | [ww/report.py:88](../../ww/report.py#L88)

```python
def to_markdown(m: dict[str, dict[str, Any]]) -> str
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `m` | `dict[str, dict[str, Any]]` |  |  |

**Returns:** `str`

---

## Constants

<a id="signals"></a>

### `SIGNALS`

`constant` | [ww/report.py:11](../../ww/report.py#L11)

```python
SIGNALS
```

---
