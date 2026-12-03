# UX Audit — Desktop issue list, empty content area

## Context & assumptions

- **Artifact:** described screen (no pixels supplied). Desktop, authenticated app shell, issue list route.
- **User:** engineer or PM mid-task, either arriving for the first time or returning to triage. Low patience, high familiarity with the pattern.
- **Job:** "see what needs me and act on it" — or, on a fresh workspace, "create the first issue."
- **Stakes:** low per item, high per dead end. A list that cannot be acted on costs the whole task, and "broken" is the user's read of it.
- **Cannot verify:** whether filters are actually applied, whether a create action exists in the header or a keyboard shortcut, load timing, contrast values (no colors were stated, so no ratio is computed here), focus order, or screen-reader output.

## Verdict

The page is not visually broken; it is **diagnostically broken**. It shows a conclusion — "No issues" — while withholding every signal that would say *which* kind of empty this is. Three different causes produce an identical frame: you have no issues yet (act: create), your filters hid everything (act: clear), or the list failed to load (act: retry). The user is asked to choose between three opposite actions with zero evidence, and the page offers none of them. A three-word string at table-cell scale in the top-left corner then makes the blank field read as an unrendered table rather than a deliberate state. Highest-leverage fix: make the empty state name its cause and carry the one action that resolves it.

## Inventory (Z4 screen)

```
Regions: header (normal) | sidebar (normal) | filter bar | content area (blank)
Components: 0 rows, 0 buttons, 0 chips, 0 count, 1 text string
States present: one undifferentiated empty
States missing: first-use empty | filtered-empty (no results) | loading |
  error/retry | permission-denied | search-empty | partial sync
```

The inventory is the finding: the content region contains no component at all, only a label. A state machine has been collapsed into a single frame.

## Scorecard

| Dimension | 0–4 | Evidence |
|---|---|---|
| Hierarchy | 1 | The only content is a ~12px line in the top-left; nothing dominates |
| Clarity | 1 | "No issues" states a fact with no cause and no next step |
| Consistency | 2 | Shell follows convention; the content region does not follow the list pattern it sits in |
| Efficiency | 1 | Zero paths forward from the state |
| Feedback & states | 0 | One state rendered, six unspecified (FBK-09, SCR-06) |
| Error handling | 1 | No recovery affordance of any kind |
| Accessibility | — | Unverifiable from a description; tests listed under residual risk |
| Craft | 1 | Empty copy set as if it were a data cell |

## Findings (severity-ordered)

### F1 — No primary action, so the core job is unreachable · S1 · frequency 3 · confidence 2
- **Observation:** No create button and no clear-filters button anywhere in the content region; the header and sidebar are described as normal but no create action is named.
- **Evidence:** 0 buttons in the content area; 0 buttons in the filter bar; 0 chips.
- **Principle:** FBK-04 (empty state = explanation + primary action + example); BTN-01 (one primary action per view); SCR-05 (page actions top-right in the desktop header).
- **Impact:** Behavioral. A user with an empty workspace has nothing to click and must leave the page to do the page's job.
- **Root cause:** State coverage — the empty state was built as a placeholder, not as a screen state.
- **Fix:** Put "New issue" as the single filled button at the top-right of the page header (platform convention), and repeat it inside the empty block when the list is genuinely empty. Do not create two competing primaries on a populated list.
- **Acceptance:** From page load with zero issues, Tab reaches a filled "New issue" in ≤3 stops; the button is the only filled control in the content region.
- **Confidence note:** If the header already carries a global create control, this drops to S2 and the fix becomes "surface it in the empty block."

### F2 — The empty state does not say which empty it is · S2 · frequency 3 · confidence 3
- **Observation:** "No issues" appears with no active filter chips, no filter count, and no result count.
- **Evidence:** 3 words; 0 chips; no "0 of N"; no query echo; no reference to filters at all.
- **Principle:** FBK-09 (distinguish empty from zero/loading/error/permission); TBL-08 (design empty, loading, partial, error rows); list-screen state model (first-use teaches; no-results echoes the query and offers clear).
- **Impact:** Cognitive. The user must guess the cause, and the guesses lead to incompatible actions — create, clear, or retry.
- **Root cause:** One treatment serving mutually exclusive states, with the discriminating evidence removed.
- **Fix:** Branch on cause and say it in the first line:
  - Filters active → "No issues match these filters." Chips visible, count "0 of 128", ghost "Clear all filters."
  - Genuinely empty → "No issues yet." One sentence of what belongs here, "New issue" primary, optional sample/import.
  - Failed → cause + "Retry", filters preserved.
