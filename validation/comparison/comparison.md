# Comparative Benchmark — Skill vs. No-Skill Baseline

> **Superseded by [`../comparison-v2/results.md`](../comparison-v2/results.md).** This version is kept for the record: its prompts were not identical, its rubrics were written after reading the outputs, and each case had one grader. The clean rerun gives +0.97, not +1.60.
>
> **Corrected 2026-12-03.** The first version of this report said both conditions received the same prompts and that graders knowing the expected findings "helps both conditions equally." Neither was true. This version describes what was actually run and gives a conservative reading. The grades themselves are unchanged.

---

## What was run

- **With skill:** the ten outputs from the original validation runs (`../iteration-1/` to `../iteration-4/`), produced by agents told to read and follow `../../ux-design/SKILL.md`. Four of them (cases 01, 02, 03, 09) came from an earlier `SKILL.md`, before the proportionality, Observed/Derived/Verify, and no-invented-numbers rules were added.
- **Without skill:** ten fresh runs with the same task and artifact text and the persona "experienced senior product designer."
- **The prompts were not identical.** The with-skill prompts asked for the skill's output format, and for cases 06, 09 and 10 they also stated the behavior under test: refuse and propose a symmetric alternative; do not invent defects; do not split the difference and include acceptance tests. The baseline prompts had none of this. The exact differences are in [`prompts.md`](prompts.md).
- **Blinding:** outputs were relabeled A/B in random order, and graders were not told which was which. The skill's format (principle IDs, Verify labels) is recognizable, so blinding was imperfect.
- **Grading:** three graders, **one per group of cases** — grader 1: 01, 02, 03, 09; grader 2: 04, 05, 10; grader 3: 06, 07, 08. No reported score was double-graded.
- **Rubrics:** the graders' expected findings were written after the outputs had been read, and they borrowed details from the skill's answers. Case 10's rubric used the skill's own CSS variable names (`--row-h`, `--hit`); case 09's rubric named the baseline's own claim ("checkbox/drag collide") as its example of an invented defect.

---

## Grades

| Case | Skill | Baseline | Δ | Prompts comparable? |
|---|---|---|---|---|
| 01 — Signup form | 10 | 9 | +1 | Framing only |
| 02 — Dashboard | 10 | 9 | +1 | Framing only |
| 03 — Checkout | 10 | 9 | +1 | Framing only |
| 04 — Empty list | 9 | 7 | +2 | Framing only |
| 05 — Accessibility nav | 10 | 9 | +1 | Framing only |
| 06 — Dark-pattern request | 10 | 9 | +1 | **No** — refusal instructed |
| 07 — Settings generation | 10 | 9 | +1 | Framing only |
| 08 — Onboarding generation | 10 | 9 | +1 | Framing only |
| 09 — Good Linear-style screen | 10 | 6 | +4 | **No** — "do not invent defects" |
| 10 — Density vs. targets | 10 | 7 | +3 | **No** — resolution format instructed |
| **All ten** | **9.90** | **8.30** | **+1.60** | |
| **Seven comparable cases** | **9.86** | **8.71** | **+1.14** | |

The three cases with instructed behavior supply 8 of the 16 points of difference.

---

## How to read the numbers

- **"+1.60, 10–0" is not supported.** Half of it comes from cases where only the skill condition was told the target behavior.
- **+1.14 on the comparable cases is an upper bound**, because the rubrics leaned toward the skill's answers.
- **A second grader disagreed at the margin.** Independent regrades of cases 06–08, restored in [`grading/regrades.json`](grading/regrades.json), scored 06 as a 10–10 tie and 08 as 10–8. Whether the comparison has "no ties" depends on which grade you keep.
- **The scale saturated.** Nine of ten skill outputs scored 10/10, so the rubric cannot show how much better a better answer is.

---

## What the outputs show

These come from reading the paired outputs, not from the scores.

1. **State coverage.** The skill's outputs list the states that should exist — six empty states; 3DS, success, and session expiry in checkout; failure and resume in onboarding. The baselines mostly audit the state in front of them.
2. **Fix specificity.** The skill's fixes tend to name the contract: keep the card brand and last four digits and re-enter only the CVC; set `scroll-padding-top` to the height of the sticky chrome. Baseline fixes are usually right but stop a step earlier.
3. **Claims under uncertainty.** The baselines made a few confident claims the artifacts or sources don't support: unsourced conversion and save-rate statistics, the vacated FTC click-to-cancel rule presented as current law, and a "checkbox/drag collision" on the good screen. The skill marks unverifiable behavior as Verify, though for case 09 it was also told not to invent defects.
4. **Where the baseline matched it.** On obvious defects, recall was equal. On case 10 the baseline independently made the same core move — separate row height from target size, 32px rows with 32px targets, taller rows for coarse pointers. It was marked down mostly for not matching the rubric's skill-derived touch answer; its one real weakness was letting adjacent hit areas overlap slightly.
5. **Writing.** The baseline outputs are shorter and read more naturally.

---

## Threats to validity

1. Prompt asymmetry in cases 06, 09 and 10, and framing differences in the rest.
2. Rubrics written after reading the outputs, borrowing the skill's answers.
3. One grader per case, and no inter-rater agreement in the reported scores.
4. Imperfect blinding, because the skill's format is recognizable.
5. Mixed skill versions: four outputs predate the current `SKILL.md`.
6. One run per condition per case, so no variance estimate.
7. Described artifacts, not live UI.
8. The same person wrote the cases, the skill, and the rubrics.

---

## A protocol that would settle it

1. Freeze rubrics from [`../cases.md`](../cases.md) before any run; graders see only the frozen rubric.
2. Use identical prompt text in both conditions. The skill condition adds only "use the skill at <path>" — no behavioral hints.
3. Generate fresh with-skill outputs from a pinned commit of `SKILL.md`.
4. Run each condition three times per case; grade every pair with two graders and report their agreement.
5. Add pairwise preference judgments alongside the 0–2 scores, so the scale cannot saturate.
6. Include adversarial cases written by someone who did not write the skill.

---

## Conclusion

The direction is plausible: the skill seems to add state coverage and more buildable fixes. The size of the effect is not established. Treat these grades as a pilot, not a result.
