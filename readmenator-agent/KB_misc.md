# Subsystem: misc

## oracle/canary.py
- Doc: Canary contract helpers.
- Layer: utility
- Language: py
- Symbols:
  - `new_canary` (function, line 13) `def new_canary(scenario, profile, nonce)`
  - `extract` (function, line 19) `def extract(text)`
  - `validate` (function, line 29) `def validate(token)`

## rules/volatility/ww_cvm_scan.py
- Doc: Volatility 3 plugin: scan process memory for CVM v2 modules (magic CVM\\x04).
- Layer: business_logic
- Language: py
- Symbols:
  - `WWCvmScan` (class, line 20) `class WWCvmScan(PluginInterface)`
  - `get_requirements` (method, line 27) `def get_requirements(cls)`
  - `_scan_process` (method, line 39) `def _scan_process(self, proc)`
  - `_generator` (method, line 54) `def _generator(self)`
  - `run` (method, line 66) `def run(self)`

## scenarios/S01_compile_on_victim/payload.c
- Layer: utility
- Language: c
- Symbols:
  - `main` (function, line 4) `int main(void)`

## scenarios/S02_encrypted_tasking/payload.c
- Layer: utility
- Language: c
- Symbols:
  - `main` (function, line 4) `int main(void)`

## scenarios/S10_benign_jit/driver.py
- Doc: Benign JIT-like workload for the negative corpus (profile N).
- Layer: infrastructure
- Language: py

## scenarios/_template/payload.c
- Layer: presentation
- Language: c
- Symbols:
  - `main` (function, line 4) `int main(void)`

## scripts/release.sh
- Layer: utility
- Language: sh
