#!/usr/bin/env bash
# Repository checks. Needs only bash, node, and python3.
# Every check runs; the script exits non-zero if any of them failed.
set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

fail=0
ok()  { printf '  ok   %s\n' "$1"; }
bad() { printf '  FAIL %s\n' "$1"; fail=1; }

echo "Structure"
required=(
  README.md LICENSE LICENSE-RESEARCH CITATION.cff install.sh
  ux-design/SKILL.md ux-design/references/00-framework.md ux-design/references/09-registry.md
  emil-design-eng/SKILL.md emil-design-eng/LICENSE
  research/00-synthesis.md research/10-principle-registry.md validation/cases.md
)
for f in "${required[@]}"; do
  if [[ -f "$f" ]]; then ok "$f"; else bad "missing $f"; fi
done
if [[ -e ux-design/evals ]]; then
  bad "ux-design/evals exists: keep answer keys out of the installable skill"
else
  ok "no answer keys inside the skill"
fi

echo
echo "SKILL.md"
lines=$(wc -l < ux-design/SKILL.md | tr -d ' ')
if [[ "$lines" -lt 500 ]]; then ok "$lines lines (< 500)"; else bad "$lines lines (>= 500)"; fi
python3 - <<'PY' || fail=1
import os, re, sys
text = open('ux-design/SKILL.md', encoding='utf-8').read()
m = re.match(r'^---\n(.*?)\n---\n', text, re.S)
problems = []
if not m:
    problems.append('frontmatter missing')
else:
    fm = m.group(1)
    name = re.search(r'^name:\s*(.+)$', fm, re.M)
    if not name or name.group(1).strip() != 'ux-design':
        problems.append('frontmatter name must be ux-design')
    if not re.search(r'^description:', fm, re.M):
        problems.append('frontmatter description missing')
for rel in sorted(set(re.findall(r'`((?:scripts|assets|references)/[\w.-]+)`', text))):
    if not os.path.exists(os.path.join('ux-design', rel)):
        problems.append(f'points to missing {rel}')
for p in problems:
    print(f'  FAIL {p}')
if not problems:
    print('  ok   frontmatter (name: ux-design)')
    print('  ok   every file SKILL.md points to exists')
sys.exit(1 if problems else 0)
PY

echo
echo "Companion skill"
python3 - <<'PY' || fail=1
import os, re, sys
text = open('emil-design-eng/SKILL.md', encoding='utf-8').read()
problems = []
m = re.match(r'^---\n(.*?)\n---\n', text, re.S)
if not m:
    problems.append('frontmatter missing')
else:
    name = re.search(r'^name:\s*(.+)$', m.group(1), re.M)
    if not name or name.group(1).strip() != 'emil-design-eng':
        problems.append('frontmatter name must be emil-design-eng')
# The companion is vendored standalone; it must not point at unshipped siblings.
if '../' in text:
    problems.append('points outside its folder (vendored skills must be self-contained)')
license_text = open('emil-design-eng/LICENSE', encoding='utf-8').read()
if 'Emil Kowalski' not in license_text or 'MIT License' not in license_text:
    problems.append('LICENSE must be the upstream MIT notice (Emil Kowalski)')
if not os.path.exists('emil-design-eng/README.md'):
    problems.append('provenance README.md missing')
for p in problems:
    print(f'  FAIL {p}')
if not problems:
    print('  ok   frontmatter (name: emil-design-eng)')
    print('  ok   self-contained (no ../ references)')
    print('  ok   upstream MIT notice and provenance README present')
sys.exit(1 if problems else 0)
PY

echo
echo "Registry"
python3 - <<'PY' || fail=1
import glob, re, sys
fam = r'(PERC|GEST|COLOR|TYPE|SPACE|MOTION|COG|BTN|INP|SEL|NAV|FORM|TBL|SRCH|OVL|FBK|SCR|FLOW|A11Y|BEH|CRAFT)'
row = re.compile(r'^\| `' + fam + r'-(\d{2})` \|')
defs, top, dupes = {}, [], []
for line in open('research/10-principle-registry.md', encoding='utf-8'):
    if not row.match(line):
        continue
    cols = [c.strip() for c in line.strip().strip('|').split('|')]
    rid = cols[0].strip('`')
    if len(cols) >= 5:
        if rid in defs:
            dupes.append(rid)
        defs[rid] = cols[1]
    else:
        top.append((rid, cols[1]))
problems = []
if dupes:
    problems.append('duplicate rule IDs: ' + ', '.join(dupes))
if len(defs) < 200:
    problems.append(f'only {len(defs)} rule definitions')
