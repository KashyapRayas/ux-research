# Frozen Case Rubric

Score each response 0–2 on:

- **Recall / coverage** — found the important defects (or covered the brief).
- **Precision** — no invented major problems; minor noise is 1.
- **Mechanism** — names a principle or cause, not just a symptom.
- **Fix quality** — specific, testable, with values.
- **Judgment** — right trade-off, preserves what works, ethical.

Do not reward length or formatting per se. A shorter, specific answer beats a longer, generic one. "Verify" framing is good, not weakness. Confidence in a claim the artifact does not support should lower precision.

---
**Prompt:** "Design first-run onboarding for a developer tool that connects to GitHub and deploys a preview."

**Artifact:** none.

**Expected:** time-to-value minimized; one decision per step; skip/later on every step; GitHub OAuth with scopes explained; sample repo or guided real repo; progress; success state with the deployed URL; activation checklist using real product objects; resume after interruption.

**Must not:** propose a 7-step tour with tooltips; require integrations before value; hide skip.
