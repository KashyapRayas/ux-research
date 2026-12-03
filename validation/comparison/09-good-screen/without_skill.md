# Critique: Linear-style Issue List

## Verdict

This is a genuinely well-built screen — top decile of issue lists. The 32px row rhythm, the single accent, the hover-revealed checkbox, the sticky group headers with counts, and the fact that focus rings exist at all are all signs of taste and craft, not just imitation. Most of what follows is not "this is wrong," it's "this stops one step short of resolved."

The core critique: **the screen has three overlapping ways to slice the same set (tabs, status grouping, filter chips)** and **an interaction collision at the row's leading edge**. Those two things are structural. Everything else is refinement.

---

## What is genuinely good — keep these

1. **32px rows with sticky 32px headers.** Consistent vertical rhythm means scanning a 33-item list doesn't fatigue. The header height matching row height makes the sticky boundary feel native rather than bolted on.
2. **One accent, used only for selection.** Indigo appearing nowhere except state is exactly right; it makes selection legible without the accent competing with status colors.
3. **Metadata right-aligned in a single muted column.** The eye gets a clean gutter to run down. This is the correct call even though it has consequences (below).
4. **Empty groups keep their header and say "No issues."** Honest. Most teams hide empty groups and thereby hide the absence of work, which is itself information.
5. **Hover reveals affordances instead of permanently occupying 40px of gutter.** The list reads as content first, controls second.

---

## P0 — Fix before this ships

