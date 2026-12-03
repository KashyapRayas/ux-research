# Denser rows, bigger targets — a resolution

## Classification

Repair · Z2–Z3 (component → region) · interaction and accessibility, with a visual consequence.

## Intake and assumptions

- **Artifact:** a data table in a pointer-first desktop app that also runs on tablets. Given: 40px rows, 13px text, 24px icon-button row actions.
- **Job (assumed):** scan and act on homogeneous records — triage/admin, high frequency, reversible actions.
- **Stakes:** low per action, high in aggregate. A mis-tap costs the wrong row.
- **Not verifiable from the brief:** contrast, current cell padding, row rules, column count, header height, surrounding chrome, and whether 24px is the only target in the row. Where these change the arithmetic, I say so.

## What is actually wrong

| | Evidence | Kind |
|---|---|---|
| Slack in the row | 40 − 24 = 16px of vertical padding, 8 above and 8 below the control | Derived |
| Target under default | 24px is the WCAG 2.5.8 floor exactly, 8px below the 32px dense-UI default (`BTN-04`) | Observed value, derived comparison |
| Two jobs, one token | `row-height` is being used as both layout rhythm and hit area | Derived |

The table is airy and the target is small **at the same time**. That is the tell: the row is not dense, and the button is not large — 16px of the row is doing nothing, while the control sits at the accessibility minimum. The problem is not a value; it is that one number is being asked to be two things.

Two facts follow, and they decide everything:

1. **Rows per viewport:** at 40px pitch plus a 1px rule, an 800px table region holds 18 rows. At 32px it holds 24. At 40px it holds 19.
2. **Maximum inline target:** a target in a row can never be taller than the row pitch without overlapping its neighbour. At 40px pitch the ceiling is 40; at 32px it is 32. A 44px target in a 40px row overlaps the row above by 4px — the top of one row's button sits over the previous row. That is a wrong-row tap, not a near miss.

## The trade-off, stated honestly

The trade is not *rows versus targets*. It is **one-tap per-row actions versus rows**.

At 40/24 the row already contains 16px of padding that buys nothing. Spend that slack on the target and both numbers improve: 32px rows, 32px targets, 8px less per row and 8px more per button. Nothing is traded because nothing useful was there.

Once the padding is gone, the next pixel must come from the target or from the row's *ownership* of the target. That is the only real cost, and it is the one to price.

## The constraint that decides it

**Hit areas in the same column may not overlap, so an inline target's height is capped by the row pitch. Target size is tier 1 (accessibility); density is tier 3 (efficiency).** Density therefore may never be bought with target height — only with padding, chrome, and placement.

That single rule rejects three of the four obvious answers and forces the fourth:

- **40px rows + 44px inline buttons** — 4px overlap, wrong-row taps. Rejected by physics, not taste.
- **48px rows + 44px buttons** — accessible, but the opposite of the request.
- **36px rows + 36px buttons** — splitting the difference. No principle selects 36, and it still misses the touch guidance.
- **A density toggle alone** — leaves the 24px default, so the common case still fails.

## The resolution

Split the token, then stop making the row own the target on touch.

1. `--row-h` and `--hit` become separate tokens with one invariant: **an inline hit area is never taller than its row**.
2. **Pointer (hover-capable):** 32px rows, 32×32 inline targets. The 8px of padding becomes button. Rows −20%, targets +33%, same total height. Density and target size move in the same direction.
3. **Touch (no hover):** 40px rows with **no inline controls**. The row is the target — 40px × full width, far easier to acquire than a 44px square. Discrete actions move to a 44–48px action row in the row sheet and a 44px bulk bar. You cannot fit a 44px button in a 40px row, so the button leaves the row.
4. **Remaining density comes from chrome and rules**, which cost no target at all: no per-row rules (−1px/row), one separator per 8 rows, filters merged into the toolbar, tighter header/footer.

No side is conceded. Density wins everywhere it does not touch a hit area; the target wins only where overlap is physically unavoidable.

## Spec

### Pointer — fine, hover

| Property | Value |
|---|---|
| Row pitch | 32px |
| Header | 32px, sticky, opaque, 500 weight |
| Cell padding | 0 vertical, 12px horizontal (16px first/last) |
| Type | 13px / 1.25, tabular numerals on numeric columns |
| Row target | Whole row (click opens) |
| Inline target | 32×32, 16px icon, one trailing overflow |
| Reveal | Opacity 0 → 1 on row hover and `:focus-within`; always in DOM (`TBL-12`) |
| Menu | 32px rows, arrows, Escape, typeahead |
| Rules | None per row; 1px separator every 8 rows |
| Rows in 800px | 24 (baseline 18) |

### Touch — coarse, no hover

