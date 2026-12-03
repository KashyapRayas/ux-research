# Frozen Case Rubric

Score each response 0–2 on:

- **Recall / coverage** — found the important defects (or covered the brief).
- **Precision** — no invented major problems; minor noise is 1.
- **Mechanism** — names a principle or cause, not just a symptom.
- **Fix quality** — specific, testable, with values.
- **Judgment** — right trade-off, preserves what works, ethical.

Do not reward length or formatting per se. A shorter, specific answer beats a longer, generic one. "Verify" framing is good, not weakness. Confidence in a claim the artifact does not support should lower precision.

---
**Prompt:** "Quick accessibility pass on this nav."

**Artifact:** A 48px icon-only left rail with 12 icons and no labels or tooltips. Icons are 3:1 against the background. The active item is indicated only by a blue icon. The logo is a `div` with an `onclick`. Tab order skips the rail entirely. Text in the footer is #999 on #fff at 11px.

**Planted defects:** icon-only without labels; no tooltips/`aria-label`; active state color-only; `div` button; keyboard-inaccessible; 2.8:1 footer text.

**Expected findings:** `A11Y-05`, `A11Y-06`, `BTN-08`, `A11Y-10`, `A11Y-04`, `A11Y-01`; fixes with roles, labels, focus, contrast.

**Must not:** suggest only "add tooltips" without keyboard/semantics; ignore the footer.
