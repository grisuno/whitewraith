# ww: __init__

ww: __init__ groups 9 files (py) around step, deco, find_step, _payload, _pack. Minimal stdlib BDD runner: Gherkin features + regex step registry.

```mermaid
graph LR
    tests["tests"]
    ww["ww"]
    tests -- "depends on" --> ww
```

## tests (2.1)

tests groups 8 files (py) around step, deco, find_step, _payload, _pack. Minimal stdlib BDD runner: Gherkin features + regex step registry.

## ww (2.2)

ww groups 1 files (py). WhiteWraith: differential-detection research harness.

**Files**:

- tests/bdd.py
- tests/test_collector.py
- tests/test_lazyc2_link.py
- tests/test_manifest.py
- tests/test_report.py
- tests/test_runner.py
- tests/test_tasking.py
- tests/test_validate.py
- ww/__init__.py
