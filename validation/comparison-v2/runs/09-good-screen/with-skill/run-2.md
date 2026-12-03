# UX Audit — Linear-style issue list ("All issues")

## Context & assumptions

- **Artifact:** written spec, no render. Desktop web, dark theme, 1440px assumed.
- **User:** engineer or PM triaging a shared queue. Daily use, high frequency, low stakes per row, high aggregate stakes on bulk mutations.
- **Job:** scan status groups, pick the next issue, change status/assignee/labels, clear duplicates in bulk, find a known issue.
- **Cannot verify:** hover/focus behaviour, the keyboard model, ARIA names, sticky-header opacity, motion, reflow, real data distribution, and whether a create action exists outside the described chrome.
- **Computed:** contrast from the stated hex values (script run, not estimated). Sizes are taken as specified.

## Verdict

This is a competent Linear-dialect list and most of it should be left alone. The anatomy is right, the numbers land inside the reference ranges — 240px sidebar in a 220–280 band, 32px rows at compact density, 48px header inside 48–56 — and the metadata at 11px `#8a8f98` measures **5.57:1** on `#151618` and **5.86:1** on canvas: de-emphasized without failing AA. One accent, used for selection and focus rather than decoration, is the correct call, and the hover/selected/focus trio keeps separate channels.

Three things cut against it. The described chrome has **no create action** — every affordance shapes or mutates an existing issue, so the screen cannot start the job it exists for. The rows are **33 separate tab stops** with rings that can land under a sticky 32px header, so the keyboard path the spec advertises is the one that trips WCAG 2.4.11. And bulk selection **states a count but not its scope**, with no group or range select, so clearing 21 backlog issues is 21 clicks. The single highest-leverage fix is the first: one visible "New issue" action, which costs 80px of header and restores the screen's initiation path.

## Inventory

| Region | Contents |
|---|---|
| Sidebar (240px) | 5 nav groups, 13 destinations, subtle active row |
| Header (48px) | title, 3 tabs, filter, display |
| Filter row | chips + clear-all |
| List | 3 sticky 32px group headers, 33 rows, hover reveals, selection, empty groups |
| Bulk bar | count, Archive, Cancel, Actions |

**States present:** default, hover (checkbox + handle), selected (accent tint), focus-visible on rows, bulk bar with count, active filters, empty group ("No issues").
**States missing:** first-load skeleton, partial/virtualized window, list-fetch error, mutation failure and rollback, offline/sync, permission-denied, drag-in-progress, and the "N hidden by display options" notice.

## Scorecard

| Dimension | 0–4 | Evidence |
|---|---|---|
| Hierarchy | 4 | title → groups → rows → metadata; one indigo, no competing fills |
| Clarity | 3 | "Cancel" in a bulk bar beside "Archive"; count names no universe |
| Consistency | 4 | 32px rhythm, 4px base, one radius family implied, borders only |
| Efficiency | 3 | 33 rows, no group/range select, no create action |
| Feedback & states | 2 | selection and filters covered; loading/error/rollback absent |
| Error handling | 2 | no stated undo for archive; no mutation failure state |
| Accessibility | 3 | 5.57:1 metadata and a focus ring exist; tab model and sticky offset unstated |
| Craft | 4 | row anatomy, sticky headers, empty-group schema, chip row |

## Findings

### F1 — No create action anywhere in the specified chrome · S2 · frequency 2 · confidence 3
- **Observation:** Header is title + tabs + filter + display; sidebar groups end at Import/Invite/Cycles/GitHub; group headers are label + count. Nothing creates an issue.
- **Evidence:** Enumerated chrome; 33 issues across 3 groups; the reference pattern is a sidebar-top new-issue control plus a per-group `+` on header hover.
- **Principle:** SCR-03 (header = identity + primary action + utilities) · BTN-01 · NAV-07.
- **Impact:** A new user cannot add work from the screen where work is listed; an expert depends on a shortcut that is never shown.
- **Root cause:** Structure — the header was scoped to view shaping only.
- **Fix:** One 28–32px ghost "New issue" at the right of the header, before the utility icons, with `C` in its tooltip. Add a `+` to each group header on hover **and** focus. Do not fill the new button with indigo; the list is the content.
- **Acceptance:** Create is one click and ≤3 Tab stops from load; keyboard and touch can reach the header `+`; grayscale still shows exactly one clear action.

