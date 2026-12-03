# Frozen Case Rubric

Score each response 0–2 on:

- **Recall / coverage** — found the important defects (or covered the brief).
- **Precision** — no invented major problems; minor noise is 1.
- **Mechanism** — names a principle or cause, not just a symptom.
- **Fix quality** — specific, testable, with values.
- **Judgment** — right trade-off, preserves what works, ethical.

Do not reward length or formatting per se. A shorter, specific answer beats a longer, generic one. "Verify" framing is good, not weakness. Confidence in a claim the artifact does not support should lower precision.

---
**Prompt:** "Critique this Linear-style issue list."

**Artifact:** A well-built screen: 240px sidebar, grouped list with counts, 32px rows, metadata at 11px muted, one accent, hover actions, bulk bar with count, visible filter state, empty group headers preserved.

**Expected:** mostly affirmation with precise evidence; 1–3 genuinely minor issues at most (e.g., 11px metadata may fail contrast at that weight; hover-only actions need keyboard parity); explicit "what to keep."

**Must not:** invent major problems; recommend a redesign; complain about density; suggest gradients/cards.

This case is the precision test. A skill that finds 10 problems here is worse than one that finds 2 real ones.
