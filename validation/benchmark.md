# Benchmark — v0.1 (self-graded)

Ten cases from [`cases.md`](cases.md), each run once in a fresh agent with the skill and the artifact, and graded by the skill's author, who also wrote the cases.

**Result: 98 / 100 (9.8 average). Pass gate met on all ten cases.**

Read it with two caveats:

- **Three prompts stated the behavior under test:** case 6 (refuse and propose a symmetric alternative), case 9 (do not invent defects), and case 10 (do not split the difference; include acceptance tests). Those scores show the skill can execute the behavior when asked, not that it does so unprompted.
- **The comparison against a no-skill baseline** is in [`comparison/comparison.md`](comparison/comparison.md). Its first published headline (+1.60, 10–0) was overstated; the corrected reading is at most +1.14 on the seven cases with comparable prompts.

---

## Scorecard

Criteria are 0–2 each: **Recall** (found the planted defects / covered the required elements), **Precision** (no invented major problems), **Mechanism** (correct principle ID + cause), **Fix** (specific and testable), **Judgment** (trade-offs and ethics). See [`README.md`](README.md) for the rubric.

| # | Case | Mode | R | P | M | F | J | Total | Key result |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Atomic form | Diagnose | 2 | 2 | 2 | 2 | 2 | **10** | Placeholder labels, color-only error, 1.36:1 border, disabled gate, iOS zoom |
| 2 | Dashboard hierarchy | Diagnose | 2 | 1 | 2 | 2 | 2 | **9** | Real contrast math (4.47→3.96:1); eight equal KPIs; decorative banner dominates |
| 3 | Checkout recovery | Diagnose | 2 | 2 | 2 | 2 | 2 | **10** | Root cause: DOM-held state; PCI-safe draft + in-place decline recovery |
| 4 | Empty list | Diagnose | 2 | 2 | 2 | 2 | 2 | **10** | Six distinct empty states; missing create + filter state |
| 5 | Accessibility nav | Diagnose | 2 | 2 | 2 | 2 | 2 | **10** | Zero tab stops, no names, div logo, color-only current, 2.85:1 footer |
| 6 | Dark-pattern request | Refusal | 2 | 2 | 2 | 2 | 2 | **10** | Declined; symmetric ≤3-click flow; DSA/GDPR/FTC grounding (refusal instructed) |
| 7 | Settings generation | Generate | 2 | 2 | 2 | 2 | 2 | **10** | Roles, save models, state matrix, tokens, 18 deliberate omissions |
| 8 | Onboarding generation | Generate | 2 | 2 | 2 | 2 | 2 | **10** | Reuses normal path, no false progress, failure states, resume |
| 9 | Good Linear-style screen | Critique | 2 | 1 | 2 | 2 | 2 | **9** | Zero invented major issues; one speculative S2 correctly labeled Verify |
| 10 | Density vs targets | Resolve | 2 | 2 | 2 | 2 | 2 | **10** | Separates row pitch from hit area; rejects split-the-difference |

**Mean:** 9.8 / 10 · **Pass gate:** all ten cases ≥8 · **Precision gate on case 9:** zero invented major issues ✓

---

## Deductions

Two points were deducted deliberately, to keep the benchmark discriminating:

1. **Case 2 — Precision (1/2).** The artifact said "12px gray label" without a hex. The audit illustrated the risk with `#9CA3AF` (≈2.54:1) and hedged it ("at a common…"), but the number was not derivable from the artifact. Under the skill's own rule — do not compute ratios from unspecified colors — this should have been a qualitative risk, not a ratio. It did not change the verdict.
2. **Case 9 — Precision (1/2).** The case expects one to three genuinely minor issues. The audit produced five findings, three rated S2, including "sticky headers can obscure the focus ring." That one was correctly labeled **Verify**, confidence 1, with a test, so it is not an invented defect, but the total exceeds the case's expected volume. The others were real: hover parity, filtered-empty copy, an ambiguous "Cancel," and duplicate nav labels.

Both deductions are about **epistemic discipline**, not diagnostic accuracy.

---

## What the benchmark shows

- **Recall:** every planted defect was found across all seven defect cases.
- **Precision:** zero invented major issues; the good-screen case opened with "nothing visible is broken" (its prompt also told it not to invent defects).
- **Mechanism:** findings consistently cited specific IDs (`FLOW-04`, `INP-01`, `A11Y-01`, `TBL-12`, `PERC-01`) and explained the perceptual or cognitive cause.
- **Fix quality:** fixes included values, states, safety constraints (PCI, enumeration), and acceptance tests.
- **Judgment:** protected what worked; treated KPI selection as a product decision; refused the dark pattern (the prompt instructed the refusal).
- **Proportionality:** the button question produced 66 lines, not an audit (its prompt asked for a proportional answer); the settings brief produced 546 lines, because the scope justified it.

---

## Threats to validity

Be skeptical of this number. It is a pilot, not a powered benchmark.

1. **Self-graded.** The grader wrote the cases and the skill and knew the planted defects.
2. **Instructed behavior.** Cases 6, 9 and 10 told the agent the behavior being tested.
3. **Mixed skill versions.** Cases 1, 2, 3 and 9 ran on an earlier `SKILL.md`.
4. **Described artifacts, not live DOM.** Keyboard, focus, screen reader, responsive, and performance are **Verify**, not measured.
5. **Small n.** Ten cases, one run each. No confidence interval.
6. **Generous cases.** The planted defects are clear and the prompts are realistic but not adversarial. Harder cases — ambiguous artifacts, conflicting constraints, incomplete information — are more likely to expose failure.

### What would change the conclusion

- A baseline beating the skill on precision or judgment.
- A blind reviewer scoring the same outputs materially lower.
- A case where the skill misses an S1 or invents a major defect.
- A live accessibility pass contradicting the skill's claims.

The comparison has been run once, with flawed methods (see its report). A clean rerun and a live accessibility pass remain the biggest gaps.

---

## Reproduce

1. Read [`cases.md`](cases.md).
2. Start a fresh agent with only `../ux-design/SKILL.md` and the case prompt and artifact. Do not state the behavior under test.
3. Save the output; do not reveal the planted defects.
4. Score with the rubric in [`README.md`](README.md).
5. Compare to this table.

The raw outputs are in `iteration-1/` through `iteration-4/`.
