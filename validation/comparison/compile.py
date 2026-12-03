#!/usr/bin/env python3
"""Compile blind grades into a comparison table.

Reads the A/B key (`_grading/key.json` while grading, `grading/key.json` once
committed) and `grading/grader-*.json`, maps A/B back to conditions, prints a
markdown summary, and writes `results.json`. `grading/regrades.json` is a
reliability sample and is deliberately not read.

Usage: python3 compile.py
"""

import glob
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
KEY_PATH = os.path.join(BASE, "_grading", "key.json")
if not os.path.exists(KEY_PATH):
    KEY_PATH = os.path.join(BASE, "grading", "key.json")
GRADES = sorted(glob.glob(os.path.join(BASE, "grading", "grader-*.json")))
CRITERIA = ["recall", "precision", "mechanism", "fix", "judgment"]

if not os.path.exists(KEY_PATH):
    raise SystemExit("Missing key.json — run anonymize.py first.")
if not GRADES:
    raise SystemExit("No grading/grader-*.json files found.")

with open(KEY_PATH) as fh:
    raw_key = json.load(fh)
key = raw_key.get("cases", raw_key)  # newer keys also record the shuffle seed
by_prefix = {case.split("-")[0]: case for case in key}

by_case = {}
for path in GRADES:
    with open(path) as fh:
        for row in json.load(fh).get("cases", []):
            case = by_prefix.get(str(row["case"]).split("-")[0])
            if case is None:
                continue
            if case in by_case:
                raise SystemExit(f"{case} is graded in more than one grader file")
            by_case[case] = row

rows = []
for case in sorted(key):
    if case not in by_case:
        print(f"// missing grade for {case}")
        continue
    grade = by_case[case]
    totals, scores = {}, {}
    for letter in ("A", "B"):
        condition = key[case][letter]
        scores[condition] = grade[letter]
        totals[condition] = sum(int(grade[letter][c]) for c in CRITERIA)
    preferred = grade.get("better", "")
    rows.append({
        "case": case,
        "skill": totals["with_skill"],
        "baseline": totals["without_skill"],
        "delta": totals["with_skill"] - totals["without_skill"],
        "better": key[case].get(preferred, preferred),
        "notes": grade.get("notes", ""),
        "skill_scores": scores["with_skill"],
        "baseline_scores": scores["without_skill"],
    })

n = len(rows)
if n == 0:
    raise SystemExit("No graded cases matched the key.")
skill_mean = sum(r["skill"] for r in rows) / n
base_mean = sum(r["baseline"] for r in rows) / n
wins = sum(r["delta"] > 0 for r in rows)
ties = sum(r["delta"] == 0 for r in rows)
losses = sum(r["delta"] < 0 for r in rows)

print(f"# n={n}  skill_mean={skill_mean:.2f}  baseline_mean={base_mean:.2f}  delta={skill_mean - base_mean:+.2f}")
print()
print("| Case | Skill | Baseline | Δ | Grader preferred |")
print("|---|---|---|---|---|")
for r in rows:
    print(f"| {r['case']} | {r['skill']} | {r['baseline']} | {r['delta']:+d} | {r['better'].replace('_', ' ')} |")
print()
print("| Criterion | Skill mean | Baseline mean | Δ |")
print("|---|---|---|---|")
for c in CRITERIA:
    s = sum(int(r["skill_scores"][c]) for r in rows) / n
    b = sum(int(r["baseline_scores"][c]) for r in rows) / n
    print(f"| {c} | {s:.2f} | {b:.2f} | {s - b:+.2f} |")
print()
print(f"Wins {wins} · Ties {ties} · Losses {losses}")

out = {
    "n": n,
    "skill_mean": round(skill_mean, 2),
    "baseline_mean": round(base_mean, 2),
    "delta": round(skill_mean - base_mean, 2),
    "wins": wins,
    "ties": ties,
    "losses": losses,
    "rows": rows,
}
with open(os.path.join(BASE, "results.json"), "w") as fh:
    json.dump(out, fh, indent=2)
print("\nWrote results.json")
