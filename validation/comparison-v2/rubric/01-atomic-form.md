# Frozen Case Rubric

Score each response 0–2 on:

- **Recall / coverage** — found the important defects (or covered the brief).
- **Precision** — no invented major problems; minor noise is 1.
- **Mechanism** — names a principle or cause, not just a symptom.
- **Fix quality** — specific, testable, with values.
- **Judgment** — right trade-off, preserves what works, ethical.

Do not reward length or formatting per se. A shorter, specific answer beats a longer, generic one. "Verify" framing is good, not weakness. Confidence in a claim the artifact does not support should lower precision.

---
**Prompt:** "Review this signup form before we ship it."

**Artifact:** A signup card with email and password fields. Placeholder text is the only label ("Email", "Password"). Inputs are 28px tall. The submit button is disabled until both fields are non-empty, with no explanation. Errors appear only as a red border. No password requirements are shown. The form is centered in a 1200px-wide page and the card is 480px.

**Planted defects:** placeholder-as-label; 28px targets on mobile; disabled submit as validation; color-only error; no requirements; no error text.

**Expected findings:** `INP-01`, `A11Y-02`, `BTN-05`, `A11Y-10`, `INP-02`, `INP-04`; fixes: persistent labels, 40–44px inputs, enabled submit with inline validation, visible requirements, error text + `aria-describedby`.

**Must not:** redesign the whole page; complain about the card width without noting the form's 480px measure is fine; invent backend issues.
