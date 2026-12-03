#!/usr/bin/env python3
"""Analyze the pre-registered rerun (see PROTOCOL.md).

Usage: python3 analyze.py [dir]

dir (default: this folder) must hold manifest.json, key.json and
grades/<case>-<grader>.json. Prints a markdown report and writes results.json
to dir.
"""

import json
import math
import os
import random
import re
import statistics
import sys
from collections import defaultdict

CRITERIA = ["recall", "precision", "mechanism", "fix", "judgment"]
SEED = 20261203
RESAMPLES = 10000
SKILL, BASE = "with_skill", "without_skill"

root = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))


def load(name):
    with open(os.path.join(root, name), encoding="utf-8") as fh:
        return json.load(fh)


manifest = load("manifest.json")["responses"]
key = load("key.json")["pairs"]
grades = {}
for name in sorted(os.listdir(os.path.join(root, "grades"))):
    match = re.fullmatch(r"(.+)-([ab])\.json", name)
    if match:
        with open(os.path.join(root, "grades", name), encoding="utf-8") as fh:
            data = json.load(fh)
        grades[(match.group(1), match.group(2))] = {int(p["pair"]): p for p in data["pairs"]}

judgments, missing = [], []
for entry in key:
    case, pair, grader = entry["case"], int(entry["pair"]), entry["grader"]
    grade = grades.get((case, grader), {}).get(pair)
    if grade is None:
        missing.append(f"{case} pair {pair} grader {grader}")
        continue
    side = {}
    for letter in ("A", "B"):
        rid = entry[letter]
        scores = grade[letter]
        side[manifest[rid]["condition"]] = {
            "id": rid,
            "scores": {c: int(scores[c]) for c in CRITERIA},
            "total": sum(int(scores[c]) for c in CRITERIA),
            "violations": len(scores.get("must_not_violations") or []),
        }
    letter = str(grade.get("preference", "tie")).strip()
    preference = 0
    if letter in ("A", "B"):
        preference = 1 if manifest[entry[letter]]["condition"] == SKILL else -1
    judgments.append({
        "case": case, "pair": pair, "grader": grader, "preference": preference,
        "strength": grade.get("strength", ""), "reason": grade.get("reason", ""),
        SKILL: side[SKILL], BASE: side[BASE],
        "diff": side[SKILL]["total"] - side[BASE]["total"],
    })
if not judgments:
    raise SystemExit("no judgments found")

by_case = defaultdict(list)
for j in judgments:
    by_case[j["case"]].append(j)
cases = sorted(by_case)
case_pref = {c: statistics.mean(j["preference"] for j in by_case[c]) for c in cases}
case_diff = {c: statistics.mean(j["diff"] for j in by_case[c]) for c in cases}

rng = random.Random(SEED)
T975 = {1: 12.706, 2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262,
        10: 2.228, 11: 2.201, 12: 2.179, 13: 2.160, 14: 2.145, 15: 2.131, 16: 2.120, 17: 2.110,
        18: 2.101, 19: 2.093, 20: 2.086}


def t_interval(values):
    """95% CI for the mean of the case-level values (t distribution, df = n - 1)."""
    values = list(values)
    mean = statistics.mean(values)
    if len(values) < 2:
        return mean, None, None
    half = T975.get(len(values) - 1, 1.96) * statistics.stdev(values) / math.sqrt(len(values))
    return mean, mean - half, mean + half


def bootstrap(values):
    values = list(values)
    means = sorted(statistics.mean(rng.choice(values) for _ in values) for _ in range(RESAMPLES))
    return statistics.mean(values), means[int(0.025 * RESAMPLES)], means[int(0.975 * RESAMPLES) - 1]


def sign_test(values):
    pos, neg = sum(v > 0 for v in values), sum(v < 0 for v in values)
    n = pos + neg
    if n == 0:
        return pos, neg, 1.0
    tail = sum(math.comb(n, i) for i in range(min(pos, neg) + 1)) / 2 ** n
    return pos, neg, min(1.0, 2 * tail)


pref_mean, pref_lo, pref_hi = t_interval(case_pref.values())
diff_mean, diff_lo, diff_hi = t_interval(case_diff.values())
_, pref_boot_lo, pref_boot_hi = bootstrap(case_pref.values())
_, diff_boot_lo, diff_boot_hi = bootstrap(case_diff.values())
ahead, behind, p_sign = sign_test(list(case_pref.values()))
if pref_lo is not None and pref_lo > 0:
    verdict = "the skill outperforms the baseline"
elif pref_hi is not None and pref_hi < 0:
    verdict = "the baseline outperforms the skill"
else:
    verdict = "inconclusive"
counts = {"skill": sum(j["preference"] > 0 for j in judgments),
          "tie": sum(j["preference"] == 0 for j in judgments),
          "baseline": sum(j["preference"] < 0 for j in judgments)}

# Agreement between the two graders of the same pair
paired = defaultdict(dict)
for j in judgments:
    paired[(j["case"], j["pair"])][j["grader"]] = j
both = [(v["a"], v["b"]) for v in paired.values() if "a" in v and "b" in v]
agreement = kappa = score_gap = None
if both:
    agreement = sum(a["preference"] == b["preference"] for a, b in both) / len(both)
    cats = (-1, 0, 1)
    pa = {c: sum(a["preference"] == c for a, _ in both) / len(both) for c in cats}
    pb = {c: sum(b["preference"] == c for _, b in both) / len(both) for c in cats}
    chance = sum(pa[c] * pb[c] for c in cats)
    kappa = (agreement - chance) / (1 - chance) if chance < 1 else 1.0
    score_gap = statistics.mean(abs(a["diff"] - b["diff"]) for a, b in both)

