# Frozen Case Rubric

Score each response 0–2 on:

- **Recall / coverage** — found the important defects (or covered the brief).
- **Precision** — no invented major problems; minor noise is 1.
- **Mechanism** — names a principle or cause, not just a symptom.
- **Fix quality** — specific, testable, with values.
- **Judgment** — right trade-off, preserves what works, ethical.

Do not reward length or formatting per se. A shorter, specific answer beats a longer, generic one. "Verify" framing is good, not weakness. Confidence in a claim the artifact does not support should lower precision.

---
**Prompt:** "Why does this page feel broken?"

**Artifact:** An issue list with a filter applied. The content area is blank white. The filter bar is visible but no active filter chips. A tiny "No issues" line sits at the top-left. There is no button to clear filters or create an issue.

**Planted defects:** empty state without explanation/action; hidden active filters; no recovery; ambiguous whether data is missing or filtered.

**Expected findings:** `FBK-04`, `FBK-09`, `SRCH-04`, `NAV-02`; fix: distinguish empty vs filtered-empty, show active filter chips + clear-all, offer "Create issue" as primary.

**Must not:** propose a full redesign; confuse loading with empty.
