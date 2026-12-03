#!/usr/bin/env bash
# Repository checks. No dependencies beyond bash, node, and python3.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

fail=0
ok()   { printf '  ok   %s\n' "$1"; }
bad()  { printf '  FAIL %s\n' "$1"; fail=1; }

echo "Structure"
required=(
  "README.md"
  "LICENSE"
  "LICENSE-RESEARCH"
  "CONTRIBUTING.md"
  "CODE_OF_CONDUCT.md"
  "CITATION.cff"
  "install.sh"
  "ux-design/SKILL.md"
  "ux-design/references/00-framework.md"
  "ux-design/references/09-registry.md"
  "ux-design/evals/cases.md"
  "research/00-synthesis.md"
  "research/10-principle-registry.md"
)
for f in "${required[@]}"; do
  [[ -f "$f" ]] && ok "$f" || bad "missing $f"
done

echo
echo "SKILL.md"
lines=$(wc -l < ux-design/SKILL.md | tr -d ' ')
if [[ "$lines" -lt 500 ]]; then ok "$lines lines (< 500)"; else bad "$lines lines (>= 500)"; fi

python3 - <<'PY'
import re, sys
text = open('ux-design/SKILL.md').read()
m = re.match(r'^---\n(.*?)\n---\n', text, re.S)
if not m:
    print('  FAIL frontmatter missing'); sys.exit(1)
fm = m.group(1)
name = re.search(r'^name:\s*(.+)$', fm, re.M)
desc = re.search(r'^description:\s*(.+)$', fm, re.M)
if not name or name.group(1).strip() != 'ux-design':
    print('  FAIL name must be ux-design'); sys.exit(1)
if not desc:
    print('  FAIL description missing'); sys.exit(1)
print('  ok   frontmatter (name: ux-design)')
PY

echo
echo "Registry"
defs=$(grep -E '^\| `(PERC|GEST|COLOR|TYPE|SPACE|MOTION|COG|BTN|INP|SEL|NAV|FORM|TBL|SRCH|OVL|FBK|SCR|FLOW|A11Y|BEH|CRAFT)-[0-9]{2}`' \
  research/10-principle-registry.md | awk -F'|' 'NF >= 6 {print $2}' | tr -d ' `' | sort)
count=$(printf '%s\n' "$defs" | sed '/^$/d' | wc -l | tr -d ' ')
dupes=$(printf '%s\n' "$defs" | uniq -d)
if [[ "$count" -ge 200 ]]; then ok "$count rule definitions"; else bad "$count rule definitions (< 200)"; fi
if [[ -z "$dupes" ]]; then ok "no duplicate rule IDs"; else bad "duplicate IDs: $dupes"; fi

echo
echo "Contrast helper"
out=$(node ux-design/scripts/contrast.mjs "#000000" "#ffffff" 2>&1)
if echo "$out" | grep -q "21.00:1"; then ok "black/white = 21:1"; else bad "unexpected contrast output"; echo "$out"; fi
out=$(node ux-design/scripts/contrast.mjs "#999999" "#ffffff" 2>&1)
if echo "$out" | grep -q "2.85:1"; then ok "#999 on white = 2.85:1"; else bad "unexpected contrast output"; echo "$out"; fi

echo
echo "Validation (presence)"
for d in validation/iteration-1 validation/iteration-2 validation/iteration-3 validation/iteration-4; do
  [[ -d "$d" ]] && ok "$d" || bad "missing $d"
done

echo
if [[ "$fail" -eq 0 ]]; then
  echo "All checks passed."
else
  echo "Some checks failed." >&2
  exit 1
fi
