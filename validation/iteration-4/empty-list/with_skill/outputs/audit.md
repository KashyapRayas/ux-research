# UX Audit — Desktop issue list, empty content region

## Context & assumptions

**Artifact.** A prose description of one desktop screen (Z4), not a rendered capture or DOM. No pixels, color values, ratios, or live behavior were available. Anything dimensional below is **derived** from the description and labeled as such; nothing here was tested live.

**User.** An engineer, PM, or designer triaging issues on a desktop, pointer plus keyboard, several times a day. They arrive in one of two states of mind: first-run ("where do I start?") or returning ("where did my issues go?").

**Job.** *Triage incoming issues* — see what exists, judge what needs attention, then open or create one.

**Stakes.** Browsing is reversible, but a blank screen with no stated cause is read as data loss or a bug. That costs more trust than the click it saves.

**Constraints.** The shared app shell (sidebar 240–260px, header) is present and described as "normal," so a design system exists. The content region is the only variable.

**Success metric.** From a blank list, a user can state *why* it is empty and take the correct next action in under 5s; a filtered-empty list recovers in one click; a first issue is created in one click.

**Assumption.** "No button to create an issue" means absent from both the page header and the content region. A global shortcut or command-palette action may exist; that is not visible and does not satisfy first-run discoverability (`NAV-07`).

## Inventory

```
Z4 Screen: Issue list — empty content
  Regions: shell (sidebar | header) | filter bar (toolbar) | content (blank white) | no footer
  Components: filter controls (count unknown), 1 text node "No issues",
              0 buttons, 0 chips, 0 result count, 0 rows, 0 pagination
  States present: empty (unqualified)
  States missing: first-use empty · filtered-empty · no-results · loading ·
                  partial · error · permission-denied · offline · zero-vs-unknown count
```

That inventory is itself a finding: the screen ships one state where the list archetype needs nine (`FBK-09`, `SCR-06`).

## Verdict

The shell works — sidebar and header hold orientation, and the restraint is right for a dense product. What breaks is the one region doing the work: a two-word, tiny, top-left string stands in for an entire state system. "No issues" names absence but not cause, offers no action, and is typographically indistinguishable from a debug label. Because no filter chips or counts are shown, the same blank field could mean *no issues exist*, *filters hid them*, *the request failed*, or *you lack permission* — and the user cannot recover from any of those readings. That ambiguity, not the whiteness, is why the page feels broken. The highest-leverage fix is to replace the label with a state-aware empty block: cause-specific copy, a count, one primary action, and one recovery or example path.

## Scorecard

| Dimension | 0–4 | Evidence |
|---|---|---|
| Hierarchy | 1 | No dominant element. One micro-string in a full-bleed white field; squint yields a blank page (`PERC-01`). |
| Clarity | 1 | Cause of emptiness unstated; no count; no next action. |
| Consistency | 2 | Shell matches product conventions; the content region omits the list archetype's count, create action, and chips. |
| Efficiency | 1 | Create and filter-recovery require leaving or guessing; no fast path or visible shortcut. |
| Feedback & states | 1 | One of eight required states present, and mislabeled (`FBK-09`). |
| Error handling | 1 | A failure would render identically to empty; no retry, no cause. |
| Accessibility | 2 | Unverified; a single plain string with no heading, live region, or icon/text redundancy. |
| Craft | 2 | Clean and uncluttered, but the empty block is uncomposed. |

## Findings (severity-ordered)

### F1 — "No issues" is a label, not an empty state · S1 · frequency 3 · confidence 3
- **Kind:** Observed (string, position) + Derived (missing states).
- **Observation:** The only content is the string "No issues," at the top-left of the empty area. There is no cause, no count, no example, and no action inside the empty region.
- **Evidence:** Two words; four zero-row causes (first-use, filtered-empty, error, permission) would render identically; no result count anywhere on screen; no icon; no primary or secondary action in the region.
- **Principle:** `FBK-04` — every empty state = explanation + primary action + example; `FBK-09` — distinct empty/zero/loading/error/permission states; `SCR-06`; `TBL-08`.
- **Impact:** Cognitive (cannot diagnose why the list is empty) and behavioral (no next step except Back).
- **Root cause:** State coverage. One generic string is reused for every zero-row cause; the six states were never enumerated, so the component was built to display absence rather than to explain it.
- **Fix:** Replace the string with a state-aware block. Copy and action by state:

  | State | Headline | Body | Primary |
  |---|---|---|---|
  | First-use | No issues yet | Issues you create or import will appear here. | Create issue |
  | Filtered-empty | No issues match these filters | "Open" · "Assigned to me" — 0 of {total} | Clear filters |
  | Search-empty | No results for "{query}" | Check the spelling or search all projects. | Clear search |
  | Error | Couldn't load issues | The request failed. Your data is safe. | Retry |
  | Permission | You don't have access here | Ask a project admin for access. | Request access |
  | Loading | — | Skeleton rows matching 40px row geometry | — |

  First-use also gets one secondary path (import, sample issue, or "What is an issue?"), because `FBK-04` requires an example.
