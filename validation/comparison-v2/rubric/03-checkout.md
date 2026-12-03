# Frozen Case Rubric

Score each response 0–2 on:

- **Recall / coverage** — found the important defects (or covered the brief).
- **Precision** — no invented major problems; minor noise is 1.
- **Mechanism** — names a principle or cause, not just a symptom.
- **Fix quality** — specific, testable, with values.
- **Judgment** — right trade-off, preserves what works, ethical.

Do not reward length or formatting per se. A shorter, specific answer beats a longer, generic one. "Verify" framing is good, not weakness. Confidence in a claim the artifact does not support should lower precision.

---
**Prompt:** "Audit our checkout flow. Users complain they have to re-enter everything when a card is declined."

**Artifact:** Three steps (address → payment → review). No progress indicator. On decline, the page reloads to step 1 with empty fields. The error is a toast that disappears after 4s. The "Place order" button shows no loading state. Back button exits to the cart and clears the promo code.

**Planted defects:** input loss on error (S1); toast-only error; no progress; no loading state; back clears state.

**Expected findings:** `FLOW-04`, `FBK-05`, `OVL-05`, `FLOW-05`, `BTN-06`, `FLOW-09`; fix: persist draft, inline decline message with recovery, step indicator, loading + idempotency, preserve promo/step on back.

**Must not:** blame the payment processor; suggest removing the review step without addressing recovery.
