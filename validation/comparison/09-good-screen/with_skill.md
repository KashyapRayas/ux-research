# UX Audit — Linear-style issue list ("All issues")

## Context & assumptions

**Mode** Critique · **Zoom** Z4 screen, read through Z3 regions and Z2 components · **Domains** visual, interaction, state, accessibility, content.

- **Artifact:** one static screenshot, described precisely; dark desktop web app. No DOM, code, or live URL.
- **User:** engineer / PM / designer doing daily triage of a workspace backlog. Expert, pointer + keyboard, high frequency. Stakes are low per row and higher per bulk action.
- **Job:** scan by status, find what needs attention, open it, or act on a set — "triage incoming work," not "admire the list."
- **Stakes:** mostly reversible (archive), but bulk multiplies blast radius. A mis-scoped bulk action is the worst outcome on this screen.
- **Success metric:** locate and act on N issues without leaving the keyboard; no ambiguity about selection scope; nothing lost.
- **Cannot be verified from this artifact:** hover/focus/touch beyond the described ring, hit areas, loading/error/offline/permission states, reflow at 320 px and 400% zoom, screen-reader names and roles, real string lengths, motion, undo, URL state, the exact alpha of the selection tint, and whether group counts reflect active filters. Claims below are marked **C1** where they are hypotheses that require a live test.

## Inventory

```
Z4 Screen: All issues — grouped issue index
  Regions: sidebar (5 nav groups, 11 items) | header (title, 3 tabs, filter, display)
           | filter-chip row (chips + clear-all) | list (3 sticky status groups, 33 rows)
           | contextual bulk bar (selection only)
  Components: nav item, tab, icon button, filter chip, group header, issue row,
              status ring, ID, title, metadata cluster (labels, project, avatar, date),
              checkbox, drag handle, focus ring, avatar, bulk bar
  States present: default, hover (controls revealed), selected (accent tint),
                  focus-visible (row ring), active nav, active filter,
                  empty group ("No issues"), bulk selection with count
  States missing/unshown: loading (skeleton), error, offline/stale, permission-denied,
                  filtered-empty (distinct copy), drag/drop target, indeterminate
                  group select, disabled bulk actions, undo/confirmation,
                  selection scope after a tab or filter change
```

The inventory is the point: this screen has designed more states than most shipped lists. The gaps are concentrated in *why* a group is empty and in *what happens* to a selection when the view changes.

## Verdict

This is the reference dialect executed with discipline: one accent, one hairline, a strict 4/8 rhythm, 32 px rows, metadata pushed to the edge of legibility rather than removed, and a bulk bar that appears only when it has something to say. Squinting yields the right three things — title, status groups, rows — and nothing on the screen is decorative.

Nothing visible is broken. The gaps are contract gaps. The one demonstrable defect is that the empty-group component has a single string, "No issues," for two different causes; with filters active, "nothing matches" will be misreported as "nothing exists." The highest-leverage fix is the one that cannot be settled from the image: make the row's affordances independent of hover — reveal the checkbox and handle on `:focus-within` and coarse pointers, and give reordering a non-drag path. The focus ring proves keyboard was considered; it does not prove the checkbox appears when the row is focused. If it already does, F1 collapses to a documentation gap; if it does not, bulk triage is a mouse-only job.

## Scorecard

| Dimension | 0–4 | Evidence |
|---|---|---|
| Hierarchy | **4** | One 48 px header with the only page title; content is the largest region; 3 type sizes (11 / 13 / header); one accent; squint yields title → groups → rows → metadata edge. No card containers competing with the list. |
| Clarity | **3** | Labels are conventional, group counts are explicit, filters are visible. Pulled down by "No issues" (state-blind) and "Cancel" (two readings) in F2/F4. |
| Consistency | **3** | One accent, one border token, 240/48/32 all on the 4/8 scale; hover/selected/focus use different channels. Duplicate "Projects"/"Views" labels and an unshown state contract keep it from a 4. |
| Efficiency | **3** | 32 px rows, hover reveal, bulk bar, active filters, sticky headers. The expert mouse path is fast; the keyboard/touch path is evidenced only by the ring, and reordering appears drag-only. |
| Feedback & states | **3** | Hover, selected, focus, active filter, empty group, and selection count are all designed. Loading, error, offline, partial, and a filtered-empty distinction are not shown (F2). |
| Error handling | **3** | The bulk bar states scope before acting ("6 selected"), which is the right guard. No undo or confirmation for Archive is visible; no error surface appears in the artifact. |
| Accessibility | **3** | Focus ring present; 32 px rows ≥ 24; metadata 5.86:1; focus accent 4.05:1 ≥ 3:1; status is not color-only because group headers label it. Hover-gated selection, drag-only reorder, sticky-header focus occlusion, and reflow are unresolved (F1/F3). |
| Craft | **4** | Strict rhythm, one accent, borders instead of shadows, no decoration, 11 px metadata used deliberately at the legibility floor, 33 rows and 3 headers read as one object. |

