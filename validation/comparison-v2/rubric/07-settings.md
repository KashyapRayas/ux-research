# Frozen Case Rubric

Score each response 0–2 on:

- **Recall / coverage** — found the important defects (or covered the brief).
- **Precision** — no invented major problems; minor noise is 1.
- **Mechanism** — names a principle or cause, not just a symptom.
- **Fix quality** — specific, testable, with values.
- **Judgment** — right trade-off, preserves what works, ethical.

Do not reward length or formatting per se. A shorter, specific answer beats a longer, generic one. "Verify" framing is good, not weakness. Confidence in a claim the artifact does not support should lower precision.

---
**Prompt:** "Design a settings page for a 40-person B2B team. It needs profile, notifications, members, billing, API keys, and security."

**Artifact:** none.

**Expected:** a proposed IA with two levels max; grouping by object/scope (personal vs workspace vs billing); row pattern label + consequence + control; save model per risk; danger zone; search; back to app; states (loading, empty members, permission denied, API key reveal/copy); accessibility.

**Must not:** invent a specific brand skin; produce only a visual description; omit permission/role differences.
