#!/usr/bin/env python3
"""Anonymize the v2 runs for blind grading (four outputs per case).

Reads `runs/<case>/{with-skill,baseline}/run-{1,2}.md`, shuffles the four
outputs to A-D, writes `_grading/<case>/<letter>.md`, and records the mapping
plus the seed in `_grading/key.json`.

Usage: python3 anonymize-v2.py [--seed N]
"""

import argparse
import json
import os
import random
import shutil

parser = argparse.ArgumentParser(description="Anonymize v2 runs for blind grading.")
parser.add_argument("--seed", type=int, help="shuffle seed (default: random; always recorded)")
args = parser.parse_args()
seed = args.seed if args.seed is not None else random.SystemRandom().randrange(2**31)
rng = random.Random(seed)

BASE = os.path.dirname(os.path.abspath(__file__))
RUNS = os.path.join(BASE, "runs")
OUT = os.path.join(BASE, "_grading")

cases = sorted(d for d in os.listdir(RUNS) if os.path.isdir(os.path.join(RUNS, d)))
key = {}
for case in cases:
    entries = []
    for condition, folder in (("with_skill", "with-skill"), ("baseline", "baseline")):
        for run in (1, 2):
            path = os.path.join(RUNS, case, folder, f"run-{run}.md")
            if os.path.exists(path):
                entries.append({"condition": condition, "run": run, "path": path})
    if len(entries) != 4:
        print(f"skip {case}: found {len(entries)} of 4 outputs")
        continue
    rng.shuffle(entries)
    case_out = os.path.join(OUT, case)
    os.makedirs(case_out, exist_ok=True)
    mapping = {}
    for letter, entry in zip("ABCD", entries):
        shutil.copyfile(entry["path"], os.path.join(case_out, letter + ".md"))
        mapping[letter] = {"condition": entry["condition"], "run": entry["run"]}
    key[case] = mapping

with open(os.path.join(OUT, "key.json"), "w") as fh:
    json.dump({"seed": seed, "cases": key}, fh, indent=2)
print(f"Wrote {len(key)} anonymized cases to {OUT} (seed {seed})")
