# Denser table, bigger targets — resolution

**Mode:** Repair · **Zoom:** Z2 component (table) → Z3 region · **Domain:** interaction + accessibility + visual

## Context & assumptions

- Pointer-first desktop app; tablets secondary. Assuming desktop is the majority of sessions.
- Job: scan and compare homogeneous rows, then act on one row. High frequency, low stakes per action except delete.
- 13px is within the dense-UI allowance (`TYPE-01`), so type is not the problem to solve.
- Not visible from the prompt, so treated as Verify: the actual row-action set, whether the row itself is clickable, current borders/striping, focus styles, column count, real contrast values.

## Verdict

The request is not a contradiction. It becomes one only because "row height" is being asked to carry both visual density and touch reach. Separate the two properties: row height sets density, hit area sets the motor target, and each is chosen per input modality instead of averaged. The highest-leverage fix is replacing three 24px row icons with one 44px overflow target — that makes the row denser, the target bigger, and the row cleaner simultaneously.

## The finding

**F1 — One row-height token is doing two jobs** · S2 · freq 3 · conf 3

- **Observation:** 40px rows, 13px text, and 24px action icons serve both pointer and touch from a single set of numbers.
- **Evidence:** 24px is below the 44px touch convention (WCAG 2.5.5 AAA; Apple 44pt; Material 48dp) and only meets the 24px AA minimum with spacing. A 44px hit area inside a 40px row must overlap the adjacent row by ~4px, and overlapping targets cause wrong-row taps.
- **Principle:** `TBL-03` density modes · `SPACE-03` · `A11Y-02` · `BTN-04`.
- **Impact:** any single value fails one audience — tablets get 24px targets (mis-taps, worst on delete), or desktop gets 44px rows and wastes vertical space.
- **Root cause:** token conflation. One `row-height` variable encodes two independent properties (layout rhythm and motor target).
- **Fix:** two density tokens keyed to pointer capability, with per-mode targets. Never buy density with type or hit area.

## The decision: two modes, not one compromise

| Token | Compact (`pointer: fine`) | Touch (`any-pointer: coarse`) |
|---|---|---|
| Row height | 32 | 44 |
| Header height | 32 | 40 |
| Cell padding-x | 12 (16 first/last) | 12 (16) |
| Type | 13 / 18 | 14 / 20 |
| Row action target | 32×32 (24px icon) | 44×44 (24px icon) |
| Action column | 44 | 48 |
| Body text floor | 13 | 13 |
| Default | on | auto, user-overridable |

**Why not 36px rows and 32px targets?** Because 36 is neither dense nor touchable: four extra px per row over 25 rows is 100px of nothing, and it is still 8px short of the touch floor. Averaging two constraints violates both. These values come from the spacing ladder, not invention.

**Desktop math:** an 800px table body holds 20 rows at 40px, 25 at 32px (+25%). Reclaiming a stacked filter row (~48px) and a 48→32 header (+16px) adds ~2 more. Net ~27 rows (+35%) with no reduction in type or target size.

**Tablet math:** 40→44 is 9% fewer rows. That is the price of 3.3× target area (576→1936px²). Pay it. Tablets are the secondary surface; do not tax the primary one to serve them.

## Row actions: fewer and bigger

Current: three 24px icon buttons plus 8px gaps ≈ 88px of action column, three 24px targets, three chances to mis-hit delete.

Change: one 24px "⋯" glyph in a 44px cell, 32px hit area on desktop and 44×44 on touch. The menu holds Edit / Duplicate / Delete, destructive last, behind a 1px separator and ≥8px gap.

- Targets 3 → 1 (Hick; `PERC-09` caps simultaneous pop-outs).
- Action column 88 → 44px, returning 44px to data columns.
- One glyph instead of three reads cleaner (`CRAFT-08`, remove one thing).
- Delete is no longer adjacent to a benign action (`BTN-07`).

If one action dominates (say >80% of row actions), keep that one visible and overflow only the rest — verify with telemetry first.

## What "clean" means: subtraction, not styling

- One separator system: a 1px low-contrast hairline, or none plus an 8px row gap. Never zebra + borders + hover tint together.
- No vertical gridlines; column alignment already separates.
- 8–12px horizontal cell padding, 16px at first and last columns.
- Numbers right-aligned, `tabular-nums`, consistent decimals (`TBL-02`).
- Sticky, opaque header at 12px medium, muted, sentence case.
- Truncate secondary columns with a tooltip; never the identifier (`TBL-09`).
- One accent, only for selection and focus. Status is icon + text + color.
- Row hover is a full-row tint, not per-cell borders.

## States

Default · hover (fine pointer only) · focus-visible (2px ring, 2px offset, unclipped) · active · selected (tint plus checkbox, not color alone) · disabled · loading (skeleton rows at the current mode's row height, or the table jumps) · empty · error · partial (columns pending).

Actions stay in the DOM and keyboard-reachable; on coarse pointers they are always visible, never hover-revealed (`TBL-12`).

## Responsive

- Below 768px or coarse-and-narrow: collapse to priority columns (identity, status, key metric, action). Secondary columns go behind a row expander, not silently hidden (`TBL-10`).
- 320px / 400% zoom: no two-axis scroll; the action column stays 44px.
- Density toggle lives in the existing table toolbar and persists per user. `pointer: coarse` sets the default; the user can override it (tablet + trackpad is common).

## What I deliberately did not do

- Did not shrink type below 13px. Text is the wrong place to buy density: 12px costs legibility for ~4% more rows.
- Did not split the difference at 36px rows / 32px targets.
- Did not expand hit areas with a negative-inset pseudo-element in a 40px row — vertical overlap makes wrong-row taps more likely than the small target it replaced.
- Did not add a second toolbar row for the density control.
- Did not remove the focus ring to reduce clutter.

## Acceptance

1. Desktop body shows ≥25 rows where it showed 20, at 13px, with no horizontal scroll.
2. Every interactive element is ≥24×24 on fine pointers and ≥44×44 on coarse, with ≥8px between adjacent targets and no vertical overlap.
3. The three icons are gone; delete requires opening the menu and is spatially separated from benign actions.
4. Tab reaches every row action; the focus ring is visible and not obscured by the sticky header.
5. Changing pointer emulation switches row height and target size in one step, and never drops type below 13px.
6. In grayscale, header, selection, and destructive action remain distinguishable.
7. Loading skeletons reserve the active mode's row height — no layout shift.

## Residual risk

- **Verify:** which row action dominates. If inline edit is ~90% of use, the overflow menu taxes the primary path; keep Edit visible and overflow the rest.
- **Verify:** real tablet share. Above ~40% of sessions, invest in a true touch layout (cards below 768px) rather than 44px rows alone.
- 13px on a tablet at arm's length sits at the legibility floor; test with 3–5 users over 40 before locking it in.
