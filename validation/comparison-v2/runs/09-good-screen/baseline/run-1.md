# Critique: Linear-style Issue List

## Verdict

This is a genuinely strong screen. The density is disciplined, the state vocabulary is coherent (hover / selected / focused / empty / filtered all have a distinct treatment), and the restraint — one accent, one surface step, borders used only where they earn their place — is what makes it read as a tool rather than a dashboard. Most of what follows is refinement, not repair. The one area I'd push back on hard is the relationship between tabs, filters, and grouping, because that's where the screen's confidence becomes ambiguity.

## What's working

- **32px rows with sticky 32px group headers** is the right call: the header cadence matches the row rhythm, so scrolling never produces a jump in density. Headers keeping their counts while pinned is what makes the list scannable at speed.
- **Counts in the group headers** turn a list into a status overview. This is the single highest-leverage detail here.
- **Empty groups retain their header and show "No issues."** Correct. Collapsing empty groups would make group order unstable and break spatial memory between visits.
- **Hover reveals chrome, selection persists it.** The progressive-disclosure split (affordances on hover, state on selection) is the right mental model.
- **Focus ring on rows when tabbing.** Most lists at this density skip this entirely. Good.
- **Metadata right-aligned at 11px** keeps titles as the only left-edge anchor — the eye tracks one column.

## Issues, by severity

### 1. Tabs, filter chips, and status grouping overlap (highest priority)

"All / Active / Backlog" already partitions by status, then the list groups by status again, and a filter chip row sits on top of both. Three filtering mechanisms are stacked, and the user can't tell which one wins.

Concretely: on the **Backlog** tab, the "In Progress" and "Todo" groups presumably disappear — or they don't, and the tab is meaningless. And **All** vs **Active** is undefined: is Active a status set, or a time window (recently touched)? If they mean the same thing, one should go.

**Recommend:** make the tabs *saved views* with explicit semantics rather than pseudo-status filters, or reduce to a single status filter and drop the tab row. Then decide one rule for counts: I'd have group counts always reflect the **filtered** set, with the total available on hover ("7 of 12"), because a count that doesn't match what's rendered under it is the fastest way to lose trust in a list.

### 2. Filter chips need to state their scope and their reset

The chip row with clear-all is right, but the chips must survive reload (URL state), must show *which* values are active when a field has many (not just "Label"), and the clear-all needs to be the last thing in the row, not the first. Also specify the interaction: do chips combine as AND, or does each field OR within itself and AND across fields? That's a tooltip, not a doc.

### 3. "Cancel" in the bulk bar is the wrong word in the wrong place

`6 selected · Archive · Cancel · Actions` puts the dismiss action between two action groups, and "Cancel" is ambiguous — cancel the selection, or cancel an in-flight operation? Users will read it as "undo Archive."

**Recommend:** `6 selected · Archive · More ▾ · ✕` — count, primary verbs, then a clearly-labelled "Clear selection" at the far end. Keep destructive actions from sitting flush against dismiss. Also: the bar must be `aria-live="polite"`, must not steal focus, and the list needs ~64px of bottom padding when it appears or it will cover the last row.

### 4. Hover-only affordances are unavailable to keyboard and touch

The checkbox and drag handle only exist on hover. Focus reveals a ring but — as described — not the checkbox, so a keyboard user can focus a row and has no visible way to select it. On touch there's no hover at all.

**Recommend:** focus reveals the same chrome as hover (one shared `:is(:hover, :focus-within)` rule); reserve the checkbox's 20px column so its appearance never shifts the title (or overlay it on the status ring's slot); and give touch long-press → selection mode. Drag needs a keyboard path regardless: a "Move to…" item in the row's action menu that lists statuses, because drag-and-drop across groups is the only mechanism for status change right now.

### 5. One accent, four meanings

#5e6ad2 is doing active nav, selection tint, focus ring, and bulk-bar emphasis. A selected row and a focused row can then look nearly identical, which is exactly the pair that must never be confusable during keyboard multi-select.

**Recommend:** keep the accent for **selection only**. Use a neutral, higher-contrast ring (or a doubled ring) for focus, and give the active nav item a non-color cue as well — a 2px left rule or weight change — since "subtle" active states are the first thing to disappear under glare, low vision, or a bad panel.

### 6. Empty-group headers need to earn their space differently

Keeping the header is right; keeping it at full visual weight with a count is not. An empty group should be visually demoted — no count, muted label, and the "No issues" line as part of the header band rather than a 32px row that looks clickable but isn't. Otherwise the list has dead zones that read as loading failures.

### 7. Metadata has no collapse priority

Four right-aligned 11px items (labels, project, avatar, date) will not fit on a 1280px window with a long title. Define the order: drop the date first, then project, then labels; never drop the avatar. Also give "3d" a title-attribute absolute date, and check that #8a8f98 on #0f1011 holds at 11px — it's ~5.9:1, which passes AA, but 11px at that contrast is at the edge of comfortable for extended scanning. I'd nudge it toward #9aa0aa and keep the muted hierarchy through size, not just color.

### 8. Sidebar: duplicate labels and a mixed-purpose group

"Projects / Views / Issues" appear under both Workspace and a team, and "Try: Import, Invite, Cycles, GitHub" mixes onboarding setup tasks into primary navigation. The duplication is defensible (team-scoped vs workspace-scoped) but only if the team context is visually present — the team name should be the group's header, not implied. "Try" items are one-time setup, not navigation; they should live in a dismissible footer block or settings, and they should disappear once completed.

### 9. Smaller things

- Sticky group headers need a 1px bottom border and a slight backdrop, and must sit above row hover states but below the bulk bar (z-index order: row < header < bulk bar).
- Drag across groups silently changes status — show the target group highlighted on dragover and name the resulting status ("→ In Progress") so the mutation is legible before drop.
- `Cmd+A` must select only the visible/filtered set, and the bulk bar should say "6 of 33 selected" so scope is never in doubt.
- The ID column in 11px mono will truncate long team keys (`ENG-` vs `PLATFORM-`). Set a fixed-width column and truncate from the left, or right-align within a fixed track so titles stay on one axis.
- Decide whether the status ring is also a control (click → status menu). If yes, it needs a hit target larger than 12px and a focusable name; at 32px rows, the ring is the natural target.
- Reduce-motion: the bulk bar's entrance should fade, not slide, under `prefers-reduced-motion`.

## Summary

Fix the tab/filter/grouping semantics first — that's the only item that affects whether users trust the screen. Then close the keyboard and touch gap (checkbox on focus, move-to menu), separate focus from selection in color, and clean up the bulk bar's verbs. Everything else is polish on an already well-made surface.