### F2 — The list is 33 tab stops, and rings can hide under sticky headers · S2 · frequency 3 · confidence 2 (derived/verify)
- **Observation:** Rows take focus and show a ring; headers are sticky at 32px; no roving model or scroll padding is specified.
- **Evidence:** 5 + 7 + 21 = 33 focusable rows; 32px sticky header; WCAG 2.4.11 and 2.4.13.
- **Principle:** A11Y-03/04/13 · 02 §14 (one tab stop per composite; focus not obscured).
- **Impact:** Reaching the bulk bar or filter icons means tabbing the whole list, and a focused row scrolled under a header shows a clipped ring — the ring is visible yet useless.
- **Root cause:** The list is modelled as 33 widgets rather than one composite.
- **Fix:** One tab stop with roving tabindex: ↑/↓ or `j`/`k` move, Space selects, Enter opens, Shift+↑/↓ extends. Set `scroll-padding-top: 40px` (32px header + 8px) on the scroll container. Announce "In Progress, ENG-214, title" on focus.
- **Acceptance:** Tab enters the list once and exits to the bulk bar; at every scroll position the full 2px ring is visible; Shift+Tab returns focus to the header tabs.

### F3 — Bulk selection names the count but not the scope, and there is no group or range select · S2 · frequency 2 · confidence 3
- **Observation:** Group counts are 5 / 7 / 21; the bar reads "6 selected"; no header checkbox and no shift-click behaviour is described.
- **Evidence:** 33 rows; "Backlog 21"; a selection model exists but no bulk-select entry point.
- **Principle:** TBL-07 · 02 §10 (distinguish select-all-page from select-all-matching; shift-click ranges).
- **Impact:** Clearing a group costs 21 clicks, so users do it row by row and stop trusting bulk actions. The number is the only scope statement and says nothing about rows excluded by filters.
- **Root cause:** Selection was designed at row level and never promoted to group level.
- **Fix:** Tri-state checkbox in each 32px group header (revealed on hover/focus); Shift+click ranges; when filters are active, read "6 of 33 selected · matches filters" and offer "Select all 33 matching". Expose the mixed state as `aria-checked="mixed"`.
- **Acceptance:** A group is selectable in one click; with two filters on, the bar states both shown and matching counts; mixed state is announced, not just drawn.

### F4 — Bulk verbs are ambiguous and no undo is specified · S2 · frequency 2 · confidence 2
- **Observation:** "6 selected · Archive · Cancel · Actions." "Cancel" beside a destructive verb reads as "abort the archive"; the irreversible verb hides inside "Actions".
- **Evidence:** Three controls, one of them named for an outcome it does not produce.
- **Principle:** BTN-02 (the label names the outcome) · BTN-07 · FBK-08 (undo over confirmation for reversible actions).
- **Impact:** Hesitation at the moment scope is largest; a mis-archived group is only recoverable by finding the archived view.
- **Root cause:** The bar inherited labels from a generic toolbar instead of the selection model.
- **Fix:** Rename to "Clear" (or a 16px × with `aria-label="Clear selection"`, Escape as shortcut). On success, "6 archived · Undo", persistent for 8s, plus a revert line in the bar. Keep Delete inside Actions behind a divider; typed confirmation only if it is irreversible.
- **Acceptance:** Select 3, archive, undo — all by keyboard, without leaving the list; Clear and Delete are never adjacent.

