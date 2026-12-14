# `ww.validate`

> Source: [ww/validate.py:1](../../ww/validate.py#L1) | language `py` | coverage 11.8% | [API index](../index.md)

Rule pack validation: YARA, Sigma (subset), Suricata content, plus engine skips.

## Contents

- **Classes:** [`RuleResult`](#ruleresult), [`Report`](#report)
- **Functions:** [`validate_yara`](#validate_yara), [`validate_sigma`](#validate_sigma), [`validate_suricata`](#validate_suricata), [`validate_other`](#validate_other), [`validate_canary_contract`](#validate_canary_contract), [`validate_expectations`](#validate_expectations), [`validate_pack`](#validate_pack), [`validate_schema`](#validate_schema), [`run_validation`](#run_validation)
- **Constants:** [`ROOT`](#root), [`RULES`](#rules), [`SIGNAL_RULES`](#signal_rules)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class RuleResult
    RuleResult : str engine
    RuleResult : str rule
    RuleResult : str profile
    RuleResult : bool expected
    RuleResult : bool fired
    RuleResult : str status
    RuleResult : str detail
    RuleResult : as_dict()
    class Report
    Report : list[RuleResult] results
    Report : add()
    Report : summary()
    Report : failed()
    Report : to_markdown()
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_ww_validate_py__Report_to_markdown(["Report.to_markdown"])
    n_ww_validate_py__Report_summary(["Report.summary"])
    n_ww_validate_py__validate_yara(["validate_yara"])
    n_ww_validate_py__Report_add(["Report.add"])
    n_ww_validate_py__RuleResult(["RuleResult"])
    n_ww_validate_py__validate_sigma(["validate_sigma"])
    n_ww_validate_py__validate_suricata(["validate_suricata"])
    n_ww_validate_py__validate_other(["validate_other"])
    n_ww_validate_py__validate_canary_contract(["validate_canary_contract"])
    n_ww_validate_py__validate_expectations(["validate_expectations"])
    n_ww_validate_py__validate_pack(["validate_pack"])
    n_ww_validate_py__validate_schema(["validate_schema"])
    n_ww_validate_py__run_validation(["run_validation"])
    n_ww_validate_py__Report(["Report"])
    n_ww_validate_py__Report_to_markdown --> n_ww_validate_py__Report_summary
    n_ww_validate_py__validate_yara --> n_ww_validate_py__Report_add
    n_ww_validate_py__validate_yara --> n_ww_validate_py__RuleResult
    n_ww_validate_py__validate_sigma --> n_ww_validate_py__Report_add
    n_ww_validate_py__validate_sigma --> n_ww_validate_py__RuleResult
    n_ww_validate_py__validate_suricata --> n_ww_validate_py__Report_add
    n_ww_validate_py__validate_suricata --> n_ww_validate_py__RuleResult
    n_ww_validate_py__validate_other --> n_ww_validate_py__Report_add
    n_ww_validate_py__validate_other --> n_ww_validate_py__RuleResult
    n_ww_validate_py__validate_canary_contract --> n_ww_validate_py__Report_add
    n_ww_validate_py__validate_canary_contract --> n_ww_validate_py__RuleResult
    n_ww_validate_py__validate_expectations --> n_ww_validate_py__Report_add
    n_ww_validate_py__validate_expectations --> n_ww_validate_py__RuleResult
    n_ww_validate_py__validate_pack --> n_ww_validate_py__Report_add
    n_ww_validate_py__validate_pack --> n_ww_validate_py__RuleResult
    n_ww_validate_py__validate_schema --> n_ww_validate_py__Report_add
    n_ww_validate_py__validate_schema --> n_ww_validate_py__RuleResult
    n_ww_validate_py__run_validation --> n_ww_validate_py__Report
    n_ww_validate_py__run_validation --> n_ww_validate_py__validate_canary_contract
    n_ww_validate_py__run_validation --> n_ww_validate_py__validate_expectations
    n_ww_validate_py__run_validation --> n_ww_validate_py__validate_other
    n_ww_validate_py__run_validation --> n_ww_validate_py__validate_pack
    n_ww_validate_py__run_validation --> n_ww_validate_py__validate_schema
    n_ww_validate_py__run_validation --> n_ww_validate_py__validate_sigma
```

## Classes

<a id="ruleresult"></a>

### `RuleResult`

`class` `dataclass` | [ww/validate.py:19](../../ww/validate.py#L19)

Decorators: `@dataclass`

```python
class RuleResult
```

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`engine`](#ruleresult-engine) | `str` |  |  |
| [`rule`](#ruleresult-rule) | `str` |  |  |
| [`profile`](#ruleresult-profile) | `str` |  |  |
| [`expected`](#ruleresult-expected) | `bool` |  |  |
| [`fired`](#ruleresult-fired) | `bool` |  |  |
| [`status`](#ruleresult-status) | `str` |  |  |
| [`detail`](#ruleresult-detail) | `str` | `''` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`as_dict`](#ruleresult-as_dict) | method |  |

<a id="ruleresult-as_dict"></a>

#### `RuleResult.as_dict`

`method` | [ww/validate.py:28](../../ww/validate.py#L28)

```python
def as_dict(self) -> dict[str, Any]
```

**Returns:** `dict[str, Any]`

---

<a id="report"></a>

### `Report`

`class` `dataclass` | [ww/validate.py:33](../../ww/validate.py#L33)

Decorators: `@dataclass`

```python
class Report
```

**Attributes**

| Name | Type | Default | Description |
|---|---|---|---|
| [`results`](#report-results) | `list[RuleResult]` | `field(default_factory=list)` |  |

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`add`](#report-add) | method |  |
| [`summary`](#report-summary) | method |  |
| [`failed`](#report-failed) | method |  |
| [`to_markdown`](#report-to_markdown) | method |  |

<a id="report-add"></a>

#### `Report.add`

`method` | [ww/validate.py:36](../../ww/validate.py#L36)

```python
def add(self, r: RuleResult) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `r` | `RuleResult` |  |  |

*Called by:* [`validate_canary_contract`](#validate_canary_contract), [`validate_expectations`](#validate_expectations), [`validate_other`](#validate_other), [`validate_pack`](#validate_pack), [`validate_schema`](#validate_schema), [`validate_sigma`](#validate_sigma), [`validate_suricata`](#validate_suricata), [`validate_yara`](#validate_yara)

<a id="report-summary"></a>

#### `Report.summary`

`method` | [ww/validate.py:39](../../ww/validate.py#L39)

```python
def summary(self) -> dict[str, Any]
```

**Returns:** `dict[str, Any]`

*Called by:* [`Report.to_markdown`](#report-to_markdown)

<a id="report-failed"></a>

#### `Report.failed`

`method` | [ww/validate.py:65](../../ww/validate.py#L65)

```python
def failed(self) -> list[RuleResult]
```

**Returns:** `list[RuleResult]`

<a id="report-to_markdown"></a>

#### `Report.to_markdown`

`method` | [ww/validate.py:68](../../ww/validate.py#L68)

```python
def to_markdown(self) -> str
```

**Returns:** `str`

*Calls:* [`Report.summary`](#report-summary)

---

## Functions

<a id="validate_yara"></a>

### `validate_yara`

`function` | [ww/validate.py:105](../../ww/validate.py#L105)

```python
def validate_yara(manifests: list[dict], report: Report, rules_dir: Path) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `manifests` | `list[dict]` |  |  |
| `report` | `Report` |  |  |
| `rules_dir` | `Path` |  |  |

*Calls:* [`Report.add`](#report-add), [`RuleResult`](#ruleresult)

*Called by:* [`run_validation`](#run_validation)

---

<a id="validate_sigma"></a>

### `validate_sigma`

`function` | [ww/validate.py:245](../../ww/validate.py#L245)

```python
def validate_sigma(manifests: list[dict], report: Report, rules_dir: Path) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `manifests` | `list[dict]` |  |  |
| `report` | `Report` |  |  |
| `rules_dir` | `Path` |  |  |

*Calls:* [`Report.add`](#report-add), [`RuleResult`](#ruleresult)

*Called by:* [`run_validation`](#run_validation)

---

<a id="validate_suricata"></a>

### `validate_suricata`

`function` | [ww/validate.py:307](../../ww/validate.py#L307)

```python
def validate_suricata(manifests: list[dict], report: Report, rules_dir: Path) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `manifests` | `list[dict]` |  |  |
| `report` | `Report` |  |  |
| `rules_dir` | `Path` |  |  |

*Calls:* [`Report.add`](#report-add), [`RuleResult`](#ruleresult)

*Called by:* [`run_validation`](#run_validation)

---

<a id="validate_other"></a>

### `validate_other`

`function` | [ww/validate.py:352](../../ww/validate.py#L352)

```python
def validate_other(manifests: list[dict], report: Report, rules_dir: Path) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `manifests` | `list[dict]` |  |  |
| `report` | `Report` |  |  |
| `rules_dir` | `Path` |  |  |

*Calls:* [`Report.add`](#report-add), [`RuleResult`](#ruleresult)

*Called by:* [`run_validation`](#run_validation)

---

<a id="validate_canary_contract"></a>

### `validate_canary_contract`

`function` | [ww/validate.py:379](../../ww/validate.py#L379)

```python
def validate_canary_contract(manifests: list[dict], report: Report) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `manifests` | `list[dict]` |  |  |
| `report` | `Report` |  |  |

*Calls:* [`Report.add`](#report-add), [`RuleResult`](#ruleresult)

*Called by:* [`run_validation`](#run_validation)

---

<a id="validate_expectations"></a>

### `validate_expectations`

`function` | [ww/validate.py:412](../../ww/validate.py#L412)

```python
def validate_expectations(manifests: list[dict], report: Report) -> None
```

Cross-check hand-authored expected_detections against measured signals.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `manifests` | `list[dict]` |  |  |
| `report` | `Report` |  |  |

*Calls:* [`Report.add`](#report-add), [`RuleResult`](#ruleresult)

*Called by:* [`run_validation`](#run_validation)

---

<a id="validate_pack"></a>

### `validate_pack`

`function` | [ww/validate.py:442](../../ww/validate.py#L442)

```python
def validate_pack(manifests: list[dict], report: Report) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `manifests` | `list[dict]` |  |  |
| `report` | `Report` |  |  |

*Calls:* [`Report.add`](#report-add), [`RuleResult`](#ruleresult)

*Called by:* [`run_validation`](#run_validation)

---

<a id="validate_schema"></a>

### `validate_schema`

`function` | [ww/validate.py:458](../../ww/validate.py#L458)

```python
def validate_schema(manifests: list[dict], report: Report) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `manifests` | `list[dict]` |  |  |
| `report` | `Report` |  |  |

*Calls:* [`Report.add`](#report-add), [`RuleResult`](#ruleresult)

*Called by:* [`run_validation`](#run_validation)

---

<a id="run_validation"></a>

### `run_validation`

`function` | [ww/validate.py:475](../../ww/validate.py#L475)

```python
def run_validation(run_dir: Path | None = None, scenario_id: str | None = None, rules_dir: Path = RULES) -> Report
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `run_dir` | `Path \| None` | `None` |  |
| `scenario_id` | `str \| None` | `None` |  |
| `rules_dir` | `Path` | `RULES` |  |

**Returns:** `Report`

*Calls:* [`Report`](#report), [`validate_canary_contract`](#validate_canary_contract), [`validate_expectations`](#validate_expectations), [`validate_other`](#validate_other), [`validate_pack`](#validate_pack), [`validate_schema`](#validate_schema), [`validate_sigma`](#validate_sigma), [`validate_suricata`](#validate_suricata), [`validate_yara`](#validate_yara)

*Called by:* [`cmd_validate`](ww.cli.py.md#cmd_validate)

---

## Constants

<a id="root"></a>

### `ROOT`

`constant` | [ww/validate.py:14](../../ww/validate.py#L14)

```python
ROOT = Path(__file__).resolve().parent.parent
```

---

<a id="rules"></a>

### `RULES`

`constant` | [ww/validate.py:15](../../ww/validate.py#L15)

```python
RULES = ROOT / 'rules'
```

---

<a id="signal_rules"></a>

### `SIGNAL_RULES`

`constant` | [ww/validate.py:403](../../ww/validate.py#L403)

```python
SIGNAL_RULES
```

---
