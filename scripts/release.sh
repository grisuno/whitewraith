#!/bin/sh
set -eu
cd "$(dirname "$0")/.."

VERSION=$(python3 -c "import json;print(json.load(open('VERSION.json'))['version'])")
SCHEMA=$(python3 -c "import json;print(json.load(open('VERSION.json'))['oracle_schema'])")
echo "WhiteWraith $VERSION (schema $SCHEMA)"

python3 -c "
import json,sys
v=json.load(open('VERSION.json'))
sys.path.insert(0,'.')
from ww.manifest import SCHEMA_ID
assert v['oracle_schema']==SCHEMA_ID, (v['oracle_schema'], SCHEMA_ID)
print('schema id consistent')
"

tests/run_all.sh
bin/ww run --scenario scenarios/S01_compile_on_victim --sign >/dev/null
bin/ww validate --scenario S01 >/dev/null
bin/ww report --scenario S01

cat <<EOF
Release checklist for $VERSION:
  [x] unit tests
  [x] S01 in all profiles
  [x] rule pack validated
  [ ] update VERSION.json + CHANGELOG
  [ ] advisory for every changed rule verdict
  [ ] tag v$VERSION after reviewing docs/differential-matrix.md
EOF
