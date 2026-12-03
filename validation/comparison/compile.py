#!/usr/bin/env python3
"""Compile blind grades into a comparison table.

Reads `_grading/key.json` and `grading/grader-*.json`, maps A/B to conditions,
and writes `results.json` plus a markdown summary to stdout.

Usage: python3 compile.py
"""

import glob
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
KEY_PATH = os.path.join(BASE, "_grading", "key.json")
if not os.path.exists(KEY_PATH):
    KEY_PATH = os.path.join(BASE, "grading", "key.json")
GRADES = glob.glob(os.path.join(BASE, "grading", "grader-*.json"))
CRITERIA = ["recall", "precision", "mechanism", "fix", "judgment"]

if not os.path.exists(KEY_PATH):
    raise SystemExit("Missing _grading/key.json — run anonymize.py first.")
if not GRADES:
    raise SystemExit("No grader-*.json files found.")

key = json.load(open(KEY_PATH))
key_by_prefix = {case.split("-")[0]: case for case in key}
by_case = {}
for path in GRADES:
    data = json.load(open(path))
    for row in data.get("cases", []):
        full = key_by_prefix.get(str(row["case"]).split("-")[0])
        if full:
            by_case[full] = row

rows = []
for case in sorted(key):
    if case not in by_case:
        print(f"// missing grade for {case}")
        continue

    grade = by_case[case]
    mapped = {}
    for letter in ("A", "B"):
        condition = key[case][letter]
        scores = grade[letter]
        total = sum(int(scores[c]) for c in CRITERIA)
        mapped[condition] = {"scores": scores, "total": total}

    skill = mapped.get("with_skill", {"total": 0, "scores": {}})
    base = mapped.get("without_skill", {"total": 0, "scores": {}})
    rows.append({
        "case": case,
        "skill": skill["total"],
        "baseline": base["total"],
        "delta": skill["total"] - base["total"],
        "better": grade.get("better", ""),
        "notes": grade.get("notes", ""),
        "skill_scores": skill["scores"],
        "baseline_scores": base["scores"],
    })

n = len(rows)
if n == 0:
    raise SystemExit("No graded cases matched the key.")
skill_mean = sum(r["skill"] for r in rows) / n if n else 0
base_mean = sum(r["baseline"] for r in rows) / n if n else 0

wins = sum(1 for r in rows if r["delta"] > 0)
ties = sum(1 for r in rows if r["delta"] == 0)
losses = sum(1 for r in rows if r["delta"] < 0)

print(f"# n={n}  skill_mean={skill_mean:.2f}  baseline_mean={base_mean:.2f}  delta={skill_mean-base_mean:+.2f}")
print()
print("| Case | Skill | Baseline | Δ | Better |")
print("|---|---|---|---|---|")
for r in rows:
    print(f"| {r['case']} | {r['skill']} | {r['baseline']} | {r['delta']:+d} | {r['better']} |")

print()
print("| Criterion | Skill mean | Baseline mean | Δ |")
print("|---|---|---|---|")
for c in CRITERIA:
    s = sum(int(r["skill_scores"].get(c, 0)) for r in rows) / n
    b = sum(int(r["baseline_scores"].get(c, 0)) for r in rows) / n
    print(f"| {c} | {s:.2f} | {b:.2f} | {s-b:+.2f} |")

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
with open(os.path.join(BASE, "results.json"), "w") as f:
    json.dump(out, f, indent=2)
print("\nWrote results.json")
