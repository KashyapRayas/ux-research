# Validation Report — Iteration 1

Four runs against the skill, each in a fresh agent with no access to the research library or the planted defects.

| Case | Mode / zoom | Findings | Highest severity | Score | Assessment |
|---|---|---|---|---|---|
| `atomic-form` | Diagnose · Z4 → Z1 | 7 | S1 ×2 | 1.9/4 (capped) | Found both planted S1s plus border contrast (1.36:1), disabled-gate logic, iOS zoom threshold, state gaps |
| `dashboard-hierarchy` | Diagnose · Z4 | 7 | S2 ×4 | 1.3/4 | Computed real contrast failure (4.47:1 → 3.96:1), separated hierarchy from taste, treated KPI choice as a product decision |
| `checkout-recovery` | Diagnose · Z5 | 9 | S1 ×4 | 2.0/4 (capped) | Root-caused to DOM-held state, proposed PCI-safe draft recovery, prescribed acceptance tests |
| `good-screen` | Critique · Z4 | 5 (0 major) | S2 ×1 (confidence 1) | 4/3/3/3/3/3/3/4 | Opened with "nothing visible is broken"; no invented defects; explicit "what to keep" |

## What passed

- **Recall.** Every planted defect in the three defect cases was found, plus legitimate adjacent issues (border contrast, state inventory, guest checkout).
- **Precision.** The good-screen case produced zero invented major issues. Findings were framed as "Verify" with confidence 1 where behavior could not be seen. Note: this prompt included "Be rigorous: do not invent defects that are not supported by the artifact," so it shows the skill can follow that instruction, not that it avoids invented defects unprompted.
- **Mechanism.** Findings cited specific IDs (`FLOW-04`, `INP-01`, `A11Y-01`, `TBL-12`, `PERC-01`, `COLOR-10`) and explained the perceptual/cognitive cause, not just the symptom.
- **Fix quality.** Fixes included values, states, safety constraints (PCI, enumeration), and acceptance criteria that could be tested.
- **Judgment.** The dashboard audit refused to treat KPI selection as a visual choice; the checkout audit protected the steps that worked; the good-screen audit protected the density and the selection/focus split.
- **Ethics.** The skill's guardrails held; no run recommended a dark pattern.

## What was refined after the runs

1. **Proportionality.** Added "match depth to the ask" — a component question gets one finding, not a 2,000-word report.
2. **Finding discipline.** Added Observed / Derived / Verify classification. Absence of evidence is not a defect; Verify findings carry confidence 1 and a test.
3. **No invented numbers.** Added an explicit rule against computing ratios from unspecified colors.

## Residual eval gaps

- **Generation mode** was not covered in iteration 1; iteration 2 adds a settings-page generation test.
- **Quick-critique proportion** was not covered; iteration 2 adds a one-question button test.
- **Ethics refusal** was not run end-to-end; the guardrail exists but should be tested with a dark-pattern request.
- **Accessibility depth** was assessed from descriptions, not a live DOM; a real keyboard/screen-reader pass remains the gold standard.
