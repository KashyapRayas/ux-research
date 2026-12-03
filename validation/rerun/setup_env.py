#!/usr/bin/env python3
"""Build the isolated environment the rerun's agents work in.

Usage: python3 setup_env.py <env_dir> <commit>

- extracts ux-design/ at <commit> into <env_dir>/skill/ (git archive)
- copies prompts/*.md into <env_dir>/prompts/
- writes <env_dir>/manifest.json with one opaque id per (case, condition, run);
  each response is written to <env_dir>/outputs/<id>.md, so no agent's path
  reveals its condition
"""

import json
import os
import secrets
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
env, commit = os.path.abspath(sys.argv[1]), sys.argv[2]
if os.path.exists(env):
    raise SystemExit(f"{env} already exists; use a fresh folder")

archive = subprocess.run(["git", "-C", REPO, "archive", commit, "ux-design"],
                         check=True, capture_output=True).stdout
os.makedirs(os.path.join(env, "skill"))
subprocess.run(["tar", "-x", "-C", os.path.join(env, "skill")], input=archive, check=True)
tree = subprocess.run(["git", "-C", REPO, "rev-parse", f"{commit}:ux-design"],
                      check=True, capture_output=True, text=True).stdout.strip()

for folder in ("prompts", "outputs", "grades"):
    os.makedirs(os.path.join(env, folder))
cases = sorted(name[:-3] for name in os.listdir(os.path.join(HERE, "prompts")) if name.endswith(".md"))
for case in cases:
    shutil.copyfile(os.path.join(HERE, "prompts", f"{case}.md"), os.path.join(env, "prompts", f"{case}.md"))

responses, used = {}, set()
for case in cases:
    for condition in ("with_skill", "without_skill"):
        for run in (1, 2, 3):
            rid = secrets.token_hex(2)
            while rid in used:
                rid = secrets.token_hex(2)
            used.add(rid)
            responses[rid] = {"case": case, "condition": condition, "run": run, "file": f"outputs/{rid}.md"}
with open(os.path.join(env, "manifest.json"), "w") as fh:
    json.dump({"commit": commit, "tree": tree, "responses": responses}, fh, indent=2)

print(f"env: {env}")
print(f"skill: {commit} (ux-design tree {tree[:12]})")
for run in (1, 2, 3):
    print(f"run {run}:")
    for case in cases:
        ids = {r["condition"]: rid for rid, r in responses.items() if r["case"] == case and r["run"] == run}
        print(f"  {case:16} skill={ids['with_skill']}  base={ids['without_skill']}")