- **Acceptance:** Each of the six states renders distinct copy and a distinct primary action; a 5-second test on each names the cause correctly; no two states share the same visible string.

### F2 — A tiny corner string makes the empty region read as unrendered · S2 · frequency 3 · confidence 3
- **Kind:** Observed (position) + Derived (proportion, type size).
- **Observation:** The message is described as "tiny" and sits at the top-left of a full-width white region. It is not a block, has no icon or headline, and leaves roughly the whole content area blank.
- **Evidence:** The only element occupies a few dozen pixels at the top-left of a region sized for 40px rows — well under 5% of the area. No dominant element on the screen under a 6–8px blur.
- **Principle:** `PERC-01` — one dominant element per view; `PERC-11` — deliberate figure/ground; `SPACE-02` — the primary thing gets the most space/weight; `TYPE-01` — body ≥14px web.
- **Impact:** Perceptual. Blank white plus a speck is the visual signature of a failed render or a loading flash, so the first hypothesis is "broken" — the reported symptom.
- **Root cause:** Composition. The empty state was styled as metadata (small, muted, cornered) instead of as the region's content.
- **Fix:** One block, max-width 420px, balanced within the list viewport (not the page viewport — the header is above it): optional 32–40px muted icon, 20px/600 headline, 14px/1.5 muted body, 32–36px primary button, 14px secondary link. Left-align text inside the centered block (`TYPE-12`). Spacing 8px icon→headline, 8px headline→body, 16–24px body→action. No bordered card — whitespace is enough (`GEST-06`).
- **Acceptance:** A 6–8px blur shows one coherent block, not a speck; grayscale ranks headline > body > button by weight; at 320px the block wraps without clipping; computed message size is ≥12px (report the value; the target is 14px for body).

### F3 — No persistent primary action; Create issue is absent from the header · S2 · frequency 3 · confidence 3
- **Kind:** Observed (absence).
- **Observation:** No button to create an issue appears in the header or the content region. The screen has zero buttons.
- **Evidence:** Description states no create button; header is otherwise "normal"; inventory counts 0 buttons.
- **Principle:** `BTN-01` — exactly one primary action per view; `SCR-03` — page header = identity + primary action; `SCR-05` — primary action top-right on desktop; `FBK-04`.
- **Impact:** Behavioral. The list's core job cannot be started from its home; the user must guess a shortcut or navigate away.
- **Root cause:** Interaction. The primary action lives outside this screen (palette, modal, or parent view), which is acceptable for experts and fails for everyone else.
- **Fix:** One filled "Create issue" at the top-right of the page header, 32–36px high, 12–16px from the header's right padding, one accent fill, `C` bound and shown in its tooltip. In the first-use empty block, repeat the action at secondary weight — not a second filled primary (`BTN-01`). When the list is filtered-empty, the primary is "Clear filters," not "Create."
- **Acceptance:** A keyboard-only user reaches Create in ≤3 tabs from page load; activating it opens a composer with focus in the title field; only one filled button exists per state; Escape returns focus to the trigger.

