#!/bin/sh
set -e
cd "$(dirname "$0")/.."
python3 -m unittest discover -s tests -p 'test_*.py' -v
if [ -x build/bin/ww_launch ]; then
    python3 tests/t_ww.py
fi