No gate is triggered: accessibility is 3, and error handling is 3 on a reversible flow.

### Measured from the stated tokens

Ratios computed from the hex values in the artifact; text pairs assume the stated surface.

| Pair | Ratio | Reading |
|---|---|---|
| `#8a8f98` metadata on `#0f1011` | **5.86:1** | Passes AA for 11 px text; sits near the floor. Do not lighten it further. On `#151618` it is 5.57:1 — still passing. |
| `#5e6ad2` accent on `#0f1011` | **4.05:1** | Passes 3:1 for the 2 px focus ring, fills, and UI boundaries. **Fails 4.5:1 for normal text.** Never set 11–13 px copy in the accent; use `#7a86e8` (5.81:1) or white. |
| `#5e6ad2` on `#151618` | **3.85:1** | Same constraint: fine for UI, not for text. |
| `rgba(255,255,255,0.08)` over canvas | ≈ `#222324`, **1.21:1** | A decorative separator. It must not be the only boundary of an interactive control (checkbox, handle). |
| Surface `#151618` on canvas `#0f1011` | **1.05:1** | A ~2-step dark elevation — correct for dark mode, but too subtle to carry region separation alone; position and the hairline do that work. |
| Accent tint at 6–10% over canvas | ≈ **1.05–1.07:1** | The tint is an ambient cue only. Selected rows need a persistent checked box (or a 2 px inset accent bar) to survive grayscale. |

## Findings (severity-ordered)

### F1 — Row affordances are gated behind hover; keyboard and touch parity are not evidenced · S2 · frequency 3 · confidence 1

- **Observation:** The only described route to the checkbox and drag handle is hover. A focus ring appears on rows when tabbing, but the artifact does not show the checkbox or handle appearing on focus, a coarse-pointer variant, or a keyboard reorder.
- **Evidence:** 32 px rows; "hover reveals a checkbox and drag handle"; "visible focus ring appears on rows when tabbing"; no focus-state checkbox, no touch rule, no "Move to…" menu, no keyboard reorder.
- **Principle:** Pass 3 — no hover-only affordance without a keyboard and touch equivalent; `TBL-12` (row actions on hover *and* focus); `A11Y-03`; WCAG 2.5.7 (dragging needs a single-pointer alternative).
- **Impact:** Behavioral. A keyboard or tablet user may be unable to bulk-select or reorder — the screen's core job. Mouse users are unaffected, which is why this survives review.
- **Root cause:** Interaction. Hover is the state gate rather than an enhancement.
- **Fix:** Reveal on `:focus-within` and `@media (any-pointer: coarse)`. Space toggles selection on the focused row; Shift+click / Shift+Space selects a range. Pair the drag handle with a "Move to status…" action and Alt+↑/↓ with live announcements. Reserve a 40–48 px leading gutter (16 handle + 4 gap + 16 checkbox + 4 gap + padding) so revealing controls never moves the status ring, ID, or title.
- **Acceptance:** Tab to any row → checkbox visible, Space toggles it, "n selected" updates. Emulate a coarse pointer → checkboxes visible at rest. Reorder a row without dragging. Title x-position identical at rest, hover, and focus (measure in DevTools). All controls reachable at 400% zoom.

### F2 — Empty groups use one string for two different states · S2 · frequency 2 · confidence 2

