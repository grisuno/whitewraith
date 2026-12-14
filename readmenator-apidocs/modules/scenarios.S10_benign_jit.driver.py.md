# `scenarios.S10_benign_jit.driver`

> Source: [scenarios/S10_benign_jit/driver.py:1](../../scenarios/S10_benign_jit/driver.py#L1) | language `py` | coverage 100.0% | [API index](../index.md)

Benign JIT-like workload for the negative corpus (profile N).

A real JIT runtime (browser, JVM, .NET) creates writable-executable code pages
and churns its heap. This driver does the same with no malicious intent, so
rules that fire on it are measuring false positives, not detection.

## Contents

- **Constants:** [`PAGE`](#page)

## Constants

<a id="page"></a>

### `PAGE`

`constant` | [scenarios/S10_benign_jit/driver.py:14](../../scenarios/S10_benign_jit/driver.py#L14)

```python
PAGE = mmap.PAGESIZE
```

---
