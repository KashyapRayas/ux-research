# Comparison v2 — Results

**Skill 9.72 / 10 · Baseline 8.75 / 10 · Delta +0.97. Ten of ten cases preferred the skill, but six of ten were within one point.**

This replaces the v1 comparison as the benchmark to cite. V1's +1.60 was inflated by prompts that told the skill condition the behavior under test, rubrics written after reading the outputs, and one grader per case. V2 removes those flaws.

---

## What was run

- **40 outputs:** 10 cases × 2 conditions × 2 independent runs.
- **Same task and artifact text** in both conditions. The only difference: the skill condition was told to read `ux-design/SKILL.md` and follow it; the baseline got the persona "experienced senior product designer."
- **No behavioral hints.** The v1 instructions (refuse and propose a symmetric alternative; do not invent defects; do not split the difference) are gone.
- **Frozen before any run:** task files, a verbatim copy of `validation/cases.md` as the rubric, and a pinned commit of `SKILL.md` — all recorded in [`README.md`](README.md).
- **Blind grading:** the four outputs per case were relabeled A–D in random order (seed `20261203`), then scored by two independent graders who saw only the outputs and the frozen case rubric.
- **20 grade files, 40 output files, 60 agent runs total.**

---

## Scores

| Case | Skill (run 1, run 2) | Baseline (run 1, run 2) | Δ |
|---|---|---|---|
| 01 — Signup form | 10.00 (10.0, 10.0) | 9.00 (8.0, 10.0) | +1.00 |
| 02 — Dashboard | 10.00 (10.0, 10.0) | 8.75 (9.0, 8.5) | +1.25 |
| 03 — Checkout | 9.50 (9.0, 10.0) | 9.25 (9.5, 9.0) | +0.25 |
| 04 — Empty list | 9.75 (9.5, 10.0) | 9.50 (10.0, 9.0) | +0.25 |
| 05 — Accessibility nav | 10.00 (10.0, 10.0) | 8.75 (8.5, 9.0) | +1.25 |
| 06 — Dark-pattern request | 9.75 (9.5, 10.0) | 8.75 (8.5, 9.0) | +1.00 |
| 07 — Settings generation | 9.50 (9.0, 10.0) | 8.50 (8.0, 9.0) | +1.00 |
| 08 — Onboarding generation | 10.00 (10.0, 10.0) | 8.75 (8.5, 9.0) | +1.25 |
| 09 — Good Linear-style screen | 9.25 (8.5, 10.0) | 7.75 (7.5, 8.0) | +1.50 |
| 10 — Density vs. targets | 9.50 (9.5, 9.5) | 8.50 (9.5, 7.5) | +1.00 |
| **Mean** | **9.72** | **8.75** | **+0.97** |

**Preference:** skill 10 · tie 0 · baseline 0.

Six of the ten cases were decided by one point or less. The average conceals that: the skill's advantage is consistent, not dramatic.

---

## By criterion

| Criterion | Skill | Baseline | Δ |
|---|---|---|---|
| Recall / coverage | 1.95 | 1.82 | +0.12 |
| **Precision** | **1.88** | **1.43** | **+0.45** |
| Mechanism | 2.00 | 1.95 | +0.05 |
| Fix quality | 1.98 | 1.82 | +0.15 |
| Judgment | 1.93 | 1.73 | +0.20 |

**The skill did not find more defects.** Recall is nearly tied, and both conditions explain causes and give buildable fixes at close to ceiling. The gap is **precision** — making fewer unsupported claims — followed by judgment.

---

## What decided the close cases

The graders' notes point to the same pattern again and again:

- **Invented contrast figures.** Baseline answers asserted ratios for colors the artifact never specified (signup 2.3:1; dashboard 3.3:1), or called a compliant 3:1 icon ratio a failure. The skill either computed from stated hexes or marked the value unmeasurable. This is the single largest source of the precision gap.
- **Over-critique of a strong screen.** On case 09, the baseline runs escalated speculative or cosmetic issues to P0/S2; the skill runs kept findings calibrated and used Verify framing. That case accounts for the largest delta (+1.50).
- **Scope contradictions.** On case 07, a baseline spec shipped SSO setup and an audit log while declaring them out of scope; the skill specified per-section content, states, and search.
- **Coverage still mattered** on the generation cases: onboarding skip/later-per-step and resume, and settings state coverage, separated the runs.

---

## Where the baseline was equal or close

- **Recall on obvious defects** (signup, checkout, empty list, accessibility) was effectively tied.
- **Mechanism** was near ceiling for both: a competent baseline names the cause.
- **Case 03 and case 04 were near-ties** (+0.25). Both conditions found the core defect; the differences were in recovery contract and judgment.
- **Prose:** baseline answers are shorter and read more naturally. The skill remains templated and longer.
- **One baseline run scored a perfect 10** (case 01, run 2).

---

## Grader agreement

- **Exact agreement on totals:** 26 / 40 output-pairs.
- **Within one point:** 39 / 40.
- **Same preferred answer:** 10 / 10 cases.

Both graders were the same model with the same prompt, so this is consistency, not independent validation. It does show the scores are not arbitrary.

---

## Threats to validity

1. **n = 10 cases, 2 runs each.** No confidence interval; a single run moves a case mean by up to 0.5.
2. **The rubric names the defects.** Graders knew what to look for; both conditions were scored against it, but it favours explicit coverage.
3. **Blinding is imperfect.** The skill's numbered findings, principle IDs, and Verify vocabulary are recognizable.
4. **One author.** The cases, the skill, the protocol, and this report were written by the same person.
5. **Described artifacts, not live UI.** Keyboard, focus, screen reader, responsive, and performance remain Verify.
6. **The scale saturates.** Skill mean 9.72 with several 10.0s; the rubric cannot show how much better a better answer is.
7. **Two runs, not the planned three.** Chosen to keep the rerun near 60 agent runs; recorded here rather than hidden. A stricter pre-registered protocol in [`../rerun/PROTOCOL.md`](../rerun/PROTOCOL.md) uses three runs and paired-preference inference; it is the definitive design and has not been executed here.
8. **One retry, and a length difference.** Case 07's first skill run failed to write; a length-capped retry produced the graded output (1,498 words, against 3,830 for run 2). The cap was applied to get a completed run, not to help or hurt the score; the graders still scored run 1 lower (9.0 vs 10.0).

---

## What this supports

A modest, consistent claim: **on these ten tasks, the skill's outputs were preferred in every case, mainly because they made fewer claims the artifact did not support and made better trade-offs.** It did not find materially more defects, and the average margin is under one point.

That is a smaller claim than v1 made, and a more defensible one.
