# `tools/ww_mock_c2.c`

> Source: [tools/ww_mock_c2.c:1](../../tools/ww_mock_c2.c#L1) | language `c` | coverage 0.0% | [API index](../index.md)

## Contents

- **Functions:** [`main`](#main)
- **Macros:** [`_GNU_SOURCE`](#_gnu_source), [`MAX_COMMANDS`](#max_commands)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_tools_ww_mock_c2_c__main(["main"])
    n_core_ww_crypto_h__ww_envelope_decrypt["ww_crypto.ww_envelope_decrypt"]
    n_core_ww_crypto_h__ww_envelope_encrypt["ww_crypto.ww_envelope_encrypt"]
    n_core_ww_crypto_h__ww_hmac_sha256_hex["ww_crypto.ww_hmac_sha256_hex"]
    n_tools_ww_mock_c2_c__main -.-> n_core_ww_crypto_h__ww_envelope_decrypt
    n_tools_ww_mock_c2_c__main -.-> n_core_ww_crypto_h__ww_envelope_encrypt
    n_tools_ww_mock_c2_c__main -.-> n_core_ww_crypto_h__ww_hmac_sha256_hex
```

## Functions

<a id="main"></a>

### `main`

`function` | [tools/ww_mock_c2.c:110](../../tools/ww_mock_c2.c#L110)

```c
int main(int argc, char **argv)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `argc` | `int` |  |  |
| `argv` | `char **` |  |  |

**Returns:** `int`

*Calls:* [`ww_envelope_decrypt`](core.ww_crypto.h.md#ww_envelope_decrypt), [`ww_envelope_encrypt`](core.ww_crypto.h.md#ww_envelope_encrypt), [`ww_hmac_sha256_hex`](core.ww_crypto.h.md#ww_hmac_sha256_hex)

---

## Macros

<a id="_gnu_source"></a>

### `_GNU_SOURCE`

`macro` | [tools/ww_mock_c2.c:2](../../tools/ww_mock_c2.c#L2)

```c
#define _GNU_SOURCE
```

---

<a id="max_commands"></a>

### `MAX_COMMANDS`

`macro` | [tools/ww_mock_c2.c:16](../../tools/ww_mock_c2.c#L16)

```c
#define MAX_COMMANDS
```

---