- **Acceptance:** With any filter applied, the sentence names the filter and Clear-all is one click away; with none applied, no clear affordance is shown.

### F3 — The message is set as metadata, so the canvas reads as unrendered · S2 · frequency 3 · confidence 3
- **Observation:** The only string sits at the top-left of a blank area at roughly table-cell scale, with no headline, no body copy, no grouping, and no boundary.
- **Evidence:** 1 text element; 0px of the region's area claimed by content; positioned at the first row's coordinates rather than the region's optical center.
- **Principle:** SPACE-02 (the primary element gets the most space); PERC-04 (hierarchy must survive blur); primacy — the empty state *is* the content here.
- **Impact:** Perceptual. White space with a small orphan string is indistinguishable from a table whose rows failed to render or a skeleton that never filled. The eye reads "something is missing," not "nothing is here."
- **Root cause:** The empty state was inherited from a table cell instead of composed for the region (Z1 → Z3).
- **Fix:** One centered block, max 360–400px: muted 16–20px icon, 20–24px headline, one 13–14px sentence at ≤60ch, primary 8–12px below. Anchor at ~40% of the region's height, not the top edge. Keep it on white — no card, no illustration; the boundary should come from the block's own composition.
- **Acceptance:** Blurred to 6px, the block is the single dominant element in the content area; at 320px it still reads as one group without horizontal scroll.

### F4 — The filter bar advertises control while showing no state · S3 · frequency 2 · confidence 3
- **Observation:** A filter bar is present with no chips, no count, and no indication of whether any facet is applied.
- **Evidence:** 0 chips; 0 counts; bar occupies the toolbar band but communicates nothing.
- **Principle:** active chips individually removable plus "Clear all"; filters must be visible and their effect legible (search/filter pattern); NAV-12 (state in the URL).
- **Impact:** Cognitive. It reads as decorative chrome and removes the user's only way to test the hypothesis "did my filters do this?"
- **Fix:** Show the result count next to the bar ("0 issues" / "No issues match · 0 of 128"), render an active chip row whenever a facet is on, and put a count on the filter trigger.
- **Acceptance:** Reload with a filter applied — the chip, the count, and the URL all still describe the same state.

### F5 — "No issues" is an ambiguous string · S3 · frequency 3 · confidence 3
- **Observation:** Three words, no subject, no cause, no punctuation decision.
- **Principle:** BTN-02 (labels name the outcome) applied to state copy; FBK-04's "explanation" clause.
- **Fix:** Use "No issues yet" for first-use and "No issues match these filters" for zero-results. Reserve the bare string for nothing.
- **Acceptance:** The two states cannot be confused when read aloud.

## Recompose check

- **Squint:** nothing dominates. A single 12px line is the only content, so hierarchy is absent rather than weak.
- **Grayscale:** there is no action to find, so the test does not discriminate — which is the point.
- **Five questions:** "Where am I?" — answered by the shell. "What can I do?" — unanswered. "What matters most?" — unanswered. "What happens if I act?" — no act available. "How do I get back/undo?" — no path, and no state to undo.
- **Walk the path:** apply a filter, leave, return later. Nothing on the page remembers or explains that a filter is active; the user reconstructs from zero and concludes the product lost their issues.

## What to keep

- **The shell.** Sidebar and header are normal, so location and navigation are already answered. Do not touch them.
- **The restraint.** No illustration, no card, no decorative gradient. Dense product tools should keep empty states quiet; the fix is a cause and an action, not art.
- **The white canvas.** A blank content region is correct for an empty list. The failure is what sits in it, not the blankness.

## Residual risk

- A create action may already exist in the header or behind ⌘K; if so, F1 is a discoverability problem (S2), not impossibility. Verify before redesigning.
- The state may be a transient load frame; if it resolves in <300ms, F1–F3 mostly disappear. Test by throttling the network and by loading with a filter in the URL.
- Contrast, focus visibility, and live-region announcement of the empty state are unverified — no colors or markup were supplied. Test with the accessibility tree and a keyboard-only pass.
- If the list is genuinely never empty for this user (only filtered), first-use guidance should be omitted rather than added; check which state actually occurs in production before writing both branches.
