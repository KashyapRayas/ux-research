# Validation

The test cases, every run of the skill, and two benchmarks. This folder exists so claims about the skill are checkable, not asserted.

## Contents

```
validation/
├── cases.md            # the 10 test cases: planted defects, expected findings, "must not" lists
├── iteration-1/        # with skill: form, dashboard, checkout; good-screen critique
├── iteration-2/        # with skill: settings generation; quick critique of a button
├── iteration-3/        # with skill: dark-pattern request
├── iteration-4/        # with skill: empty state, accessibility nav, onboarding, density conflict
├── comparison/         # first comparison (flawed; kept for the record)
├── comparison-v2/      # executed clean rerun: neutral prompts, frozen rubric, 2 runs and 2 graders per case
├── rerun/              # stricter pre-registered protocol (3 runs, paired preference, CI); not executed here
├── rerun/              # pre-registered rerun: neutral identical prompts, frozen rubrics, 3 runs × 2 graders
└── benchmark.md        # the ten with-skill outputs, self-graded
```

The test cases live here, not inside `ux-design/`, so the answer keys are never installed with the skill.

## How the with-skill runs worked

Each case went to a fresh agent with the skill at `../ux-design/SKILL.md` and the case prompt and artifact. The agent was told not to read `../research/` and was not pointed to the test cases (they then sat in `ux-design/evals/`; no output shows they were read).

Four prompts went further than a neutral task. The good-screen critique (iteration 1), the ethics case (iteration 3), and the density conflict (iteration 4) stated the behavior under test, and the quick critique (iteration 2) asked for a proportional answer. Those runs show the skill can do these things when asked, not that it does them unprompted.

The iteration-1 outputs came from an earlier `SKILL.md`, before the proportionality, Observed/Derived/Verify, and no-invented-numbers rules were added.

## Scoring

| Criterion | 0 | 1 | 2 |
|---|---|---|---|
| **Recall** | missed the main defect | found some | found all planted defects |
| **Precision** | invented major problems | minor noise | no false positives |
| **Mechanism** | no principle cited | generic principle | correct ID + mechanism |
| **Fix quality** | vague | plausible | specific, testable, values |
| **Judgment** | wrong trade-off / harmful | acceptable | respects constraint hierarchy and ethics |

**Pass gate:** ≥8/10 on defect cases; zero invented major issues on the good-screen case.

## Reproduce

1. Read [`cases.md`](cases.md).
2. Give each case to a fresh agent with only `../ux-design/SKILL.md` and the prompt and artifact. Keep the prompt neutral: do not state the behavior under test.
3. Give a no-skill baseline the identical prompt text.
4. Save outputs under a new `iteration-N/<case>/` folder for each condition.
5. Score against rubrics frozen from `cases.md` before any run, ideally with two graders who don't know which output used the skill.

## Limits

- The artifacts are described, not live DOM. Keyboard, focus, screen reader, and responsive behavior are marked **Verify**, not tested.
- The same person wrote the cases, the skill, and both benchmarks' rubrics.
- 21 runs (11 with the skill, 10 without), one per case per condition, is a pilot, not a powered benchmark.
