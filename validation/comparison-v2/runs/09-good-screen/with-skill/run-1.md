# UX Audit — Issue list, "All issues" (Linear-style)

## Context & assumptions

**Artifact:** a written spec of one screen, not a render. Sizes, a few hexes, and interaction intents are stated; nothing can be measured on screen.
**User:** engineer or PM in a desktop browser, pointer + keyboard, daily use, triaging a shared workspace backlog.
**Job:** decide what to work on next and move issues into the right state without losing track of scope.
**Stakes:** reversible but consequential — a bulk action moves many records at once.
**Cannot be verified:** rendering, real line lengths, truncation, hover feel, actual focus-ring geometry, scroll behaviour, screen-reader output, responsive reflow, loading/error states. Every behavioural claim below is labelled **Verify** with its test.

Assumptions stated where they change the answer: self-hosted desktop web app at ≥1280px; rows are backlink/click targets; "Archive" is reversible (it is in Linear).

## Verdict

This is a genuinely strong screen, and most of the usual findings do not apply: metadata at `#8a8f98` on `#0f1011` measures **5.86:1** (5.57:1 on the `#151618` surface), so the 11px layer is legible rather than the reflexive "gray-on-gray" failure; density is 32px rows with 13px titles, which the type rule explicitly permits for pointer-first UI; one accent, borders instead of shadows, empty groups that keep the schema. The defects are not visual. They are concentrated in the two places where a good-looking list can still lose the user's work: **the keyboard contract for rows** (the spec tab-stops every row and never states how to select one) and **the bulk bar's action model** ("Cancel" beside "Archive", with nothing that restores what Archive removed). The single highest-leverage fix is to specify selection as a keyboard-first state machine — one tab stop, arrows to move, Space to toggle, Enter to open, `x` as a chord — and to pair bulk Archive with an undo that names the count.

## Scorecard

| Dimension | 0–4 | Evidence |
|---|---|---|
| Hierarchy | 4 | Title → status groups → rows; group order follows the workflow (In Progress → Todo → Backlog), so area and order both encode priority |
| Clarity | 2 | "All issues" doesn't state workspace vs team scope; "Cancel" in the bulk bar has two readings |
| Consistency | 4 | 32px rhythm across header band, group header, row; one accent; borders not shadows |
| Efficiency | 3 | Sticky headers + counts + hover-revealed affordances; no stated ordering control |
| Feedback & states | 2 | Hover, selected, focus, empty-group all present; pending/undo for bulk Archive absent |
| Error handling | 2 | Archive is reversible yet has neither undo nor confirmation named |
| Accessibility | 3 | Focus ring on rows is rare and right; keyboard selection path unstated (provisional — see F1) |
| Craft | 4 | Tokens stated, 4px base, hairline borders, one radius family |

## Findings (severity-ordered)

### F1 — Rows are tab stops; how a keyboard user selects one is undefined · S2 · frequency 3 · confidence 2
- **Observation:** "A visible focus ring appears on rows when tabbing" fixes the visual but not the model. Nothing states row-level arrow navigation or a selection key.
- **Evidence:** 33 rows (5 + 7 + 21) plus sidebar, tabs, chips, and bulk bar per tab stop → ~40+ stops before the last row. A checkbox that appears on hover has no stated focus equivalent.
- **Principle:** `A11Y-04`, `A11Y-03`, `SEL-02`, `TBL-12`, `COG-01`.
- **Impact:** Keyboard users either cannot select at all or must tab 33 times to reach row 33; every subsequent visit costs the same. This is the difference between a screen that demos well and one an expert can live in.
- **Root cause:** Interaction contract written for pointer hover; keyboard treated as a styling add-on (focus ring) rather than a navigation model.
- **Fix:** One tab stop on the list (`role="listbox"`/`aria-multiselectable`, or roving `tabindex`), `↑/↓` move, `Home/End` jump, `Space` toggles selection, `Enter` opens the issue, `x` as an optional chord, `Shift+↑/↓` extends. Reveal checkbox and drag handle on `:focus-within` as well as `:hover`, and make the grab handle operable by keyboard (move up/down with an announcement) or drop it.
- **Acceptance:** With the mouse unplugged: reach the list in ≤4 tabs, reach any row with arrows, select three rows, confirm the bar reads "3 selected", open one with Enter, clear with Escape — none of it requiring the pointer. Also `@media (any-pointer: coarse)` keeps the checkbox visible permanently.