### F4 — Filter state is invisible: no chips, no count, no clear-all · S2 · frequency 2 · confidence 2
- **Kind:** Observed (absences) + Verify (whether a filter is actually applied).
- **Observation:** The filter bar is visible, with zero active chips and no filter count. There is no result count and no "Clear all."
- **Evidence:** Three separate absences in the one region that should carry filter state. If a query or filter is stored in the URL, the screen gives no sign of it.
- **Principle:** `SRCH-04` — show active filters and a clear-all; `SRCH-03` — design no-results recovery; `TBL-08`; `COG-03` — recognition over recall.
- **Impact:** Cognitive. A user who knows issues exist cannot reconcile that with a blank list, and may conclude their data was deleted. Recovery is impossible without editing the URL or reloading.
- **Root cause:** Semantic plus state coverage — filter state is never surfaced, so "empty because filtered" is unrepresentable in the UI.
- **Fix:** Left edge of the filter bar shows scope and count: "All issues · {n}" or "3 filters · 12 of {n}". Each active filter is a removable chip, 24–28px high, 8px gaps, remove target 24×24 with an accessible name ("Remove filter: Open"). "Clear all" appears only when at least one filter is active. The empty block echoes the active filter names. Encode query, filters, and sort in the URL (`SRCH-07`).
- **Acceptance:** Apply three filters → three chips plus "12 of 128"; remove one → list updates in <300ms and count changes; Clear all → chips gone and full count restored; reload → identical state; the empty block names the filters.

### F5 — Empty-state accessibility is unspecified · S2 · frequency 3 · confidence 1
- **Kind:** Verify.
- **Observation:** No heading, icon, or live region is described; a single small string is the only status. Contrast and computed size cannot be measured from the description.
- **Evidence:** Description only. No DOM, no computed styles, no accessibility tree.
- **Principle:** `A11Y-11` — announce dynamic updates; `A11Y-07` — logical headings/landmarks; `A11Y-01` — text ≥4.5:1; `COLOR-03` — status not color-only.
- **Impact:** Screen-reader users may never learn that the list resolved to empty after a filter change; low-vision users may miss the only status on screen.
- **Root cause:** Accessibility. State is carried by one low-emphasis text node with no programmatic announcement or structural anchor.
- **Fix:** `<section aria-labelledby="empty-h">` with an `<h2 id="empty-h">`; write state plus count into a pre-existing `role="status" aria-live="polite"` region on filter change ("No issues match these filters. 0 of 128."); text ≥4.5:1 (the reference's `#595959` on `#fff` = 7.0:1 is a safe muted floor); pair the state with an icon and text so it is not size- or color-only.
- **Acceptance:** VoiceOver announces cause and count after a filter yields zero, without moving focus; the heading appears in the rotor; every text/background pair passes 4.5:1; 200% text does not clip the block.

## Recompose check

- **Squint (6–8px):** A blank white field with one speck. No dominant element, no block. F1/F2 confirmed.
- **Grayscale:** Nothing to rank and no status icon, so the state is not redundantly encoded.
- **Five orientation questions in ≤2s:** Where am I — yes (shell). What can I do — no. What matters most — no. What happens if I act — no action. How do I get back or undo — browser Back only. **1.5 of 5.**
- **Walk the path:** New workspace → blank → no create → assume bug and leave. Filter to zero → no chips → cannot restore → assume data loss. Request fails → looks identical to empty → user believes there is no work. Repeated 20 times, there is no shortcut surface, saved view, or fast path.
- **Seams:** Necessity — the block is missing, not unnecessary. Containment — the block belongs inside the content region, not the toolbar. Dominance — nothing dominates. Continuity — toolbar and content disagree about state. Resilience — error, permission, and offline unhandled. Accessibility — unverified, likely three defects.

## What to keep

- **The shell and header.** Stable frame, correct spatial constancy (`SCR-02`, `NAV-03`). Do not touch them.
- **The filter bar's position and restraint.** Right region, wrong state. Add state; do not add chrome.
- **The tone.** No illustration, no exclamation mark, no "Oops!" — keep it plain. The fix is structure and copy, not decoration.
- **The whitespace.** The blank field is not itself the problem; the absence of a composed block inside it is.

## Residual risk

- The description cannot confirm whether a filter is actually applied. If none is, F4 is latent rather than active — but the bar still fails to communicate "All issues."
- Create may exist behind a command palette. That preserves expert speed but not first-run discoverability (`NAV-07`); the visible header action is still required.
- The message's computed size and contrast are unknown, so F2 and F5 are derived or Verify, not measured. Report the actual values during implementation.
- Test two fixtures separately: a genuinely empty new workspace and a filtered-to-zero list with 128 issues. They must never render the same.
- Do not "fix" this with an illustration or a larger "No issues." The defect is missing cause and action, not missing charm.