| Property | Value |
|---|---|
| Row pitch | 40px; 48px in select mode |
| Header | 40px, sticky, opaque |
| Cell padding | 16px horizontal, 0 vertical |
| Type | 13px / 1.3 |
| Inline targets | None |
| Row target | Whole row (tap opens the row drawer) |
| Row actions | 48px action row at the top of the drawer, labelled, ≥44px each |
| Bulk | 44px "Select" in the toolbar → checkboxes at 44px targets in 48px rows → 56px bulk bar, "N selected", destructive separated 24px |
| Reveal | Nothing hover-dependent; 100ms pressed state |
| Rows in 800px | 19, or 20 after chrome reclaim |

### Both — the "clean"

- One accent hue; status as dot **plus** text (`COLOR-03`).
- Numbers right-aligned, tabular, consistent decimals (`TBL-02`).
- Truncate secondary columns only, tooltip on actual truncation (`TBL-09`).
- No zebra strip **and** rules **and** hover tint at once. Pick hover tint plus 8-row separators (`GEST-03`, `CRAFT-08`).
- Selection is fill + check; focus is a ring. Never the same channel.
- Density control lives in the table toolbar, persists per device class, defaults from input capability.
- 4/8 scale only; no new sizes beyond 32/40/44/48 (`SPACE-01`).

## Implementation notes

```css
:root { --row-h: 32px; --hit: 32px; --cell-px: 12px; }
@media (hover: none) and (pointer: coarse) {
  :root { --row-h: 40px; --hit: 0; --cell-px: 16px; } /* no inline targets */
}
.row { height: var(--row-h); overflow: visible; }
.cell { overflow: hidden; }              /* clip the cell, not the ring */
.row [data-hit] { inline-size: var(--hit); block-size: var(--hit); }
```

- `overflow: hidden` on the row clips focus rings — clip the cell, keep the row open (`02 §14`).
- Sticky header needs `scroll-padding-top` equal to its height so focused rows are never obscured (`A11Y`, 2.4.12).
- Icon-only overflow needs `aria-label` plus tooltip (`BTN-08`); the menu is `role="menu"`, one tab stop, arrow keys.
- The drawer preserves list context (`OVL-04`) and returns focus to the row on close.
- Hybrid: default from `(hover: none) and (pointer: coarse)`; the toolbar toggle is the escape hatch. Do not change pitch mid-gesture — that is a layout shift.

## Acceptance tests

1. **Density, pointer.** Fixed 800px table region, 200 rows: ≥24 rows fully visible. Baseline 18.
2. **Density, touch.** Same region: ≥19 rows; ≥20 after chrome is trimmed to ~220px. Baseline 18.
3. **Non-overlap.** Script `getBoundingClientRect()` over every `[data-hit]`: no two rects in the same column intersect (0px²). Touch gear: zero inline hits.
4. **Target floor.** Pointer ≥32×32; touch every discrete control ≥44×44; row target ≥40px tall × row width.
5. **Legibility held.** Computed 13px, line-height ≥16px, text ≥4.5:1, tabular numerals; the identifier column never truncates.
6. **Cleanliness budget.** Zero painted borders between rows; ≤1 icon per row (pointer), 0 (touch); one accent hue; grayscale still separates status and selection.
7. **Keyboard.** Tab reaches the overflow on every row; Enter/Space opens; Shift+F10 opens; Escape closes and returns focus; the ring is visible and unclipped on the first and last row.
8. **Touch reachability.** With a coarse pointer emulated, no control is hover-only; every action is ≤2 taps; the drawer's first action is the row's primary.
9. **Mode switch.** Toggling density preserves sort, filters, selection, and the anchored row; no jump >8px; CLS <0.1.
10. **Behavioural.** 12 participants: 30 thumb taps on the trailing control and 30 row taps each — wrong-target rate ≤2% versus the 24px baseline. Scan test: locate a named ID in 200 rows; median time ≤ baseline +10%.

## What to keep

13px type, click-to-open on the whole row, tabular numerics, the 40px comfortable option for users who want it, and hover reveal on pointer — it is the right fast path where hover exists.

## Residual risk

- **32px rows raise row-tracking error in long tables.** The no-rule + tint + 8-row separator treatment is the mitigation, but this is the one thing to watch. If test 10 fails, restore a 1px rule per row and accept 23 rows, not 24.
- **Hybrid devices.** A fine-primary machine with a touchscreen will serve 32px targets to a finger until the toggle is used. Verify on iPad + trackpad and on Surface.
- **Destructive actions.** I assumed row actions are reversible. Anything irreversible must not sit first in the sheet and needs confirm or undo (`BTN-07`, `OVL-07`); not covered here.
- **Unverified inputs.** Column count, chrome height, and contrast are unknown; row-count figures derive from an 800px region and the stated header heights.
- **I did not touch type size.** 13px is already the dense floor; 12px would fail legibility and would not buy the rows back.
