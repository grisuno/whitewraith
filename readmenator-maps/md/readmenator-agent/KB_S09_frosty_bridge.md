# Subsystem: S09_frosty_bridge

## scenarios/S09_frosty_bridge/component.py
- Doc: One FrostyStash-style component: net, bridge or system.
- Layer: presentation
- Language: py
- Symbols:
  - `morph` (function, line 25) `def morph(text, guid)`
  - `jline` (function, line 30) `def jline()`
  - `_recv` (function, line 34) `def _recv(conn)`
  - `main` (function, line 46) `def main(role, name, guid)`
  - `note` (function, line 53) `def note(kind, payload)`

## scenarios/S09_frosty_bridge/driver.py
- Doc: FrostyStash-style decomposition driver: net + bridge + system over SQLite.
- Layer: infrastructure
- Language: py
