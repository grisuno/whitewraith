# `oracle.canary`

> Source: [oracle/canary.py:1](../../oracle/canary.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Canary contract helpers.

Frozen in P0: see CONTRACT.md.

## Contents

- **Functions:** [`new_canary`](#new_canary), [`extract`](#extract), [`validate`](#validate)
- **Constants:** [`PREFIX`](#prefix), [`TOKEN_RE`](#token_re), [`CONTRACT_RE`](#contract_re)

## Functions

<a id="new_canary"></a>

### `new_canary`

`function` | [oracle/canary.py:13](../../oracle/canary.py#L13)

```python
def new_canary(scenario: str, profile: str, nonce: str | None = None) -> str
```

Build one canary token: WW-CANARY-<scenario>-<profile>-<nonce8>.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `scenario` | `str` |  |  |
| `profile` | `str` |  |  |
| `nonce` | `str \| None` | `None` |  |

**Returns:** `str`

---

<a id="extract"></a>

### `extract`

`function` | [oracle/canary.py:19](../../oracle/canary.py#L19)

```python
def extract(text: str) -> list[str]
```

Return every canary-looking token in text, deduplicated, in order.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `text` | `str` |  |  |

**Returns:** `list[str]`

---

<a id="validate"></a>

### `validate`

`function` | [oracle/canary.py:29](../../oracle/canary.py#L29)

```python
def validate(token: str) -> bool
```

Check the frozen contract shape (uppercase scenario/profile, hex nonce).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `token` | `str` |  |  |

**Returns:** `bool`

---

## Constants

<a id="prefix"></a>

### `PREFIX`

`constant` | [oracle/canary.py:8](../../oracle/canary.py#L8)

```python
PREFIX = 'WW-CANARY-'
```

---

<a id="token_re"></a>

### `TOKEN_RE`

`constant` | [oracle/canary.py:9](../../oracle/canary.py#L9)

```python
TOKEN_RE = re.compile('WW-CANARY-[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*')
```

---

<a id="contract_re"></a>

### `CONTRACT_RE`

`constant` | [oracle/canary.py:10](../../oracle/canary.py#L10)

```python
CONTRACT_RE = re.compile('^WW-CANARY-[A-Z0-9]+-[A-Z0-9]+-[0-9a-f]{8}$')
```

---
