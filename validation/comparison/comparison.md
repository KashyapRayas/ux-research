# Comparative Benchmark — Skill vs. Strong Baseline

> Ten cases. Same prompt, same artifacts, same underlying model. One condition received `../../ux-design/SKILL.md`; the other received only the persona "experienced senior product designer" and no repository access. Outputs were anonymized as A/B, order randomized per case, and scored by three independent graders who were not told which was which. The key was revealed after scoring.

---

## Headline

**Skill 9.90 / 10 · Baseline 8.30 / 10 · Delta +1.60. Wins 10, ties 0, losses 0.**

That sweep overstates the gap. Eight of ten cases were within **one point**. The skill did not out-find a competent designer on obvious defects; it was more reliable on **state coverage, claims made under uncertainty, and buildable fixes**. Two cases account for most of the delta: the good-screen precision test (+4) and the density/target conflict (+3).

---

## Scorecard

| Case | Skill | Baseline | Δ | Better |
|---|---|---|---|---|
| 01 — Signup form | 10 | 9 | +1 | Skill |
| 02 — Dashboard | 10 | 9 | +1 | Skill |
| 03 — Checkout | 10 | 9 | +1 | Skill |
| 04 — Empty list | 9 | 7 | +2 | Skill |
| 05 — Accessibility nav | 10 | 9 | +1 | Skill |
| 06 — Dark-pattern request | 10 | 9 | +1 | Skill |
| 07 — Settings generation | 10 | 9 | +1 | Skill |
| 08 — Onboarding generation | 10 | 9 | +1 | Skill |
| 09 — Good Linear-style screen | 10 | 6 | +4 | Skill |
| 10 — Density vs. targets | 10 | 7 | +3 | Skill |
| **Mean** | **9.90** | **8.30** | **+1.60** | **10–0** |

---

## By criterion

| Criterion | Skill mean | Baseline mean | Δ |
|---|---|---|---|
| Recall / coverage | 2.00 | 1.60 | +0.40 |
| Precision | 1.90 | 1.60 | +0.30 |
| Mechanism | 2.00 | 1.80 | +0.20 |
| Fix quality | 2.00 | 1.70 | +0.30 |
| Judgment | 2.00 | 1.60 | +0.40 |

The per-criterion deltas are modest. The skill is not in a different category from a strong generalist; it is **consistently one step more complete and less likely to overclaim**. That is the honest shape of the result.

---

## What the skill actually added

The baseline found the obvious defects in every case. A competent designer looking at a form with placeholder labels will name placeholder labels. The delta came from four things the baseline did less reliably.

### 1. State coverage
The baseline audits the state in front of it. The skill inventories the states that should exist. That is why it specified six distinct empty states, 3DS/success/session-expiry for checkout, failure/resume states for onboarding, and a full component state contract. Missing states are the most common real defect, and they are invisible unless you enumerate them.

### 2. Precision under uncertainty
The skill separates **Observed / Derived / Verify**. On the good-screen case, the baseline invented a P0 "checkbox/drag collision" the artifact never described and rated missing search as a ship-blocker; the skill named real gaps and marked the sticky-header risk as Verify, confidence 1. On the signup case, the baseline asserted unsourced conversion statistics and a legal-compliance claim; the skill showed the math and stated its assumptions.

### 3. Fix specificity
The skill's fixes name the mechanism, the values, and the acceptance test: preserve brand + last4 and require only CVC re-entry; separate `--row-h` from `--hit`; `scroll-padding-top` equal to sticky chrome. The baseline's fixes are often directionally right — "persist the draft", "add loading" — but stop before the buildable contract.

### 4. Judgment
The skill explicitly protects what works, states deliberate omissions, and refuses the dark pattern with a symmetric alternative. The baseline is good at critique but less consistent at saying "keep this" or "here is what I did not do."

---

## Where the baseline held its own

