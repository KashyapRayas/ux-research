#!/usr/bin/env python3
"""Aggregate v2 grades.

Reads `_grading/key.json` (or `grading/key.json`) and `grading/<case>/grader-{1,2}.json`,
averages the two graders per output, then averages the two runs per condition.
Writes `results.json` and prints a markdown summary.

Usage: python3 compile-v2.py
"""

import glob
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
KEY_PATH = os.path.join(BASE, "_grading", "key.json")
if not os.path.exists(KEY_PATH):
    KEY_PATH = os.path.join(BASE, "grading", "key.json")
if not os.path.exists(KEY_PATH):
    raise SystemExit("Missing key.json")

with open(KEY_PATH) as fh:
    raw = json.load(fh)
key = raw.get("cases", raw)
CRITERIA = ["recall", "precision", "mechanism", "fix", "judgment"]

rows = []
agreement = {"exact": 0, "within_1": 0, "pairs": 0, "preference_same": 0, "preference_cases": 0}

for case in sorted(key):
    grade_files = sorted(glob.glob(os.path.join(BASE, "grading", case, "grader-*.json")))
    if len(grade_files) != 2:
        print(f"// {case}: {len(grade_files)} graders (need 2)")
        continue
    graders = [json.load(open(path)) for path in grade_files]

    outputs = {}
    for letter in "ABCD":
        scores = [g["scores"][letter] for g in graders]
        total = sum(sum(int(s[c]) for c in CRITERIA) for s in scores) / len(scores)
        per = {c: sum(int(s[c]) for s in scores) / len(scores) for c in CRITERIA}
        outputs[letter] = {"total": total, "criteria": per, **key[case][letter]}

    # inter-grader agreement on totals
    for letter in "ABCD":
        totals = [sum(int(g["scores"][letter][c]) for c in CRITERIA) for g in graders]
        agreement["pairs"] += 1
        if totals[0] == totals[1]:
            agreement["exact"] += 1
        if abs(totals[0] - totals[1]) <= 1:
            agreement["within_1"] += 1

    # pairwise preference, one vote per grader
    votes = []
    for g in graders:
        pref = g.get("preference", "tie")
        if pref == "tie" or pref not in key[case]:
            votes.append("tie")
        else:
            votes.append(key[case][pref]["condition"])
    case_result = "tie"
    if votes[0] == votes[1] and votes[0] != "tie":
        case_result = votes[0]
    elif votes[0] != votes[1] and "tie" not in votes:
        case_result = "tie"  # split vote
    agreement["preference_cases"] += 1
    if votes[0] == votes[1]:
        agreement["preference_same"] += 1

    for condition in ("with_skill", "baseline"):
        totals = [v["total"] for v in outputs.values() if v["condition"] == condition]
        per = {c: sum(v["criteria"][c] for v in outputs.values() if v["condition"] == condition) / len(totals)
               for c in CRITERIA}
        rows.append({"case": case, "condition": condition, "total": sum(totals) / len(totals),
                     "runs": totals, "criteria": per, "preference": case_result})

if not rows:
    raise SystemExit("No cases with two graders found.")

def mean(values):
    return sum(values) / len(values) if values else 0

skill = [r for r in rows if r["condition"] == "with_skill"]
base = [r for r in rows if r["condition"] == "baseline"]
skill_mean = mean([r["total"] for r in skill])
base_mean = mean([r["total"] for r in base])
prefs = [r["preference"] for r in skill]
wins = prefs.count("with_skill")
ties = prefs.count("tie")
losses = prefs.count("baseline")

print(f"# n={len(skill)}  skill={skill_mean:.2f}  baseline={base_mean:.2f}  delta={skill_mean - base_mean:+.2f}")
print()
print("| Case | Skill (run1, run2) | Baseline (run1, run2) | Δ | Preferred |")
print("|---|---|---|---|---|")
for s, b in zip(skill, base):
    sr = ", ".join(f"{x:.1f}" for x in s["runs"])
    br = ", ".join(f"{x:.1f}" for x in b["runs"])
    label = s["preference"].replace("with_skill", "skill").replace("baseline", "baseline")
    print(f"| {s['case']} | {s['total']:.2f} ({sr}) | {b['total']:.2f} ({br}) | {s['total'] - b['total']:+.2f} | {label} |")
print()
print("| Criterion | Skill | Baseline | Δ |")
print("|---|---|---|---|")
for c in CRITERIA:
    s = mean([r["criteria"][c] for r in skill])
    b = mean([r["criteria"][c] for r in base])
    print(f"| {c} | {s:.2f} | {b:.2f} | {s - b:+.2f} |")
print()
print(f"Preference: skill {wins} · tie {ties} · baseline {losses}")
print(f"Grader agreement: totals exactly equal {agreement['exact']}/{agreement['pairs']}, "
      f"within 1 point {agreement['within_1']}/{agreement['pairs']}; "
      f"same preference {agreement['preference_same']}/{agreement['preference_cases']} cases")

out = {
    "n": len(skill), "skill_mean": round(skill_mean, 2), "baseline_mean": round(base_mean, 2),
    "delta": round(skill_mean - base_mean, 2), "wins": wins, "ties": ties, "losses": losses,
    "agreement": agreement, "rows": rows,
}
with open(os.path.join(BASE, "results.json"), "w") as fh:
    json.dump(out, fh, indent=2)
print("\nWrote results.json")
