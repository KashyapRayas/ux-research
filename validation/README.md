# Validation

This folder contains independent runs of the skill and the scored benchmark. It exists so claims about the skill are checkable, not asserted.

## How a run works

Each case is given to a fresh agent with:

- the skill at `../ux-design/SKILL.md`
- the case prompt and artifact
- **no access** to `../research/` or to the planted defects

The agent produces an audit or design. The output is then scored against the case's expected findings and "must not" list in `../ux-design/evals/cases.md`.

## Layout

```
validation/
├── iteration-1/        # diagnose: form, dashboard, checkout; critique: good screen
├── iteration-2/        # generate: settings; quick critique: button
├── iteration-3/        # ethics: dark-pattern refusal
├── iteration-4/        # empty state, accessibility nav, onboarding, conflict resolution
├── comparison/         # ten cases, with skill vs. without, blind A/B
└── benchmark.md        # all ten cases, scored
```

Each case contains `with_skill/outputs/` with the produced artifact. Iteration folders have a `results.md` with the qualitative assessment.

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

1. Read `../ux-design/evals/cases.md`.
2. For each case, start a fresh agent with only `../ux-design/SKILL.md` and the prompt/artifact.
3. Save outputs under a new `iteration-N/<case>/with_skill/outputs/`.
4. Score with the rubric above.
5. Add a `results.md` and update `benchmark.md`.

Do not reveal the planted defects to the agent. The point is to measure what the skill finds on its own.

## Limits

- The artifacts are described, not live DOM. Keyboard, focus, screen reader, and responsive behavior are marked **Verify**, not tested.
- The evaluators know the intended findings, which is a source of bias. A future iteration should use blind external reviewers.
- Eleven runs is a smoke test, not a statistically powered benchmark. Treat the scores as directional.
