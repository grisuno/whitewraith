# `ww.manifest`

> Source: [ww/manifest.py:1](../../ww/manifest.py#L1) | language `py` | coverage 61.5% | [API index](../index.md)

Oracle manifest: build, validate, sign and verify with ssh-keygen (ed25519).

## Contents

- **Functions:** [`load_schema`](#load_schema), [`validate`](#validate), [`write`](#write), [`keygen`](#keygen), [`sign`](#sign), [`verify`](#verify), [`sha256_file`](#sha256_file), [`merkle_root`](#merkle_root), [`pack_files`](#pack_files), [`pack_binding`](#pack_binding), [`verify_pack`](#verify_pack), [`have_ssh_keygen`](#have_ssh_keygen)
- **Constants:** [`SCHEMA_ID`](#schema_id), [`SCHEMA_PATH`](#schema_path), [`SIGN_NAMESPACE`](#sign_namespace), [`DEFAULT_IDENTITY`](#default_identity), [`PACK_EXCLUDE`](#pack_exclude)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_ww_manifest_py__validate(["validate"])
    n_ww_manifest_py__load_schema(["load_schema"])
    n_ww_manifest_py__write(["write"])
    n_ww_manifest_py__pack_files(["pack_files"])
    n_ww_manifest_py__sha256_file(["sha256_file"])
    n_ww_manifest_py__pack_binding(["pack_binding"])
    n_ww_manifest_py__merkle_root(["merkle_root"])
    n_ww_manifest_py__verify_pack(["verify_pack"])
    n_ww_manifest_py__validate --> n_ww_manifest_py__load_schema
    n_ww_manifest_py__write --> n_ww_manifest_py__validate
    n_ww_manifest_py__pack_files --> n_ww_manifest_py__sha256_file
    n_ww_manifest_py__pack_binding --> n_ww_manifest_py__merkle_root
    n_ww_manifest_py__pack_binding --> n_ww_manifest_py__pack_files
    n_ww_manifest_py__verify_pack --> n_ww_manifest_py__merkle_root
    n_ww_manifest_py__verify_pack --> n_ww_manifest_py__pack_files
```

## Functions

<a id="load_schema"></a>

### `load_schema`

`function` | [ww/manifest.py:17](../../ww/manifest.py#L17)

```python
def load_schema() -> dict[str, Any]
```

**Returns:** `dict[str, Any]`

*Called by:* [`validate`](#validate)

---

<a id="validate"></a>

### `validate`

`function` | [ww/manifest.py:21](../../ww/manifest.py#L21)

```python
def validate(manifest: dict[str, Any]) -> list[str]
```

Return a list of schema errors (empty when valid).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `manifest` | `dict[str, Any]` |  |  |

**Returns:** `list[str]`

*Calls:* [`load_schema`](#load_schema)

*Called by:* [`write`](#write)

---

<a id="write"></a>

### `write`

`function` | [ww/manifest.py:31](../../ww/manifest.py#L31)

```python
def write(manifest: dict[str, Any], path: Path) -> Path
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `manifest` | `dict[str, Any]` |  |  |
| `path` | `Path` |  |  |

**Returns:** `Path`

**Raises**

- `ValueError`: (raised in the body, not documented)

*Calls:* [`validate`](#validate)

*Called by:* [`ww_write_all`](core.ww_io.c.md#ww_write_all)

---

<a id="keygen"></a>

### `keygen`

`function` | [ww/manifest.py:40](../../ww/manifest.py#L40)

```python
def keygen(key_path: Path) -> dict[str, str]
```

Create an ed25519 signing key plus an allowed_signers file (idempotent).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `key_path` | `Path` |  |  |

**Returns:** `dict[str, str]`

---

<a id="sign"></a>

### `sign`

`function` | [ww/manifest.py:60](../../ww/manifest.py#L60)

```python
def sign(path: Path, key_path: Path, namespace: str = SIGN_NAMESPACE) -> Path
```

Detach-sign a manifest: produces <path>.sig next to it.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `path` | `Path` |  |  |
| `key_path` | `Path` |  |  |
| `namespace` | `str` | `SIGN_NAMESPACE` |  |

**Returns:** `Path`

---

<a id="verify"></a>

### `verify`

`function` | [ww/manifest.py:77](../../ww/manifest.py#L77)

```python
def verify(path: Path, allowed_signers: Path, identity: str = DEFAULT_IDENTITY, namespace: str = SIGN_NAMESPACE) -> bool
```

Verify a detached signature against an allowed_signers file.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `path` | `Path` |  |  |
| `allowed_signers` | `Path` |  |  |
| `identity` | `str` | `DEFAULT_IDENTITY` |  |
| `namespace` | `str` | `SIGN_NAMESPACE` |  |

**Returns:** `bool`

---

<a id="sha256_file"></a>

### `sha256_file`

`function` | [ww/manifest.py:101](../../ww/manifest.py#L101)

```python
def sha256_file(path: Path) -> str
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `path` | `Path` |  |  |

**Returns:** `str`

*Called by:* [`pack_files`](#pack_files)

---

<a id="merkle_root"></a>

### `merkle_root`

`function` | [ww/manifest.py:114](../../ww/manifest.py#L114)

```python
def merkle_root(leaves: list[str]) -> str
```

sha256 binary Merkle root over sorted hex leaf digests.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `leaves` | `list[str]` |  |  |

**Returns:** `str`

*Called by:* [`pack_binding`](#pack_binding), [`verify_pack`](#verify_pack)

---

<a id="pack_files"></a>

### `pack_files`

`function` | [ww/manifest.py:128](../../ww/manifest.py#L128)

```python
def pack_files(run_dir: Path) -> dict[str, str]
```

Hash every raw evidence file in a run directory (manifest/signature excluded).

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `run_dir` | `Path` |  |  |

**Returns:** `dict[str, str]`

*Calls:* [`sha256_file`](#sha256_file)

*Called by:* [`pack_binding`](#pack_binding), [`verify_pack`](#verify_pack)

---

<a id="pack_binding"></a>

### `pack_binding`

`function` | [ww/manifest.py:142](../../ww/manifest.py#L142)

```python
def pack_binding(run_dir: Path) -> dict[str, Any]
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `run_dir` | `Path` |  |  |

**Returns:** `dict[str, Any]`

*Calls:* [`merkle_root`](#merkle_root), [`pack_files`](#pack_files)

---

<a id="verify_pack"></a>

### `verify_pack`

`function` | [ww/manifest.py:147](../../ww/manifest.py#L147)

```python
def verify_pack(manifest: dict[str, Any], run_dir: Path) -> list[str]
```

Return pack-binding errors: missing, modified or unbound evidence files.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `manifest` | `dict[str, Any]` |  |  |
| `run_dir` | `Path` |  |  |

**Returns:** `list[str]`

*Calls:* [`merkle_root`](#merkle_root), [`pack_files`](#pack_files)

---

<a id="have_ssh_keygen"></a>

### `have_ssh_keygen`

`function` | [ww/manifest.py:162](../../ww/manifest.py#L162)

```python
def have_ssh_keygen() -> bool
```

**Returns:** `bool`

---

## Constants

<a id="schema_id"></a>

### `SCHEMA_ID`

`constant` | [ww/manifest.py:11](../../ww/manifest.py#L11)

```python
SCHEMA_ID = 'whitewraith.oracle/v1'
```

---

<a id="schema_path"></a>

### `SCHEMA_PATH`

`constant` | [ww/manifest.py:12](../../ww/manifest.py#L12)

```python
SCHEMA_PATH = Path(__file__).resolve().parent.parent / 'oracle' / 'schema' / 'v1.json'
```

---

<a id="sign_namespace"></a>

### `SIGN_NAMESPACE`

`constant` | [ww/manifest.py:13](../../ww/manifest.py#L13)

```python
SIGN_NAMESPACE = 'whitewraith-manifest'
```

---

<a id="default_identity"></a>

### `DEFAULT_IDENTITY`

`constant` | [ww/manifest.py:14](../../ww/manifest.py#L14)

```python
DEFAULT_IDENTITY = 'ww@lab'
```

---

<a id="pack_exclude"></a>

### `PACK_EXCLUDE`

`constant` | [ww/manifest.py:111](../../ww/manifest.py#L111)

```python
PACK_EXCLUDE = {'manifest.json', 'manifest.json.sig'}
```

---