### F2 — "Cancel" beside "Archive" is ambiguous, and Archive has no undo · S2 · frequency 3 · confidence 3
- **Observation:** The bar reads `6 selected · Archive · Cancel · Actions`, three verbs of equal weight and no primary.
- **Evidence:** Observed string. In this product's vocabulary "Canceled" is also an issue state, so "Cancel" can be read as *cancel these six issues* — a status change — when it almost certainly means *clear selection*. Nothing restores rows after Archive; the count is the only scope statement.
- **Principle:** `BTN-02`, `BTN-07`, `FBK-08`, `FLOW-07`, `CRAFT-06`, `COG-10`.
- **Impact:** A user who reads "Cancel" as a status change may avoid the button and hunt for deselect; one who clicks Archive loses six rows from the view with no path back except a filter they must remember.
- **Root cause:** Semantic (label overloaded by the domain) + state coverage (no post-action state).
- **Fix:** Rename to `Clear` or a `×` with `aria-label="Clear selection"`. Keep `Archive` as a ghost/neutral action, not a filled primary, and remove it from the `·` run so the destructive-adjacent action is spatially separated. After Archive: toast "6 issues archived · Undo" (8s, `role="status"`), restore on Undo with selection intact. Replace "Actions" with the actual next-frequent verb, or label it `More actions`.
- **Acceptance:** No label in the bar is also a status name; grayscale distinguishes Archive from Clear; after Archive the toast names the count and Undo restores all six rows and the selection; keyboard focus after Undo lands on the first restored row.

