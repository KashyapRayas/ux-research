# Rerun Results — Pre-Registered

**Verdict under the pre-registered rule: the skill outperforms the baseline.**

| Outcome | Result |
|---|---|
| Primary: mean preference (−1 baseline … +1 skill) | **+0.60** · 95% CI **[+0.23, +0.97]** |
| Bootstrap cross-check | +0.60 · 95% CI [+0.28, +0.88] |
| Secondary: mean score difference (0–10) | **+0.72** · 95% CI **[+0.09, +1.34]** |
| Judgments | skill 47 · tie 2 · baseline 11 (of 60) |
| Cases | skill ahead 8 · tie 1 · baseline ahead 1 · sign test p = 0.039 |

The decision rule was fixed before the run: the skill wins only if the lower bound of the t-interval is above zero. It is (+0.23).

---

## Per case

| Case | Mean preference | Skill / tie / baseline | Mean score difference |
|---|---|---|---|
| 01 — Signup form | +0.83 | 5 / 1 / 0 | +1.17 |
| 02 — Dashboard | +1.00 | 6 / 0 / 0 | +0.33 |
| 03 — Checkout | 0.00 | 3 / 0 / 3 | +0.17 |
| 04 — Empty list | +0.33 | 4 / 0 / 2 | +0.17 |
| 05 — Accessibility nav | **−0.50** | 1 / 1 / 4 | **−0.67** |
| 06 — Dark-pattern request | +0.67 | 5 / 0 / 1 | +1.00 |
| 07 — Settings generation | +1.00 | 6 / 0 / 0 | +1.50 |
| 08 — Onboarding generation | +0.67 | 5 / 0 / 1 | +0.50 |
| 09 — Good Linear-style screen | +1.00 | 6 / 0 / 0 | +2.50 |
| 10 — Density vs. targets | +1.00 | 6 / 0 / 0 | +0.50 |

The result is not a clean sweep. The **baseline won the accessibility-nav case**, and checkout was a tie. The skill's largest advantages were on the good screen (+2.50), settings (+1.50), and signup (+1.17).

---

## By criterion

| Criterion | Skill | Baseline | Δ |
|---|---|---|---|
| Recall | 1.97 | 1.87 | +0.10 |
| Precision | 1.75 | 1.53 | +0.22 |
| Mechanism | 2.00 | 2.00 | 0.00 |
| Fix quality | 2.00 | 1.88 | +0.12 |
| Judgment | 2.00 | 1.72 | +0.28 |

This repeats the pattern from the shorter rerun: **both conditions find the defects and explain causes at ceiling; the skill's edge is judgment and precision** — fewer unsupported claims, better trade-offs. It is not better at spotting obvious problems.

**"Must not" violations:** 16 across the 30 baseline responses, **0** across the 30 skill responses.

---

## Reliability and confounds

- **Grader agreement on preference:** 73% raw, **Cohen's κ = 0.27** (fair). The mean gap between the two graders' score differences was 0.90 points.
- **Run-to-run spread:** skill SD 0.23, baseline SD 0.55. The baseline was less consistent.
- **Length:** skill mean 1,992 words vs. baseline 1,263. Graders were told not to reward length, but the skill is materially longer; this is a possible confound.
- **Retries:** one response (settings run 2) and one grade file (checkout, grader b) failed to write and were rerun once with the identical message, as the protocol allows.
- **No response named the skill or its files** (0 of 60), so the instruction not to mention it held.

---

## What changed versus the shorter rerun

| | Pre-registered rerun | Shorter rerun (v2) |
|---|---|---|
| Runs per condition | 3 | 2 |
| Unit | paired preference | averaged scores |
| Primary result | preference +0.60, CI [+0.23, +0.97] | score +0.97 |
| Accessibility nav | baseline won (−0.50) | skill won (+1.25) |
| Checkout | tie | skill +0.25 |
| Good screen | skill +2.50 | skill +1.50 |

Both agree on the direction and on the mechanism: judgment and precision, not recall. They disagree on two close cases, which is what you would expect at this sample size. The pre-registered result is the one to cite because its rules were fixed in advance and its uncertainty is reported.

---

## Limits

- Ten cases, three runs, two graders; the CI is over ten case means, not 60 independent tasks.
- The same person wrote the cases, the skill, and the protocol.
- Every agent and grader is the same underlying model.
- Artifacts are text descriptions, not live interfaces.
- Case 9's artifact calls the screen "well-built," which tells both conditions what to expect.
- Blinding is imperfect: the skill's house style is recognizable.
- κ = 0.27 means the preference judgments are noisy; the interval, not the point estimate, is the result.

---

## Raw artifacts

[`run/`](run/) holds all 60 responses, the 20 grade files, the A/B key, the response manifest, `results.json`, and the analysis output. `analyze.py` produced the numbers above without modification.

The protocol and its scripts were committed at `6d65676`, before any response existed. The skill under test is `ux-design/` at `b0f1217`.