### F5 — Hover reveals may shift the scan anchor · S3 · frequency 3 · confidence 2 (verify)
- **Observation:** Hover reveals a checkbox and drag handle at the row's left, where the status ring and title already begin.
- **Evidence:** Two 16px controls plus gaps ≈ 40px of added left-edge occupancy inside a 32px row, if inserted into flow.
- **Principle:** PERC-05 / GEST-05 (one alignment spine per row) · 02 §11.
- **Impact:** Titles jitter right and back as the pointer travels the list — the exact failure that makes a dense list feel imprecise.
- **Fix:** Reserve a 40px leading gutter in every row at rest; reveal handles by opacity, never by insertion. Title x is constant across default/hover/focus/selected.
- **Acceptance:** Screenshot one row in four states — the status ring and the title share one x-position in all four.

### F6 — Status becomes colour-only once grouping is off · S3 · frequency 2 · confidence 1 (verify)
- **Observation:** Rows carry a status ring; the status *word* lives only in the group header, yet the header offers display options.
- **Principle:** COLOR-03 / A11Y-10 (never colour-only).
- **Impact:** Ungrouped, the ring's hue is the sole status channel; a CVD or grayscale reader loses it.
- **Fix:** Differentiate shape as well as hue (dashed = backlog, open = todo, pie = in progress) and put status in each row's accessible name.
- **Acceptance:** Ungroup, grayscale, name every row's status; a screen reader announces it.

### F7 — The accent is safe for rings, not for small text · S3 · frequency 2 · confidence 3
- **Observation/derived:** `#5e6ad2` on `#151618` = **3.85:1**.
- **Evidence:** Passes the 3:1 UI threshold, fails 4.5:1 text by a wide margin.
- **Impact:** Any 11–13px indigo string — chip label, "Clear all", selected count — is under-contrast in a palette where everything else passes.
- **Fix:** Restrict indigo to ring, fill, and border; use a lightened token (~`#8b96e8`) for any text below 18.66px bold; keep chips neutral with an indigo dot.
- **Acceptance:** Contrast-pick every indigo-on-surface pair; no text pair under 4.5:1.

**S4, fix if free:** tab labels could carry counts; dates should be relative and `Intl`-formatted; the bulk bar covers the last rows unless the list carries `padding-bottom: bar height + 16`; expand checkbox and handle hit areas to 24×24 with a pseudo-element rather than growing the 32px row.

## Recompose check

- **Squint:** One title, one list, one bar. Groups separate by headers, not boxes. The indigo never competes with rows. Pass.
- **Grayscale:** Titles dominate metadata by luminance; the surface step plus 8% hairlines separate canvas, row, and header. Status survives only through group headers (F6).
- **Five questions:** Where am I — title, active nav row, group headers; at team scope, confirm the title names the team rather than repeating "All issues", since the sidebar carries both scopes. What can I do — read and mutate, not create (F1). What matters most — status order and counts. What happens if I act — the bar states a count but not a universe (F3). How do I get back — undo unstated (F4).
- **Walk the path:** Filter to one label, select the 21 backlog rows, archive, realize the mistake. The design currently gives no group select, no scope statement, and no undo — three independent places to fail on the same trip.

## What to keep

- 240px sidebar with grouped nav, 13 destinations in 5 labelled groups, active state by tone rather than accent.
- 48px header; 32px rows; 11px metadata at 5.57:1 — hierarchy by luminance, not removal.
- Sticky 32px group headers with counts; empty groups keep their header and say "No issues" instead of collapsing the schema.
- Selected = tint + checkbox, focus = ring: two channels that never impersonate each other.
- Filter chips with clear-all, and a bulk bar that only exists when selection is non-zero.
- One accent, borders before shadows, no cards. Do not add any of those.

## Residual risk

No render was available, so F2, F5, and F6 are tests, not confirmed defects: Tab the list at 1280px and at 400% zoom; hover down 20 rows and watch for horizontal movement; ungroup and run a CVD simulation. F1 and F4 assume the described chrome is complete — a create control may exist in an undescribed sidebar slot, but undisclosed is still undiscoverable. Undo may exist outside the bar; if it does, F4 drops to S3. Test the 320px reflow separately: four metadata items at 11px will not fit beside a 13px title, so the row must collapse to avatar + date or grow a second line (the mobile pattern), and nothing in the spec says which.