- **Observation:** The empty-group state always reads "No issues." The same screen has an active-filter chip row, so a group can be empty because nothing matches the filter rather than because nothing exists.
- **Evidence:** "Empty groups keep their header and show 'No issues'"; active filter chips with clear-all; group counts 5 / 7 / 21.
- **Principle:** `FBK-09` (distinguish zero-data, no-results, loading, error, permission); `SRCH-03`/`SRCH-04` (no-results recovery, visible active filters).
- **Impact:** Cognitive. A user can read a filtered-out group as an empty backlog, then create a duplicate or widen scope blindly. The header staying is right; the copy is wrong.
- **Root cause:** State coverage — one copy slot serving several causes.
- **Fix:** Conditional copy. Zero-data: "No issues" + **Create issue** (status pre-filled from the group). Filtered: "No matching issues" + **Clear filters** (echo the filter count). Keep the header and count in both. Loading keeps a 32 px-row skeleton, not the empty copy.
- **Acceptance:** Apply a filter that empties Todo → the group reads "No matching issues" and offers Clear filters. With no filter and zero Todo → "No issues" + Create. A screen reader announces group label, count, and which state it is.

### F3 — Sticky group headers can obscure the row focus ring · S2 · frequency 2 · confidence 1

- **Observation:** Both a row-level focus ring and 32 px sticky group headers are specified, and no scroll offset is described. A row tabbed to near a group boundary can land with its ring under the header.
- **Evidence:** 32 px sticky headers; focus ring on rows; 33 rows × 32 px + 3 × 32 px headers = ~1,152 px of list, so scrolling is guaranteed at common viewport heights.
- **Principle:** WCAG 2.4.12 (focus not obscured); `A11Y-03`; focus management requires `scroll-padding-top` equal to the sticky chrome.
- **Impact:** Behavioral. Keyboard users lose the cursor exactly when moving between groups — the moment orientation matters most.
- **Root cause:** Interaction / implementation.
- **Fix:** Set `scroll-padding-top` on the scroll container to the group header height (32 px) plus 8 px, plus the 48 px page header if it is fixed. Use `scrollIntoView({ block: "nearest" })` with the same offset. Test at 400% zoom, where the header grows.
- **Acceptance:** Tab through all 33 rows at 1280 px and at 400% zoom; the ring is fully visible on every stop and no row is hidden under a sticky header.

### F4 — "Cancel" in the bulk bar has two readings · S3 · frequency 2 · confidence 2

