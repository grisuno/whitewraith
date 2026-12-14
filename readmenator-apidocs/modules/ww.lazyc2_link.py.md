# `ww.lazyc2_link`

> Source: [ww/lazyc2_link.py:1](../../ww/lazyc2_link.py#L1) | language `py` | coverage 40.0% | [API index](../index.md)

lazyc2 protocol client: AES-256-CFB envelope, /command/{id} GET poll and POST report.

Wire format matches LazyOwn's lazyc2.py:
  body = base64( IV(16) || AES-256-CFB(key, IV, plaintext) )
  optional header X-Signature = HMAC-SHA256(rat_key, raw_body).hexdigest()
  (GET polls sign the empty body, so that signature is static per rat key)

## Contents

- **Classes:** [`LazyC2Link`](#lazyc2link)
- **Functions:** [`encrypt`](#encrypt), [`decrypt`](#decrypt), [`load_key`](#load_key), [`load_rat_key`](#load_rat_key)
- **Constants:** [`DEFAULT_KEY`](#default_key), [`VAULT_MARKER`](#vault_marker)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_ww_lazyc2_link_py__LazyC2Link___init__(["LazyC2Link.__init__"])
    n_ww_lazyc2_link_py__load_key(["load_key"])
    n_ww_lazyc2_link_py__load_rat_key(["load_rat_key"])
    n_ww_lazyc2_link_py__LazyC2Link_poll(["LazyC2Link.poll"])
    n_ww_lazyc2_link_py__decrypt(["decrypt"])
    n_ww_lazyc2_link_py__LazyC2Link_report(["LazyC2Link.report"])
    n_ww_lazyc2_link_py__encrypt(["encrypt"])
    n_ww_lazyc2_link_py__LazyC2Link_report_manifest(["LazyC2Link.report_manifest"])
    n_ww_lazyc2_link_py__LazyC2Link___init__ --> n_ww_lazyc2_link_py__load_key
    n_ww_lazyc2_link_py__LazyC2Link___init__ --> n_ww_lazyc2_link_py__load_rat_key
    n_ww_lazyc2_link_py__LazyC2Link_poll --> n_ww_lazyc2_link_py__decrypt
    n_ww_lazyc2_link_py__LazyC2Link_report --> n_ww_lazyc2_link_py__encrypt
    n_ww_lazyc2_link_py__LazyC2Link_report_manifest --> n_ww_lazyc2_link_py__LazyC2Link_report
```

## Classes

<a id="lazyc2link"></a>

### `LazyC2Link`

`class` | [ww/lazyc2_link.py:137](../../ww/lazyc2_link.py#L137)

```python
class LazyC2Link
```

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#lazyc2link-__init__) | constructor |  |
| [`poll`](#lazyc2link-poll) | method | Fetch and decrypt the next queued command, if any. |
| [`report`](#lazyc2link-report) | method | Send one report through the classic beacon channel. |
| [`report_manifest`](#lazyc2link-report_manifest) | method |  |

<a id="lazyc2link-__init__"></a>

#### `LazyC2Link.__init__`

`constructor` | [ww/lazyc2_link.py:138](../../ww/lazyc2_link.py#L138)

```python
def __init__(self, url: str, client_id: str, key: bytes | None = None, key_path: Path | str | None = None, rat_key: str | None = None, verify_tls: bool = False, timeout: float = 10.0) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `url` | `str` |  |  |
| `client_id` | `str` |  |  |
| `key` | `bytes \| None` | `None` |  |
| `key_path` | `Path \| str \| None` | `None` |  |
| `rat_key` | `str \| None` | `None` |  |
| `verify_tls` | `bool` | `False` |  |
| `timeout` | `float` | `10.0` |  |

*Calls:* [`load_key`](#load_key), [`load_rat_key`](#load_rat_key)

*Called by:* [`cmd_lazyc2`](ww.cli.py.md#cmd_lazyc2), [`run_benign_scenario`](ww.runner.py.md#run_benign_scenario), [`run_host_scenario`](ww.runner.py.md#run_host_scenario), [`run_profile`](ww.runner.py.md#run_profile)

<a id="lazyc2link-poll"></a>

#### `LazyC2Link.poll`

`method` | [ww/lazyc2_link.py:170](../../ww/lazyc2_link.py#L170)

```python
def poll(self) -> bytes | None
```

Fetch and decrypt the next queued command, if any.

**Returns:** `bytes | None`

*Calls:* [`decrypt`](#decrypt)

*Called by:* [`cmd_lazyc2`](ww.cli.py.md#cmd_lazyc2)

<a id="lazyc2link-report"></a>

#### `LazyC2Link.report`

`method` | [ww/lazyc2_link.py:180](../../ww/lazyc2_link.py#L180)

```python
def report(self, command: str, output: str, extra: dict[str, Any] | None = None) -> bytes
```

Send one report through the classic beacon channel.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `command` | `str` |  |  |
| `output` | `str` |  |  |
| `extra` | `dict[str, Any] \| None` | `None` |  |

**Returns:** `bytes`

*Calls:* [`encrypt`](#encrypt)

*Called by:* [`LazyC2Link.report_manifest`](#lazyc2link-report_manifest)

<a id="lazyc2link-report_manifest"></a>

#### `LazyC2Link.report_manifest`

`method` | [ww/lazyc2_link.py:199](../../ww/lazyc2_link.py#L199)

```python
def report_manifest(self, manifest_path: Path, command: str = 'whitewraith:oracle') -> bytes
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `manifest_path` | `Path` |  |  |
| `command` | `str` | `'whitewraith:oracle'` |  |

**Returns:** `bytes`

*Calls:* [`LazyC2Link.report`](#lazyc2link-report)

*Called by:* [`cmd_lazyc2`](ww.cli.py.md#cmd_lazyc2), [`run_benign_scenario`](ww.runner.py.md#run_benign_scenario), [`run_host_scenario`](ww.runner.py.md#run_host_scenario), [`run_profile`](ww.runner.py.md#run_profile)

---

## Functions

<a id="encrypt"></a>

### `encrypt`

`function` | [ww/lazyc2_link.py:34](../../ww/lazyc2_link.py#L34)

```python
def encrypt(data: bytes, key: bytes) -> bytes
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `data` | `bytes` |  |  |
| `key` | `bytes` |  |  |

**Returns:** `bytes`

*Called by:* [`LazyC2Link.report`](#lazyc2link-report)

---

<a id="decrypt"></a>

### `decrypt`

`function` | [ww/lazyc2_link.py:42](../../ww/lazyc2_link.py#L42)

```python
def decrypt(body: bytes, key: bytes) -> bytes
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `body` | `bytes` |  |  |
| `key` | `bytes` |  |  |

**Returns:** `bytes`

*Called by:* [`LazyC2Link.poll`](#lazyc2link-poll)

---

<a id="load_key"></a>

### `load_key`

`function` | [ww/lazyc2_link.py:51](../../ww/lazyc2_link.py#L51)

```python
def load_key(path: Path | str | None = None) -> bytes
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `path` | `Path \| str \| None` | `None` |  |

**Returns:** `bytes`

**Raises**

- `ValueError`: (raised in the body, not documented)

*Called by:* [`LazyC2Link.__init__`](#lazyc2link-__init__)

---

<a id="load_rat_key"></a>

### `load_rat_key`

`function` | [ww/lazyc2_link.py:100](../../ww/lazyc2_link.py#L100)

```python
def load_rat_key(spec: str | None) -> str | None
```

Resolve a rat key: literal, @payload.json, or WW_LAZYC2_RAT_KEY.

@payload.json goes through LazyOwn's own ``core.config.load_payload`` when
the checkout is importable, so vault-sealed values and environment
overrides resolve exactly as the C2 server sees them.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `spec` | `str \| None` |  |  |

**Returns:** `str | None`

**Raises**

- `ValueError`: (raised in the body, not documented)

*Called by:* [`cmd_cbeacon`](ww.cli.py.md#cmd_cbeacon), [`cmd_ratkey`](ww.cli.py.md#cmd_ratkey), [`LazyC2Link.__init__`](#lazyc2link-__init__)

---

## Constants

<a id="default_key"></a>

### `DEFAULT_KEY`

`constant` | [ww/lazyc2_link.py:23](../../ww/lazyc2_link.py#L23)

```python
DEFAULT_KEY = Path.home() / 'LazyOwn' / 'sessions' / 'key.aes'
```

---

<a id="vault_marker"></a>

### `VAULT_MARKER`

`constant` | [ww/lazyc2_link.py:62](../../ww/lazyc2_link.py#L62)

```python
VAULT_MARKER = 'TEFaWU9XTl9WQVVMVF9WMTo='
```

---
