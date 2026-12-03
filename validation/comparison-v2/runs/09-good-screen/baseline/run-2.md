# Critique: Linear-style issue list

**Verdict:** Strong craft, wrong priorities at the edges. The density, rhythm, and restraint are right; what's missing is state discipline and a coherent model of what a "view" is. It reads as a high-fidelity mock of Linear rather than a list that has survived contact with 400 issues and a keyboard user.

## What's working

- 32px rows with 13px titles is the correct density bet for a triage surface — the list is a scanning instrument, not a reading surface.
- Reserving hue for one accent and encoding structure in 8% borders keeps the dark theme calm. No gradient soup, no glow.
- Sticky group headers with counts keep orientation during long scrolls; preserving empty groups is the right call for status-based grouping, since disappearing In Progress is more disorienting than an empty one.
- Hover-revealed row actions and a visible focus ring show the designer thought about pointer and keyboard at all, which most issue lists don't.

## P0 — fix before shipping

**1. "All issues" contradicts the filter chips.** A title claiming "All" while a chip row narrows the set is a trust bug, not a copy bug. Users will read the count, then read the chips, and stop believing the header. Either title the view by its saved name, or show the scope explicitly: "Issues · 28 of 53 · Filtered", with the chip row as the explanation. Decide whether the header answers "where am I" or "what am I looking at"; right now it does neither.

**2. Each row is a tab stop.** "Focus ring appears on rows when tabbing" is the tell. Thirty-three rows of tab stops makes the keyboard path unusable before the user reaches the sidebar's footer. This should be a composite widget: one tab stop on the list, arrow keys to move within it, Enter to open, X to select, Shift+Arrow to extend. Focus ring on the row is correct; the tab model around it is not.

**3. The bulk bar is a mobile pattern in a desktop tool.** Bottom-center float overlays content, detaches the action from the selection, and forces a long pointer trip from the row you just clicked. On desktop the toolbar should transform in place: "All issues" becomes "6 selected" with Archive / Clear / more. The count also lies when the selection is scrolled out of view — show which 6 on hover, or at minimum keep selected rows pinned.

**4. Action hierarchy in the bar is inverted.** `Archive · Cancel · Actions` puts a destructive verb first, an ambiguous dismiss in the middle, and a junk-drawer menu last. "Cancel" reads as "abort a dialog"; it means "clear selection". Rename it, order it as `Clear · Archive · More`, and ship undo — a bulk archive with no undo is a support ticket generator.

## P1 — worth a round of work

**5. Three overlapping row states are unspecified.** Rest, hover, selected, and focus will all render as a tint on a near-black canvas. With 8% borders and a low-alpha indigo wash, selected and hovered will be indistinguishable at a glance. Specify the deltas as a matrix (background, border, left marker, checkbox visibility), and give selection a non-color channel — a 2px left rule or a persistent checkbox — so it survives colorblindness and low-quality displays.

**6. The accent fails as text.** `#5e6ad2` on `#151618` is roughly 3.8:1 — fine as a fill behind white text, below AA for 11px labels, links, or the filter chip text. Either restrict the accent to fills and borders, or add a lighter tint (around `#7c86e0`) for any place it carries type.

**7. Status is color-only.** The ring encodes five states in hue at 14px. Add shape or glyph differentiation inside the ring — a dash for Todo, a half-fill for In Progress, a check for Done — or the list is unreadable for the ~8% of users with red-green deficiency. Same for the sidebar's active state if it's accent-only.

**8. "Active" and "Backlog" are doing double duty.** Backlog is both a tab and a status group; Active is undefined (in-progress? non-archived?). Tabs and status grouping are two different mental models competing for the same header. Pick one: tabs as saved scopes, groups as status — and make "Active" mean exactly "not Done, not Canceled" in the tooltip and the docs.

**9. Metadata has no truncation priority.** Right-aligned labels + project + avatar + date will collide first at ~1100px and the browser will resolve it by clipping whatever is last. Define an order (date drops first, then project, labels truncate with +2), and move date out of the ragged right edge into a fixed column so it can be scanned vertically. A right-aligned relative date is the hardest thing on the row to compare.

**10. The drag handle promises something the model can't deliver.** Dragging within a status group implies manual ordering that status grouping will overwrite on the next sort; dragging across groups implies a status change. Neither is stated. Either commit to manual rank within groups and show it, or drop the handle and change status from the row's status ring.

## P2 — polish

- **Sticky headers at the same height and tone as rows** will read as a row, not a divider. Give them the surface color, a 1px bottom border, and 2px more top padding.
- **Empty groups** should show `0` in the count and collapse the body to the header line; "No issues" repeated three times is three rows of noise.
- **The filter chip row isn't sticky.** Once you scroll past it you've lost the reason the list is short. Pin it under the 48px header, or fold it into the header as a single summary line.
- **Two "Projects" and two "Views" in the sidebar** need scope, not just grouping — global vs team-scoped is invisible to a new user. Add a scope label or tooltip on the group header, not on every item.
- **The 11px issue ID** sits in prime real estate for the least useful information on the row. Show it on hover or in the detail pane; use that column for the drag handle and selection affordance.
- **Missing affordances:** sort control, "New issue" (no visible create path at all), Shift-click range select, per-group collapse, and a saved-view indicator. A list with no create button is a report, not a working surface.
- **The title is the only 13px text but has the least room.** At 240px sidebar + metadata, titles will truncate at ~40 characters on a 1280px window. Either allow two-line rows on wide screens or make the metadata hideable via the display menu.

## One-line summary

The bones are right; make the header honest about scope, make the keyboard model composite, and replace the floating bulk bar with an in-place transform — then specify the four row states as a matrix before anyone builds them.
