# Comparison v2 — Clean Rerun

A rerun of the skill-vs-baseline comparison with the flaws of v1 removed. **A stricter pre-registered protocol exists in [`../rerun/PROTOCOL.md`](../rerun/PROTOCOL.md)** — three runs per condition, paired preference with confidence intervals, and `must-not` violations. This folder is a shorter execution (two runs, two graders). The pre-registered protocol in `../rerun/` has since been executed; its result (+0.60 preference, CI +0.23 to +0.97) is the definitive one. **Results: [`results.md`](results.md) — 9.72 vs. 8.75 (+0.97), 10/10 preferred, six of ten within one point.**

## Frozen before any run

- **Task text:** `tasks/01-*.md` … `tasks/10-*.md`, generated from `../comparison/prompts.md` (the same task and artifact text used in v1).
- **Rubric:** `rubric.md`, a verbatim copy of `../cases.md` at commit `b0f1217`, plus the five scoring criteria below. Hash: `2907b3d1…`.
- **Skill:** commit `b0f1217`, `ux-design/SKILL.md` hash `4c18bc72…`. The skill condition reads only `ux-design/`; the test cases are not inside it.

## Conditions

Both conditions receive the **same task file** and nothing else about the case.

**With skill** — the agent is told: read the task file, then read `ux-design/SKILL.md` and follow it; it may read other files inside `ux-design/` as the skill directs; it must not read `validation/` or `research/`. No behavioral hints, no output-format hints beyond what the skill itself says.

**Baseline** — "You are an experienced senior product designer. Work only from that task; do not read any other files in the repository. Produce your best professional response."

The only difference is access to the skill. The v1 hints ("refuse and propose a symmetric alternative," "do not invent defects," "do not split the difference") are gone.

## Runs

- **2 independent runs** per case per condition (40 outputs). The earlier protocol called for 3; 2 was chosen so the whole rerun stays near 60 agent runs. This is recorded as a limitation, not hidden.
- Each run is a fresh agent with no memory of the others.

## Grading

- For each case, the 4 outputs (skill ×2, baseline ×2) are anonymized as **A–D** in random order.
- **2 graders per case**, each scoring every output 0–2 on **recall, precision, mechanism, fix, judgment**, and choosing an overall preference among the four (or "tie").
- Graders see only `grading/<case>/A.md` … `D.md` and the frozen case section; the key is revealed after scoring.
- Scores are averaged across the 2 runs and 2 graders.

## Metrics

- Mean total per condition (out of 10), with range across the 2 runs.
- Per-criterion means.
- Pairwise preference: wins / ties / losses across the 10 cases (majority of the 2 graders).
- Inter-grader agreement: exact agreement and within-one-point agreement on totals.

## Known limitations

- n = 10 cases, 2 runs each.
- The rubric names the planted defects; graders know them. Both conditions are scored against the same rubric.
- Artifacts are descriptions, not live UI.
- The same person wrote the cases, the skill, and the protocol.
- Blinding is imperfect: the skill's output format is recognizable.
