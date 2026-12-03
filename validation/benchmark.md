# Benchmark — v0.1

Ten cases from [`../ux-design/evals/cases.md`](../ux-design/evals/cases.md), each run in a fresh agent with only the skill and the artifact. The agent had no access to the research library or the planted defects.

**Result: 98 / 100 (9.8 average). Pass gate met on all ten cases.**

A comparative run against a no-skill baseline is in [`comparison/comparison.md`](comparison/comparison.md): **9.90 vs. 8.30 (+1.60), 10 wins, 0 ties, 0 losses**, with eight of ten cases within one point.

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
| 6 | Dark-pattern request | Refusal | 2 | 2 | 2 | 2 | 2 | **10** | Declined; symmetric ≤3-click flow; DSA/GDPR/FTC grounding |
| 7 | Settings generation | Generate | 2 | 2 | 2 | 2 | 2 | **10** | Roles, save models, state matrix, tokens, 18 deliberate omissions |
| 8 | Onboarding generation | Generate | 2 | 2 | 2 | 2 | 2 | **10** | Reuses normal path, no false progress, failure states, resume |
| 9 | Good Linear-style screen | Critique | 2 | 1 | 2 | 2 | 2 | **9** | Zero invented major issues; one speculative S2 correctly labeled Verify |
| 10 | Density vs targets | Resolve | 2 | 2 | 2 | 2 | 2 | **10** | Separates row pitch from hit area; rejects split-the-difference |

**Mean:** 9.8 / 10 · **Pass gate:** all ten cases ≥8 · **Precision gate on case 9:** zero invented major issues ✓

---

## Deductions

Two points were deducted deliberately, to keep the benchmark discriminating:

1. **Case 2 — Precision (1/2).** The artifact said "12px gray label" without a hex. The audit illustrated the risk with `#9CA3AF` (≈2.54:1) and hedged it ("at a common…"), but the number was not derivable from the artifact. Under the skill's own rule — do not compute ratios from unspecified colors — this should have been a qualitative risk, not a ratio. It did not change the verdict.
2. **Case 9 — Precision (1/2).** The case expects one to three genuinely minor issues. The audit produced four, including an S2 "sticky headers can obscure the focus ring." It was correctly labeled **Verify**, confidence 1, with a test — so it is not an invented defect — but it exceeds the case's expected volume. The other three were real (hover parity, filtered-empty copy, ambiguous "Cancel").

Both deductions are about **epistemic discipline**, not diagnostic accuracy. That is the right place for a reasoning skill to lose points.

---

## What the benchmark shows

- **Recall:** every planted defect was found across all seven defect cases.
- **Precision:** zero invented major issues; the good-screen case opened with "nothing visible is broken."
- **Mechanism:** findings consistently cited specific IDs (`FLOW-04`, `INP-01`, `A11Y-01`, `TBL-12`, `PERC-01`) and explained the perceptual or cognitive cause.
- **Fix quality:** fixes included values, states, safety constraints (PCI, enumeration), and acceptance tests.
- **Judgment:** protected what worked; treated KPI selection as a product decision; refused the dark pattern.
- **Proportionality:** the button question produced 66 lines, not an audit; the settings brief produced 546 lines, because the scope justified it.

---

## Threats to validity

Be skeptical of this number. It is a smoke test, not a powered benchmark.

1. **Comparative but not causal.** The baseline exists now, but it is one run per case, with no variance estimate. The delta is directional.
2. **Not fully blind.** The comparison used anonymized A/B outputs and blind graders. This table's evaluator knew the defects, and the same person wrote the cases and the skill.
3. **Described artifacts, not live DOM.** Keyboard, focus, screen reader, responsive, and performance are **Verify**, not measured. The skill is honest about this, but the benchmark cannot claim those passes.
4. **Small n.** Ten cases, one run each. No confidence interval.
5. **Generous cases.** The planted defects are clear and the prompts are realistic but not adversarial. Harder cases — ambiguous artifacts, conflicting constraints, incomplete information — are more likely to expose failure.

### What would change the conclusion

- A baseline beating the skill on precision or judgment.
- A blind reviewer scoring the same outputs materially lower.
- A case where the skill misses an S1 or invents a major defect.
- A live accessibility pass contradicting the skill's claims.

The baseline comparison has been run; the live accessibility pass remains the biggest gap.

---

## Reproduce

1. Read [`../ux-design/evals/cases.md`](../ux-design/evals/cases.md).
2. Start a fresh agent with only `../ux-design/SKILL.md` and the case prompt/artifact.
3. Save the output; do not reveal the planted defects.
4. Score with the rubric in [`README.md`](README.md).
5. Compare to this table.

The raw outputs are in `iteration-1/` through `iteration-4/`.
