#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
log=$(mktemp)
trap 'rm -f "$log"' EXIT
lake build ABCSquares Bridge
lake env lean -DwarningAsError=true ABCSquares.lean | tee "$log"
lake env lean -DwarningAsError=true Bridge.lean | tee -a "$log"
diff -u axioms.txt "$log"
python3 - "$log" <<'PY'
import re, sys, pathlib
public=set(re.findall(r'^theorem (\w+)',pathlib.Path('ABCSquares.lean').read_text()+pathlib.Path('Bridge.lean').read_text(),re.M))
checked=set()
for row in pathlib.Path(sys.argv[1]).read_text().splitlines():
    m=re.fullmatch(r"'ABCSquares\.(\w+)' depends on axioms: \[([^\]]*)\]",row)
    if not m or set(m[2].split(', '))-{'propext','Classical.choice','Quot.sound'}:raise ValueError(row)
    checked.add(m[1])
if checked!=public or len(checked)!=19:raise RuntimeError((public,checked))
print('All 19 theorem audits passed.')
PY
node test.cjs