### 1. The row's leading edge is a collision site
Hover reveals *both* a checkbox and a drag handle. At a 32px row, the status ring already occupies that edge. So on hover, one of two bad things happens: either the ring shifts right (layout shift on every mouse pass, and the row you're aiming at moves), or the checkbox and drag handle stack into an 8px-wide double-target that is impossible to hit reliably.

**Fix:** checkbox replaces the status ring in place (same 16px slot, ring fades out — no layout shift), and drag becomes a *whole-row* affordance: press-and-hold on the row body, or move drag to a single handle that appears at the trailing edge where nothing else lives. Never two targets in one 16px slot.

### 2. Three slicing systems, no stated precedence
Tabs say All / Active / Backlog. Grouping is by status. Filter chips say something else again. "Backlog" exists simultaneously as a tab and a group → selecting that tab yields one group whose header is now redundant. "Active" is undefined: In Progress only, or In Progress + Todo?

**Fix:** pick one axis as the frame (grouping) and make the tabs *named saved views* rather than parallel filters — `All · Active · Backlog` becomes chips that set the status filter, and when a filter reduces the list to a single group, the group header collapses into the tab label. Also: state what "Active" means in the tab's tooltip, or rename to "In Progress + Todo."

### 3. The bulk bar's grammar is muddled
`6 selected · Archive · Cancel · Actions`

- **"Cancel" is ambiguous.** Cancel the selection, or cancel an in-flight archive? In a destructive context that ambiguity is a real cost.
- **"Actions" is a junk drawer** placed beside a destructive verb, with no visual difference in weight. Users will click the wrong one.
- **Archive has no undo path stated.** Six issues disappearing with no toast, no undo, no confirmation. Archive is semantically soft but *perceptually* destructive — the row is gone.
- The bar is centered at the bottom, which means it **covers the last 1–2 rows** exactly when the user is working at the bottom of the list.

**Fix:** `6 selected` `[Archive]` `[⋯]` `[×]`, with Archive de-emphasized (not filled accent — it's not the primary action, selection is), a live-region announcement on selection change, `Esc` bound to clear, `⌘Z`/toast undo after archive, and `padding-bottom: 72px` added to the list container whenever the bar is mounted so nothing is occluded.

### 4. No search, no select-all, no priority
- A 33-item list with a filter icon but **no search field or ⌘K** means finding "that auth bug" is a scroll.
- Group headers show counts (`In Progress 5`) but the count isn't an affordance. In Linear the header selects the group. Clicking 5 should select those 5.
- **Priority is absent from the row.** It's a primary sort and filter dimension in every issue tracker; omitting it forces users to open issues to triage, which defeats the screen's purpose.

**Fix:** search in the header (or bind ⌘K), make group headers clickable to select-all-in-group, and add priority between the status ring and the ID — same 16px slot family, muted until hover.

---

## P1 — Should fix

### 5. Hover-only drag is keyboard- and touch-inaccessible
Anything that only appears on hover does not exist for keyboard users, and does not exist at all on touch. If manual ordering within a group is meaningful (and a drag handle implies it is), it needs a keyboard path: focus row → `⌥↑/⌥↓`, or a "Move to…" item in the row's context menu. Also decide: if the list is sorted by priority or date, dragging is a lie — the handle should only appear when sort is Manual.

### 6. Focus ring vs. selection tint will be indistinguishable
Selection uses an accent tint; the focus ring is the accent. On a selected row, an accent ring on an accent-tinted background drops below 3:1 and the two states merge. Keyboard users then can't tell where they are.

**Fix:** define a four-state matrix explicitly — *hover*, *selected*, *focused*, *selected+focused* — with the combined state using an inset 2px accent ring **plus** a 1px inner white-ish keyline, or a focus treatment that shifts to a lighter accent (`#7c86e0`). Write this as a table; otherwise it gets implemented as three states and the fourth is discovered in QA.

### 7. Accent fails contrast for small text
`#5e6ad2` on `#151618` is ≈ **3.9:1** — below AA (4.5:1) for the 11–13px text sizes in use. Fine for borders, rings, and 3:1 non-text UI; **not** fine for counts, chips labels, or links. If the tinted selection state puts accent-colored text on the tint, that's worse.

**Fix:** keep `#5e6ad2` for fills and rings; introduce a lightened accent for any text (`#8b93e8`, ~6:1). `#8a8f98` on `#0f1011` measures ≈5.8:1 and is fine — but at 11px with a light weight it *reads* thin on OLED; consider 12px or a 450–500 weight for metadata.

### 8. Eight things crammed into one 11px right-aligned column
Labels + project + avatar + date, all at 11px, all right-aligned, each of variable width. The result is a ragged left edge on the metadata block, so there's no scannable column — just noise that happens to end at the same right margin. And `ENG-1234` at 11px is genuinely hard to read.

**Fix:** pick a fixed order and fixed slots (project · date · avatar, with labels moved to the row's second line only on hover/wide viewports), use `font-variant-numeric: tabular-nums` so dates don't jitter as they change, and set the ID in a monospace or tabular face. Right-aligning relative dates is correct; right-aligning variable-width labels is not — truncate labels to a max width.

### 9. Sticky headers need a surface, not just a border
`rgba(255,255,255,0.08)` alone is a ~1.6:1 hairline. As content scrolls beneath a transparent header, rows will ghost through and the group boundary stops reading as a boundary. The header needs an **opaque `#151618` fill**, the hairline, and ideally a 4–6px shadow that only appears once `scrollTop > 0`.

### 10. The sidebar's "Try" group is nav-shaped growth marketing
Import, Invite, Cycles, GitHub sit in the same visual grammar as destinations but are one-time setup tasks. They will (a) never be "active," (b) go stale the moment onboarding completes, and (c) sit permanently in the highest-value 240px of the product. Cycles and GitHub especially promise navigation and deliver a setup modal.

**Fix:** move to a single dismissible onboarding card or a "Set up" checklist that disappears at 100%. Also: `Projects` and `Views` appear twice with identical labels under different scopes — that's a real wayfinding bug. Prefix with the team name or add a scope glyph.

### 11. "Subtle" active state at 11px muted is too subtle
On a #0f1011 sidebar, a subtle background tint plus muted text is fighting the dark ground. The active item needs a second channel: a 2px accent bar on the left inset, or text bumped to `#e6e8eb` with the icon at full opacity.

---

## P2 — Polish

- **"No issues" repeated identically three times** is a wasted slot. When a filter is active, the empty group should say why (`No issues match "auth"`) and offer `Clear filter` or `+ New issue` in-place. When no filter is active, collapse the empty group entirely and show one aggregate line.
- **Cancel + Esc is redundant.** Keep `×`, bind Esc, drop the word.
- **No total count anywhere.** The header says "All issues"; it should say "All issues · 33" so the counts (5/7/21) have a sum the user can verify.
- **Filter chip row lacks a "save view" affordance** even though `Views` is in the nav. The chip row is a natural home for `Save view`.
- **Row hover should not change row height or text color** — tint only, plus the checkbox swap. Text shifting from `#e6e8eb` to `#fff` on hover creates a flicker at 32px.
- **Drag ghost and sticky headers will fight on z-index.** Specify the stack: drag ghost > bulk bar > sticky header > rows.
- **No `⌘A` / shift-click range selection** is stated. Multi-select that only works by clicking six checkboxes is a missed shortcut on a screen literally built for triage.
- **Sidebar groups have no collapse affordance.** Five groups, three of which the user will never use daily.

---

## Missing states (spec them before handoff)

| State | Current | Needs |
|---|---|---|
| Loading | not described | 6–8 skeleton rows at 32px, no spinner; header counts as `–` until resolved |
| Zero issues (fresh team) | "No issues" ×3 | single centered empty state with `Create first issue` + import path |
| No filter results | "No issues" ×N | one message + `Clear all filters`, groups hidden |
| Error / offline | not described | inline banner above the list, list stays scrolled and interactive if cached |
| Permission-denied group | not described | header + "You don't have access" rather than "No issues" (different meanings!) |
| Selection + bulk bar | bar overlays rows | list padding-bottom, live region, Esc clears |
| Long titles / long labels | not described | title truncates at 1 line with tooltip; labels truncate at 3 |
| Narrow viewport | not described | metadata collapses to avatar + date only, title keeps full width |

---

## The one-hour version

If I had an hour: swap the checkbox into the status ring's slot (no layout shift), make the group count clickable, add bottom padding when the bulk bar is up, and rewrite the bar as `6 selected · Archive · ⋯ · ×`. That fixes the two things that make it feel *almost* right and one thing that will generate a bug report in week one.

The screen's real gap isn't visual — it's that it hasn't decided whether it's a **browser** (grouping is king, headers select, search is secondary) or a **triage queue** (filters are king, bulk actions lead, priority is on the row). It's currently both, and both is why the tabs and the group headers are arguing.
