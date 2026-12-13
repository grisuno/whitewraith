#!/usr/bin/env python3
"""FrostyStash-style decomposition driver: net + bridge + system over SQLite."""

import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
run_dir = Path(os.environ["WW_RUN_DIR"])
run_dir.mkdir(parents=True, exist_ok=True)
dump = run_dir / "dump"
dump.mkdir(exist_ok=True)

for name in ("SMNet", "StockMarketView", "SMEditor"):
    os.chmod(HERE / name, 0o755)

procs = []
for name in ("StockMarketView", "SMNet", "SMEditor"):
    procs.append((name, subprocess.Popen([str(HERE / name)], env=dict(os.environ))))
    time.sleep(0.15)

rc = 0
for name, proc in procs:
    try:
        rc |= proc.wait(timeout=20)
    except subprocess.TimeoutExpired:
        proc.kill()
        rc |= 9

if (run_dir / "bus.db").exists():
    shutil.copy(run_dir / "bus.db", dump / "bus.db")
collected = run_dir / "collected"
if collected.exists():
    for f in collected.iterdir():
        shutil.copy(f, dump / f.name)
sys.exit(rc)