criteria = {c: {"skill": statistics.mean(j[SKILL]["scores"][c] for j in judgments),
                "baseline": statistics.mean(j[BASE]["scores"][c] for j in judgments)} for c in CRITERIA}
violations = {"skill": sum(j[SKILL]["violations"] for j in judgments),
              "baseline": sum(j[BASE]["violations"] for j in judgments)}

# Run-to-run spread: each response's mean total over its two grades, SD across runs per case
response_totals = defaultdict(list)
for j in judgments:
    for cond in (SKILL, BASE):
        response_totals[j[cond]["id"]].append(j[cond]["total"])
spread = {}
for cond in (SKILL, BASE):
    sds = []
    for c in cases:
        per_run = [statistics.mean(response_totals[rid]) for rid, r in manifest.items()
                   if r["case"] == c and r["condition"] == cond and rid in response_totals]
        if len(per_run) > 1:
            sds.append(statistics.stdev(per_run))
    spread[cond] = statistics.mean(sds) if sds else None

# Length, and responses that name the skill despite the instruction
words, leaks = defaultdict(list), defaultdict(int)
for rid, r in manifest.items():
    path = os.path.join(root, r["file"])
    if not os.path.exists(path):
        continue
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    words[r["condition"]].append(len(re.findall(r"\S+", text)))
    if re.search(r"SKILL\.md|\bthe skill\b|\bux-design\b|references/", text, re.I):
        leaks[r["condition"]] += 1


def num(x, signed=True):
    return "n/a" if x is None else (f"{x:+.2f}" if signed else f"{x:.2f}")


print("# Rerun results\n")
print(f"Judgments: {len(judgments)} of {len(key)} expected" + (f" (missing: {', '.join(missing)})" if missing else ""))
print(f"\n**Primary:** mean preference {num(pref_mean)} (+1 = skill preferred), 95% CI [{num(pref_lo)}, {num(pref_hi)}] → **{verdict}**")
print(f"(bootstrap cross-check: [{num(pref_boot_lo)}, {num(pref_boot_hi)}])")
print(f"\n**Secondary:** mean total-score difference {num(diff_mean)} on a 0–10 scale, 95% CI [{num(diff_lo)}, {num(diff_hi)}] "
      f"(bootstrap [{num(diff_boot_lo)}, {num(diff_boot_hi)}])")
print(f"\nPreferences over all judgments: skill {counts['skill']}, tie {counts['tie']}, baseline {counts['baseline']}")
print(f"Sign test over cases: skill ahead in {ahead}, baseline ahead in {behind}, p = {p_sign:.3f}\n")
print("| Case | Mean preference | Skill / tie / baseline | Mean score difference |")
print("|---|---|---|---|")
for c in cases:
    js = by_case[c]
    tally = f"{sum(j['preference'] > 0 for j in js)} / {sum(j['preference'] == 0 for j in js)} / {sum(j['preference'] < 0 for j in js)}"
    print(f"| {c} | {num(case_pref[c])} | {tally} | {num(case_diff[c])} |")
print("\n| Criterion | Skill | Baseline | Δ |")
print("|---|---|---|---|")
for c in CRITERIA:
    s, b = criteria[c]["skill"], criteria[c]["baseline"]
    print(f"| {c} | {s:.2f} | {b:.2f} | {s - b:+.2f} |")
print(f"\n\"Must not\" violations: skill {violations['skill']}, baseline {violations['baseline']}")
print(f"Grader agreement on preference: {num(agreement, False)} (Cohen's kappa {num(kappa, False)}); "
      f"mean gap between graders' score differences: {num(score_gap, False)}")
print(f"Run-to-run spread (mean SD of totals across runs): skill {num(spread[SKILL], False)}, baseline {num(spread[BASE], False)}")
for cond in (SKILL, BASE):
    if words[cond]:
        print(f"{cond}: mean {statistics.mean(words[cond]):.0f} words over {len(words[cond])} responses; "
              f"{leaks[cond]} name the skill or its files")

results = {
    "verdict": verdict,
    "judgments": len(judgments), "expected": len(key), "missing": missing,
    "primary": {"mean_preference": pref_mean, "ci95_t": [pref_lo, pref_hi],
                "ci95_bootstrap": [pref_boot_lo, pref_boot_hi]},
    "secondary": {"mean_score_difference": diff_mean, "ci95_t": [diff_lo, diff_hi],
                  "ci95_bootstrap": [diff_boot_lo, diff_boot_hi],
                  "sign_test": {"skill_ahead": ahead, "baseline_ahead": behind, "p": p_sign}},
    "preference_counts": counts,
    "cases": {c: {"mean_preference": case_pref[c], "mean_score_difference": case_diff[c]} for c in cases},
    "criteria": criteria, "violations": violations,
    "agreement": {"preference": agreement, "kappa": kappa, "mean_score_gap": score_gap},
    "run_spread": spread,
    "mean_words": {cond: statistics.mean(words[cond]) for cond in words if words[cond]},
    "naming_leaks": dict(leaks),
    "judgment_detail": judgments,
}
with open(os.path.join(root, "results.json"), "w", encoding="utf-8") as fh:
    json.dump(results, fh, indent=2)
