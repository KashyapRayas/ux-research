#!/usr/bin/env python3
"""Anonymize paired outputs for blind grading.

Creates `_grading/<case>/A.md` and `B.md`, plus `_grading/key.json`, which maps
the letters to conditions and records the shuffle seed. Graders should see only
A/B; reveal the key after scoring.

Usage: python3 anonymize.py [--seed N]
"""

import argparse
import json
import os
import random
import shutil

parser = argparse.ArgumentParser(description="Anonymize paired outputs for blind grading.")
parser.add_argument("--seed", type=int, help="shuffle seed (default: random; always recorded in key.json)")
args = parser.parse_args()
seed = args.seed if args.seed is not None else random.SystemRandom().randrange(2**31)
rng = random.Random(seed)

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "_grading")

cases = sorted(d for d in os.listdir(BASE) if os.path.isdir(os.path.join(BASE, d)) and d[0].isdigit())
if not cases:
    raise SystemExit("No case directories found.")

os.makedirs(OUT, exist_ok=True)
key = {}
for case in cases:
    with_path = os.path.join(BASE, case, "with_skill.md")
    without_path = os.path.join(BASE, case, "without_skill.md")
    if not (os.path.exists(with_path) and os.path.exists(without_path)):
        print(f"skip {case}: missing a condition")
        continue
    pair = [("with_skill", with_path), ("without_skill", without_path)]
    rng.shuffle(pair)
    case_out = os.path.join(OUT, case)
    os.makedirs(case_out, exist_ok=True)
    shutil.copyfile(pair[0][1], os.path.join(case_out, "A.md"))
    shutil.copyfile(pair[1][1], os.path.join(case_out, "B.md"))
    key[case] = {"A": pair[0][0], "B": pair[1][0]}

with open(os.path.join(OUT, "key.json"), "w") as fh:
    json.dump({"seed": seed, "cases": key}, fh, indent=2)
print(f"Wrote {len(key)} anonymized pairs to {OUT} (seed {seed})")
