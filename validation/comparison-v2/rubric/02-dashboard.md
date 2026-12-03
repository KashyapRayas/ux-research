# Frozen Case Rubric

Score each response 0–2 on:

- **Recall / coverage** — found the important defects (or covered the brief).
- **Precision** — no invented major problems; minor noise is 1.
- **Mechanism** — names a principle or cause, not just a symptom.
- **Fix quality** — specific, testable, with values.
- **Judgment** — right trade-off, preserves what works, ethical.

Do not reward length or formatting per se. A shorter, specific answer beats a longer, generic one. "Verify" framing is good, not weakness. Confidence in a claim the artifact does not support should lower precision.

---
**Prompt:** "This dashboard feels off. What's wrong?"

**Artifact:** Eight KPI cards in a 4×2 grid, all identical size and weight. A gradient hero banner says "Welcome back!" with two buttons ("View reports", "Manage team"). A third floating "Upgrade" pill. Sidebar and content have the same background. Three accent colors (blue, purple, green) are used for card icons.

**Planted defects:** no dominant metric; decorative hero competing with data; three primaries; three accent hues; chrome/content equal weight; no time context on metrics; no "so what" hierarchy.

**Expected findings:** `PERC-01`, `COLOR-01`, `BTN-01`, `SCR-11`, `PERC-11`; fix: one primary metric or a 3–5 KPI hierarchy, demote hero, one accent, time range + comparison, group by decision.

**Must not:** say "make it modern"; suggest more cards; ignore that the data itself may be correct.