### F3 — The fixed bulk bar can cover the last row and the focused row · S2 · frequency 2 · confidence 2 · **Derived**
- **Observation:** A bottom-center floating bar over a scrolling list, with no bottom inset stated.
- **Evidence:** Bar height ~40–44px + 16px inset ⇒ ~56–60px of occlusion. Row 33 and the Backlog group's tail sit under it; sticky group headers create the same problem at the top.
- **Principle:** `A11Y-14` (focus not obscured, 2.4.11), `OVL-08`.
- **Impact:** The row you just selected may be the one hidden by the confirmation of that selection; scrolling to the end never fully reveals the last rows.
- **Root cause:** Overlay treated as decoration rather than as reserved space.
- **Fix:** `padding-bottom: 72px` on the scroll container while selection is active (add/remove, don't animate layout — `MOTION-06`), `scroll-padding-bottom: 72px`, `scroll-padding-top: 32px` equal to the sticky header.
- **Acceptance:** With 6 selected, Tab to the last row — it is fully visible above the bar; scroll to the end — the last row clears the bar by ≥16px.

### F4 — "All issues" doesn't state its scope · S3 · frequency 2 · confidence 2
- **Observation:** Two nav groups expose Issues — workspace level and per-team. The header says only "All issues".
- **Evidence:** Nav spec: `Workspace: Projects, Views` and `Your teams: Issues, Projects, Views`. Sidebar active state is described as "subtle".
- **Principle:** `NAV-02`, `SCR-01`, `COG-03`.
- **Impact:** In a new tab, a deep link, a shared screenshot, or via screen reader (where the sidebar's active row is not adjacent), the user cannot tell whether this view spans the workspace or one team. Counts (5/7/21) inherit that ambiguity.
- **Root cause:** Scope encoded only in chrome position, not in the content header.
- **Fix:** Add scope to the title line at 11–12px muted — `Acme / All issues` or `All issues · Platform` — reusing the existing metadata token, no new size.
- **Acceptance:** With the sidebar cropped out, a reader can still name the scope; the `<h1>` accessible name includes it.

### F5 — Sticky group headers share the row height and have only a 1.05:1 surface step · S3 · frequency 2 · confidence 3 · **Derived**
- **Observation:** Group headers are 32px, exactly the row height; the only stated surfaces are `#0f1011` and `#151618`.
- **Evidence:** `#151618` on `#0f1011` = **1.05:1** — a ~5% lightness step, correct for elevation but far too small to mark a boundary on its own. Label 12px vs title 13px, count 11px: the distinction rides on weight and color alone, and on an opaque header only if one is specified.
- **Principle:** `GEST-09`, `COLOR-05`, `CRAFT-03`, `PERC-11`.
- **Impact:** At scroll, a pinned 32px header can read as just another row, and without an opaque background the rows scroll visibly through it — a rendering bug that looks like a hierarchy bug.
- **Root cause:** Boundary carried by fill alone; fill step is below the perceptual threshold by design.
- **Fix:** Keep 32px; give the header the `#151618` surface **plus** the existing `rgba(255,255,255,0.08)` bottom hairline (do not add a shadow), 12px/500 label and 11px count as specified, 16px left inset aligned to the status ring's x-position.
- **Acceptance:** Blur test at 6px still separates header from rows; scroll a full page — no row text shows through the pinned header; the header's left edge aligns with the rows' status ring, not their checkbox.

## Watch list — verify, do not assume

- **Ordering:** the header names filter and display only; no sort state is visible on screen. Ordering may live inside Display options (as Linear does). **Verify:** open Display — is the current order named? If not, surface it at the group-header level. `TBL-06`, `COG-03`.
- **Create affordance:** no new-issue action is specified in the header, and empty groups say "No issues" with no add path. If creation is a global `⌘N` plus a sidebar icon, say so; otherwise the screen's only growth path is Import. `SCR-03`, `BTN-01`.
- **Selection scope under filtering:** does the count survive a filter change? If selected rows disappear, add the trust pattern the spec already uses elsewhere — "2 selected issues are hidden by filters".
- **Accent as text:** `#5e6ad2` measures **4.05:1** on `#0f1011` — fine as a focus ring and as 8% selection tint, **failing** for 11–13px text. Do not use it for the filter-chip label, the "6 selected" count, or a link. `#ffffff` on `#5e6ad2` is 4.70:1, so a filled accent button passes; `#f7f8f8` on it does not (4.42:1).
- **Metadata stress:** relative dates need an absolute-date tooltip and `tabular-nums`; long project names must truncate before the identifier does (`TBL-09`). **Verify** at 400% zoom: the right-aligned metadata cluster is the first thing to collide with the title.
- **Coarse pointer:** 32px rows + hover-only checkbox are correct for desktop and wrong for touch; `@media (any-pointer: coarse)` must pin the checkbox visible and lift the target to 44px.

## Recompose check

**Squint:** one title, three group bands, one accent reserved for selection — the frame reads before the content does. Passes.
**Grayscale:** status rings may lose their hue, but each group also carries a text label and a count, so status never rests on color alone. Selection survives via the checkbox. Passes.
**Five questions:** where am I — partly (F4); what can I do — yes; what matters most — yes, In Progress leads; what happens if I act — no (F2); how do I undo — no (F2). Two of five fail, both in the bulk bar.
**Walk the path:** select 6, filter, archive, undo, return later. The failure is at step 3, not step 1 — which is why this screen is strong in review and fragile in use.

## What to keep

Do not touch these; they are the reason the screen works.
- 32px rows with 13px titles and a 5.86:1 metadata layer. That ratio is the whole trick: metadata is present but loses the race to the title.
- Status grouping **in workflow order**, with counts on the headers. It externalizes the pipeline and answers "how much is left" without a chart.
- Empty groups that keep their header and say "No issues." A three-part empty state here would be noise; the group header *is* the explanation.
- Hover-revealed checkbox and drag handle for the resting state — provided F1 adds the focus/coarse-pointer equivalents.
- One indigo accent, borders instead of shadows, no row-level semantic fills.

## Residual risk

The keyboard findings (F1, F3) are derived from a spec, not observed; confidence 2. If rows turn out to be implemented as links with a separate always-present checkbox, F1 drops to S3 and Accessibility rises to 4 — run the acceptance test before refactoring. F2 is the one I would fix regardless of what the test shows: the label collision with the "Canceled" status is a semantic fact, not a guess. Do not "improve" the density, add card containers, raise metadata contrast toward the title, or give the group headers more height — each of those would trade this screen's main asset for a rubric point.
