# `rules.volatility.ww_cvm_scan`

> Source: [rules/volatility/ww_cvm_scan.py:1](../../rules/volatility/ww_cvm_scan.py#L1) | language `py` | coverage 50.0% | [API index](../index.md)

Volatility 3 plugin: scan process memory for CVM v2 modules (magic CVM\x04).

Usage (once volatility3 is installed):
    vol -f dump.lime -r ww.rules --plugin-dirs rules/volatility wwcvmscan

## Contents

- **Classes:** [`WWCvmScan`](#wwcvmscan)
- **Constants:** [`MAGIC`](#magic)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class WWCvmScan
    WWCvmScan : get_requirements()
    WWCvmScan : run()
```

## Classes

<a id="wwcvmscan"></a>

### `WWCvmScan`

`class` | [rules/volatility/ww_cvm_scan.py:20](../../rules/volatility/ww_cvm_scan.py#L20)

```python
class WWCvmScan(interfaces.plugins.PluginInterface)
```

Bases: `interfaces.plugins.PluginInterface`

Scan process address spaces for CVM v2 module magic.

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`get_requirements`](#wwcvmscan-get_requirements) | classmethod |  |
| [`run`](#wwcvmscan-run) | method |  |

<a id="wwcvmscan-get_requirements"></a>

#### `WWCvmScan.get_requirements`

`classmethod` | [rules/volatility/ww_cvm_scan.py:27](../../rules/volatility/ww_cvm_scan.py#L27)

Decorators: `@classmethod`

```python
def get_requirements(cls) -> List[interfaces.configuration.RequirementInterface]
```

**Returns:** `List[interfaces.configuration.RequirementInterface]`

<a id="wwcvmscan-run"></a>

#### `WWCvmScan.run`

`method` | [rules/volatility/ww_cvm_scan.py:66](../../rules/volatility/ww_cvm_scan.py#L66)

```python
def run(self)
```

---

## Constants

<a id="magic"></a>

### `MAGIC`

`constant` | [rules/volatility/ww_cvm_scan.py:17](../../rules/volatility/ww_cvm_scan.py#L17)

```python
MAGIC = b'CVM\x04'
```

---