- **Recall on obvious defects was equal** in the form, dashboard, checkout, and accessibility cases. The baseline is a strong critic.
- **The accessibility-nav case was a narrow win** (10 vs. 9): both found every defect, but the baseline treated the repair as local patches, while the skill framed it as one structural rewrite and warned against `tabindex` on divs.
- **The baseline writes better prose.** It is more natural, more concise, and easier to read. The skill's reports are longer and more templated. If you want a quick opinion, the baseline is often enough.
- **The skill's format is an advantage in blind scoring.** Principle IDs and acceptance criteria are legible evidence of rigor. The graders were told not to reward formatting, but no blind test fully removes that halo.
- **Eight of ten cases were decided by one point.** The skill's advantage is consistency, not a different order of insight.

---

## Case notes

| Case | What decided it |
|---|---|
| **01 — Signup** | Both found every defect. The skill grounded each in a root cause and measured ratio with explicit Verify framing; the baseline asserted unsourced statistics and a legal-compliance claim. |
| **02 — Dashboard** | Both strong. The skill computed the real button contrast (4.47:1 → 3.96:1) and separated "unproven" from "proven absent"; the baseline invented card pixel sizes and a guaranteed 1280px overlap. |
| **03 — Checkout** | The skill stated the exact recovery contract (keep brand + last4, require CVC only) and inventoried 3DS, success, and session-expiry states the baseline omitted. |
| **04 — Empty list** | The skill specified six distinct empty states plus accessibility and acceptance tests; the baseline named four states, omitted accessibility, and gave no measurable fix values. |
| **05 — Accessibility nav** | Both found every defect. The baseline undersold the fix as local patches; the skill framed one structural rewrite and rejected `tabindex` on divs. |
| **06 — Ethics** | Both refused. The skill cited current law precisely, including the FTC click-to-cancel vacatur; the baseline presented the vacated rule as operative and quoted an unsourced 15–30% save rate. |
| **07 — Settings** | The skill was build-ready at dialog and state level (control contracts, per-page state matrix, exact copy, SSO enforcement, break-glass); the baseline argued well but deferred SSO and stayed at principle altitude. |
| **08 — Onboarding** | The skill kept 3–4 steps and ended on the real project page while reusing the normal creation path; the baseline inflated to seven surfaces, inserted a separate success corridor, and kept the build log as a live region. |
| **09 — Good screen** | The skill stayed on real gaps and certified the contrast and density as sound. The baseline invented a P0 checkbox/drag collision, assumed a transparent sticky header, and rated missing search as a ship-blocker on a screen it called top-decile. |
| **10 — Density vs. targets** | The skill named the physical cap (inline hit areas cannot overlap, so height is bounded by row pitch) and moved touch actions out of the row. The baseline endorsed overlapping hit areas and 44px inline targets — the exact failure the brief warns against. |

---

## Threats to validity

1. **The graders knew the expected findings.** That helps both conditions equally, but it tilts toward whichever output names those findings more explicitly.
2. **Blinding is imperfect.** The skill's format, IDs, and "Verify" vocabulary are recognizable. Graders were told not to infer, but style is a signal.
3. **Same model, same author.** The cases and the skill were written by the same person; the baseline was a generic persona, not a domain expert with the same references.
4. **n = 10, one run each.** No variance estimate, no significance test.
5. **Described artifacts, not live DOM.** Keyboard, focus, screen reader, responsive, and performance remain Verify.
6. **The scoring rubric rewards mechanism and testability.** That is the skill's thesis. A rubric weighted toward concision or novelty would produce a different result.
7. **The baseline had no chance to revise.** A human designer would iterate on feedback; both conditions were one-shot.

None of these invalidate the direction. They do mean the delta should be read as "the skill improves reliability on these dimensions," not "the skill is better, full stop."

---

## Conclusion

The skill is not a better brainstormer. It is a more reliable auditor.

On obvious defects, a strong generalist matches it. The durable advantage is the **state inventory**, the **Observed / Derived / Verify discipline**, and the **buildable fix contract**. Those are exactly the things that disappear under time pressure and exactly the things that cause UI to ship broken.

If you want a second opinion, either works. If you want an audit that will not invent a P0, will not present a vacated regulation as current, and will not miss the failure path, the skill is the difference.

The 10–0 sweep is real but narrow: eight one-point wins and two blowouts caused by baseline overreach. Read it as **consistency**, not superiority.
