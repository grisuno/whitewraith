# `scenarios.S09_frosty_bridge.component`

> Source: [scenarios/S09_frosty_bridge/component.py:1](../../scenarios/S09_frosty_bridge/component.py#L1) | language `py` | coverage 25.0% | [API index](../index.md)

One FrostyStash-style component: net, bridge or system.

The three roles mimic the decomposition of the report: a network component,
a bridge that relays through a local SQLite bus, and a system component that
does the local work. IPC is a unix socket (the Linux analogue of the Windows
Messages the Windows tools use), and every log line carries a GUID plus a
morph-encoded copy of the payload (XOR keyed by the GUID).

## Contents

- **Functions:** [`morph`](#morph), [`jline`](#jline), [`main`](#main)
- **Constants:** [`PAGES`](#pages)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_scenarios_S09_frosty_bridge_component_py__main(["main"])
    n_scenarios_S09_frosty_bridge_component_py__jline(["jline"])
    n_scenarios_S09_frosty_bridge_component_py__morph(["morph"])
    n_scenarios_S09_frosty_bridge_component_py__main --> n_scenarios_S09_frosty_bridge_component_py__jline
    n_scenarios_S09_frosty_bridge_component_py__main --> n_scenarios_S09_frosty_bridge_component_py__morph
```

## Functions

<a id="morph"></a>

### `morph`

`function` | [scenarios/S09_frosty_bridge/component.py:25](../../scenarios/S09_frosty_bridge/component.py#L25)

```python
def morph(text: str, guid: str) -> str
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `text` | `str` |  |  |
| `guid` | `str` |  |  |

**Returns:** `str`

*Called by:* [`main`](#main)

---

<a id="jline"></a>

### `jline`

`function` | [scenarios/S09_frosty_bridge/component.py:30](../../scenarios/S09_frosty_bridge/component.py#L30)

```python
def jline(**kw) -> bytes
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `**kw` |  |  |  |

**Returns:** `bytes`

*Called by:* [`main`](#main)

---

<a id="main"></a>

### `main`

`function` | [scenarios/S09_frosty_bridge/component.py:41](../../scenarios/S09_frosty_bridge/component.py#L41)

```python
def main(role: str, name: str, guid: str) -> int
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `role` | `str` |  |  |
| `name` | `str` |  |  |
| `guid` | `str` |  |  |

**Returns:** `int`

*Calls:* [`jline`](#jline), [`morph`](#morph)

---

## Constants

<a id="pages"></a>

### `PAGES`

`constant` | [scenarios/S09_frosty_bridge/component.py:18](../../scenarios/S09_frosty_bridge/component.py#L18)

```python
PAGES = {'net': 'SMNetPage', 'bridge': 'StockMarketViewPage', 'system': 'SMEditorPage'}
```

---