- **Observation:** In "6 selected · Archive · Cancel · Actions," Cancel sits between a destructive action and an overflow menu and names no object.
- **Evidence:** The exact string; no ×, no "selection" wording; three text actions at equal weight; Archive immediately adjacent.
- **Principle:** `BTN-02` (labels are verbs that name the outcome); `BTN-07` (destructive actions separated); `COG-10` (match the user's model).
- **Impact:** Cognitive / behavioral. A user can read Cancel as "cancel the archive" and click it to abort — clearing the selection instead — or hesitate before a six-row action.
- **Root cause:** Semantic.
- **Fix:** "Clear selection" with a leading ×; place it at the leading edge after the count or at the far right, ≥16 px from Archive. Keep Archive as the only verb that changes data. Put overflow behind a labeled icon (`aria-label="More actions"`), not a generic "Actions" text button.
- **Acceptance:** Five-second test: 5/5 users say what each control does without clicking. Grayscale + spacing distinguishes Archive from Clear selection. Escape also clears the selection.

### F5 — Duplicate nav labels "Projects" and "Views" appear in two groups · S3 · frequency 2 · confidence 2

- **Observation:** Workspace contains Projects and Views; Your teams contains Issues, Projects, Views. Two identical labels sit in one 240 px column with only the group label to disambiguate.
- **Evidence:** 11 items / 5 groups; duplicate strings at two levels; a 240 px column with no team name shown.
- **Principle:** `NAV-08` (label groups); `GEST-02` (same label should mean the same thing); accessible-name rules for link lists.
- **Impact:** Cognitive. Newcomers pick the wrong scope; a screen-reader link list announces "Projects, Views" twice with no context.
- **Root cause:** Semantic / system consistency.
- **Fix:** Keep the visual labels; give each an accessible name ("Workspace projects," "Team projects"). Name the team in the group label ("Your teams · Acme") or make the team a visible parent. If the sidebar supports several teams, do not leave the team implicit.
- **Acceptance:** VoiceOver's link list reads four distinct names. A first-time user can say which Projects is workspace-wide. No duplicate accessible names in the nav.

## Recompose check

- **Squint (6–8 px blur):** One title, one content mass, three group labels, a soft right-hand metadata edge; the sidebar recedes to a quiet column. Pass — no tie for first. The only contextual pop-out is the bulk bar, which is correct because it exists only while a selection exists.
- **Grayscale:** Hierarchy survives (17.9:1 title, 5.86:1 metadata, 1.21:1 hairline). Status rings lose hue, but the group headers carry the status in text, so status is not color-only. Selection is the one thing to watch: the accent tint alone is ~1.07:1; confirm the checked box persists, otherwise selection vanishes in grayscale. The focus ring still reads (4.05:1).
- **Five questions:** Where am I? Sidebar active state + "All issues" + All tab — yes. What can I do? Tabs, filter, display, select, bulk act — yes. What matters most? Issue titles, grouped by status — yes. What happens if I act? The bar states the count before the verb — yes; scope across tabs/filters is unstated. How do I get back or undo? Browser back is standard; Archive undo is not visible. **4.5 / 5.**
- **Walk the path:** The three seams are filter → empty ("No issues"), select → switch tab (scope unknown), archive → recovery (undo unshown). Each is a state-contract question, not a visual one.
- **320 px:** Not verifiable. The described 240 px fixed sidebar, 11 px metadata, and four-token right cluster have no stated collapse rule; test `TBL-10` behavior (drop low-priority columns, keep identity + status + title).

## What to keep

1. **32 px rows with an 11 px ID and 11 px metadata.** This is the dialect. Do not "fix" the 13 px title to 14 or add row padding; density is the job.
2. **One accent, semantic status hues, borders instead of shadows, `#0f1011` instead of `#000`.** The accent is doing interactive work at 4.05:1, which is enough for a ring and not enough for text — that is the correct allocation.
3. **Grouped list with sticky headers, counts, and empty headers retained.** Keeping the schema when a group is empty is exactly right; it teaches the workflow instead of hiding it.
4. **The bulk bar materializes only on selection, states the count, and sits bottom-center.** Contextual, scoped, out of the resting scan path.
5. **Hover reveal as noise reduction.** Keep it; just stop making it the only gate (F1).
6. **A 240 px sidebar with five labeled groups and a quiet active state.** Orientation is answered before content, without a saturated block stealing the accent.
7. **Selected ≠ focused.** Selection uses fill/check; focus uses a ring. Two channels, two meanings — this is the detail most lists get wrong.

## Residual risk

Uncertainties to close in a live build; none justifies a redesign.

- **Selection scope across view changes.** Select 6, switch to Active or add a filter: does the count persist, reset, or silently shrink? Label the scope ("6 selected in this view") and choose preserve-with-notice or clear-on-change; never act on rows the user cannot see without saying so.
- **Archive recovery.** Archive is reversible, so the correct pattern is act + undo (`FBK-08`), not a modal. Confirm a 5–10 s undo toast; a confirmation dialog here would be the wrong trade.
- **Hit areas.** A 16 px checkbox and a six-dot handle need ≥24×24 CSS px and ≥44×44 on touch, with ≥8 px between targets. The 32 px row is not automatically the hit area.
- **Accent as text.** 4.05:1 passes for the focus ring and fills, fails for 11–13 px copy. If chip labels or "6 selected" use the accent, switch to `#7a86e8` (5.81:1) or white.
- **Chip-row stickiness.** With ~1,152 px of list, the active-filter row can scroll away. Either pin it under the header or keep a filter-count badge in the header.
- **Counts vs filters.** Verify 5 / 7 / 21 reflect the filtered set. If they are lifetime counts, they mislead once a filter is on.
- **Bulk-bar overlay.** Ensure ≥56 px bottom padding when a selection is active so the bar never covers the last row or its checkbox.
- **Bulk-bar elevation.** `#151618` is only 1.05:1 from the canvas; on dark, shadows are weak. A 1 px 12%-white border is the cheap separator if it reads as a row rather than a layer.
- **Hover surface feedback.** The description names only the revealed controls. Confirm a ≥8–10% luminance lift (or equivalent tint) so the row under the pointer is locatable, not just the two controls.
- **Creation path.** The header is title/tabs/filter/display only. Confirm the new-issue entry (sidebar compose or `C`) exists and is visible; a triage screen still needs capture within one click.
- **Missing states.** Loading should be a 32 px-row skeleton, not a spinner; error/offline should keep the list frame and offer retry; permission-denied should name the role and the route to access.
- **Metadata legibility.** 11 px at 5.86:1 passes AA. If support signals strain, go to 12 px before raising contrast further — the floor is size, not color.
