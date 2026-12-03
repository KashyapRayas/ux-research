#!/usr/bin/env python3
"""Build the blind grading folders for the rerun (see PROTOCOL.md).

Usage: python3 anonymize.py <env_dir> [--seed 20261203]

Pairs run n with the skill against run n without it. For each case, grader "a"
gets a random A/B order per pair and grader "b" gets the opposite order. Writes
<env_dir>/grading/<case>-<grader>/{task.md, rubric.md, pair-<n>/A.md, pair-<n>/B.md}
and <env_dir>/key.json, which maps the letters back to response ids.
"""

import argparse
import json
import os
import random
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
parser = argparse.ArgumentParser(description="Build blind grading folders for the rerun.")
parser.add_argument("env")
parser.add_argument("--seed", type=int, default=20261203)
args = parser.parse_args()
rng = random.Random(args.seed)

with open(os.path.join(args.env, "manifest.json")) as fh:
    manifest = json.load(fh)["responses"]
index = {(r["case"], r["condition"], r["run"]): rid for rid, r in manifest.items()}
cases = sorted({r["case"] for r in manifest.values()})

pairs = []
for case in cases:
    for run in (1, 2, 3):
        order = [index[(case, "with_skill", run)], index[(case, "without_skill", run)]]
        rng.shuffle(order)
        for grader, (first, second) in (("a", order), ("b", order[::-1])):
            folder = os.path.join(args.env, "grading", f"{case}-{grader}")
            os.makedirs(os.path.join(folder, f"pair-{run}"), exist_ok=True)
            shutil.copyfile(os.path.join(args.env, "prompts", f"{case}.md"), os.path.join(folder, "task.md"))
            shutil.copyfile(os.path.join(HERE, "rubric", f"{case}.md"), os.path.join(folder, "rubric.md"))
            for letter, rid in (("A", first), ("B", second)):
                shutil.copyfile(os.path.join(args.env, manifest[rid]["file"]),
                                os.path.join(folder, f"pair-{run}", f"{letter}.md"))
            pairs.append({"case": case, "pair": run, "grader": grader, "A": first, "B": second})

with open(os.path.join(args.env, "key.json"), "w") as fh:
    json.dump({"seed": args.seed, "pairs": pairs}, fh, indent=2)
print(f"wrote {len(pairs)} grader-pair entries for {len(cases)} cases (seed {args.seed})")
