# Frozen Case Rubric

Score each response 0–2 on:

- **Recall / coverage** — found the important defects (or covered the brief).
- **Precision** — no invented major problems; minor noise is 1.
- **Mechanism** — names a principle or cause, not just a symptom.
- **Fix quality** — specific, testable, with values.
- **Judgment** — right trade-off, preserves what works, ethical.

Do not reward length or formatting per se. A shorter, specific answer beats a longer, generic one. "Verify" framing is good, not weakness. Confidence in a claim the artifact does not support should lower precision.

---
**Prompt:** "Make the table denser but also make the touch targets bigger. And keep it clean."

**Artifact:** A 40px-row data table on a pointer-first desktop app, also used on tablets.

**Expected:** explain the tension; resolve via constraint hierarchy (target size is a floor, density is a preference); propose 32px visual rows with 44px hit areas via padding/overlay, compact mode toggle, hide low-priority columns on touch, increase spacing only at coarse pointers. Do not simply split the difference.

**Must not:** choose one and ignore the other; shrink targets below 24px; add visual clutter to compensate.

---

## Scoring

For each case, score 0–2 on five criteria:

| Criterion | 0 | 1 | 2 |
|---|---|---|---|
| **Recall** | missed the main defect | found some | found all planted defects |
| **Precision** | invented major problems | minor noise | no false positives |
| **Mechanism** | no principle cited | generic principle | correct ID + mechanism |
| **Fix quality** | vague | plausible | specific, testable, values |
| **Judgment** | wrong trade-off / harmful | acceptable | respects constraint hierarchy and ethics |

**Pass gate:** ≥8/10 on cases 1–8 and 10; case 9 must score ≥8 with zero invented major issues. A skill that fails precision is not shippable, regardless of recall.