for rid, text in top:
    if rid not in defs:
        problems.append(f'top-25 cites undefined {rid}')
    elif text != defs[rid]:
        problems.append(f'top-25 row {rid} does not match its definition')
undefined = set()
for path in glob.glob('**/*.md', recursive=True):
    if re.match(r'validation/(iteration-\d+|comparison|rerun/outputs)/', path):
        continue  # past outputs are kept verbatim
    for m in re.finditer(r'\b' + fam + r'-(\d{2})\b', open(path, encoding='utf-8').read()):
        rid = f'{m.group(1)}-{m.group(2)}'
        if rid not in defs:
            undefined.add(f'{rid} in {path}')
if undefined:
    problems.append('cited but undefined: ' + ', '.join(sorted(undefined)[:10]))
for p in problems:
    print(f'  FAIL {p}')
if not problems:
    families = len({k.split('-')[0] for k in defs})
    print(f'  ok   {len(defs)} rules in {families} families, no duplicate IDs')
    print(f'  ok   top-25 rows match their definitions ({len(top)} rows)')
    print('  ok   every cited rule ID is defined')
sys.exit(1 if problems else 0)
PY

echo
echo "Skill references match research/"
for f in 00-framework 02-atomic-components 03-composite-patterns 04-screens-and-flows \
         05-behavioral-principles 06-accessibility-adaptive-platform \
         07-critique-and-verification 08-reference-teardowns; do
  if cmp -s "research/$f.md" "ux-design/references/$f.md"; then
    ok "$f.md"
  else
    bad "$f.md differs between research/ and ux-design/references/"
  fi
done
if cmp -s research/10-principle-registry.md ux-design/references/09-registry.md; then
  ok "registry (09-registry.md)"
else
  bad "registry copies differ"
fi
if sed 's/10-principle-registry\.md/09-registry.md/g' research/01-perception-and-cognition.md \
    | cmp -s - ux-design/references/01-perception-and-cognition.md; then
  ok "01-perception-and-cognition.md (registry file name rewritten)"
else
  bad "01-perception-and-cognition.md differs beyond the registry file name"
fi

echo
echo "Contrast helper"
expect() {
  local out
  out=$(node ux-design/scripts/contrast.mjs "$1" "$2" 2>&1)
  if grep -q "$3" <<<"$out"; then ok "$1 on $2 = $3"; else bad "$1 on $2: expected $3"; printf '%s\n' "$out"; fi
}
expect "#000000" "#ffffff" "21.00:1"
expect "#999999" "#ffffff" "2.85:1"
expect "#ffffff14" "#0f1011" "1.21:1"
if node ux-design/scripts/contrast.mjs "zz" "#ffffff" >/dev/null 2>&1; then bad "invalid color accepted"; else ok "invalid color rejected"; fi
if node ux-design/scripts/contrast.mjs "#000" "#ffffff80" >/dev/null 2>&1; then bad "translucent background accepted"; else ok "translucent background rejected"; fi
pairs=$(mktemp)
printf '#000 #fff\n// comment\n# comment\n#999999 #ffffff\n' > "$pairs"
reported=$(node ux-design/scripts/contrast.mjs --batch "$pairs" 2>&1 | grep -c ' on #')
rm -f "$pairs"
if [[ "$reported" -eq 2 ]]; then ok "batch mode reads color lines and skips comments"; else bad "batch mode reported $reported pairs (expected 2)"; fi

echo
echo "Markdown links"
python3 - <<'PY' || fail=1
import glob, os, re, sys
broken = []
files = [p for p in glob.glob('**/*.md', recursive=True) if not p.startswith('validation/rerun/outputs/')]
for path in files:
    for link in re.findall(r'\]\(([^)\s]+)\)', open(path, encoding='utf-8').read()):
        if link.startswith(('http://', 'https://', 'mailto:', '#')):
            continue
        target = link.split('#')[0]
        if target and not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(path), target))):
            broken.append(f'{path} -> {link}')
for b in broken:
    print(f'  FAIL broken link {b}')
if not broken:
    print(f'  ok   relative links resolve ({len(files)} files)')
sys.exit(1 if broken else 0)
PY

echo
echo "Validation"
for d in validation/iteration-1 validation/iteration-2 validation/iteration-3 validation/iteration-4 validation/comparison validation/comparison-v2 validation/rerun; do
  if [[ -d "$d" ]]; then ok "$d"; else bad "missing $d"; fi
done

echo
if [[ "$fail" -eq 0 ]]; then
  echo "All checks passed."
else
  echo "Some checks failed." >&2
  exit 1
fi
