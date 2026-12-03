# Denser, bigger, cleaner — the data table

**Mode:** Repair · **Zoom:** Z2–Z3 (table component) · **Domain:** interaction + accessibility

## What is actually in conflict

The prompt bundles one false conflict and one real one.

- **False — "denser" vs "bigger targets."** Density is rows per screen. Target size is hit area. They only feel like the same number because the current design expresses both as row height. They can be set independently.
- **Real — 44px targets cannot live in 40px rows.** A 44px hit box centred in a 40px row extends 2px past each edge, so the action targets in adjacent rows overlap by 4px. The top 4px of a row then fires the button in the row above. *Derived: 44 − 40 = 4px overlap.*
- **Real — "bigger" vs "clean."** More target area per row usually means more ink. The exit is **fewer targets**, not smaller ones.

A third trap: buying rows by dropping type below 13px or cutting line-height. That trades comprehension for row count and collapses at 200% zoom.

## Findings

| # | Observation | Severity | Confidence |
|---|---|---|---|
| F1 | Placing 44px targets on the current 40px pitch produces a 4px vertical overlap between adjacent row actions → wrong-row activation. | S2 | 3 (derived) |
| F2 | Row actions are 24×24, so the tablet path fails the 44px touch floor (WCAG 2.5.5 / HIG). | S2 | 3 (observed) |
| F3 | If action visibility depends on hover, touch and keyboard users cannot reach it (TBL-12). | S2 | 1 (verify) |

## The decision

Two density modes, hit box decoupled from the visible icon, row actions consolidated.

| | Compact (pointer) | Default (pointer) | Touch (coarse) |
|---|---|---|---|
| Row height | 32 | **36** | **46** |
| Type | 13 | 13 | 14 |
| Icon | 16 | 16 | 20 |
| Visible button | 24 | 24 | 32 |
| Hit area | 28 | **32** | **44** |
| Cell padding-x | 8 | 10 | 12 |
| Rows per 864px | 27 | 24 | 18 |

Today: 40px rows → 21 rows. Default mode gives **+14% rows**; compact gives **+28%**. Target area goes 576 → 1,024px² (**+78%**) on pointer and → 1,936px² (**+236%**) on touch.

Touch mode shows fewer rows than today (21 → 18). That is the price of a 44px target and it is not negotiable — the constraint hierarchy puts accessibility above efficiency. Recover relevance on tablet by dropping two low-priority columns (TBL-10), not by shrinking the target.

## Three moves

1. **Decouple the visual from the hit box.** Keep the 24px glyph; put a transparent `::after` at −4px (pointer) or −6px (touch). The table looks the same or tighter while the target grows. The focus ring stays on the visual box (24 + 4 = 28 ≤ 32 row).
2. **Fewer targets, bigger.** Replace three 24px row buttons with one 32px overflow menu plus at most one inline primary action. Interactive ink falls 1,728 → 1,024px² (**−41%**) while each remaining target grows **+78%**. Cleaner and bigger from the same edit.
3. **Buy density from chrome, not type.** 40 → 36 rows comes from 8–10px cell padding, one hairline divider, no zebra, no vertical rules, no outer card border. Type stays 13px.

## Spec details

- **Type:** 13px body / 500 header; `tabular-nums`, numerics right-aligned; status as dot + text, never colour alone.
- **Header:** 36px, sticky, opaque surface, 12px medium, sentence case, sort arrow + `aria-sort`.
- **Separators:** 1px at 8% foreground via inset shadow (no 1px layout drift); header rule at 16%.
- **Actions:** one "More actions" button per row, `aria-label` naming the row; visible on hover **and** `focus-within`; always visible on coarse pointers.
- **Selection:** 16px checkbox with 24px hit; tri-state header; bulk bar replaces the toolbar without shifting rows.
- **States:** default, hover, focus-within, selected, loading skeleton rows, empty, error row.
- **Overflow:** row link on the identifier cell only — never nest the row link and the action button.

## Do not

- Put 44px targets on 40px pitch.
- Shrink to 12px type or 1.3 leading to win rows.
- Strip every divider from a comparison table; horizontal scanning collapses.
- Leave row actions hover-only (fails touch and keyboard).
- Use viewport width to pick touch mode; use input capability.

## Implementation

```css
.tbl {
  --row-h: 36px; --cell-x: 10px;
  --icon: 16px;  --btn: 24px; --hit: 32px;
  --fs: 13px;
  --line: color-mix(in srgb, currentColor 8%, transparent);
}
@media (pointer: coarse) and (hover: none) {
  .tbl { --row-h: 46px; --cell-x: 12px;
         --icon: 20px; --btn: 32px; --hit: 44px; --fs: 14px; }
}

.tbl td {
  height: var(--row-h);
  padding-block: 0;
  padding-inline: var(--cell-x);
  font-size: var(--fs);
}
.tbl tr + tr td { box-shadow: inset 0 1px 0 var(--line); }
.tbl thead th {
  position: sticky; top: 0; z-index: 1;
  height: 36px; background: var(--surface);
}

.icon-btn {
  position: relative;
  inline-size: var(--btn); block-size: var(--btn);
  display: inline-grid; place-items: center;
  border-radius: 4px; background: transparent;
}
.icon-btn > svg { inline-size: var(--icon); block-size: var(--icon); }
.icon-btn::after {                 /* hit area, not layout */
  content: ""; position: absolute;
  inset: calc((var(--btn) - var(--hit)) / 2);
}
.icon-btn:focus-visible { outline: 2px solid var(--focus); outline-offset: 2px; }

.tbl tr:hover .row-actions,
.tbl tr:focus-within .row-actions { opacity: 1; }
@media (pointer: coarse) { .tbl .row-actions { opacity: 1; } }
```

## Acceptance

- At 1440×900, ≥23 data rows visible in default mode, ≥26 in compact.
- Every action hit box ≥44×44 under `pointer: coarse`, ≥32×32 otherwise.
- Adjacent hit boxes never overlap: `row-h − hit ≥ 0` (4px pointer, 2px touch).
- Row actions reachable by Tab, visible on focus, present with no hover.
- Focus ring fully visible inside the row; nothing clipped by `overflow: hidden`.
- Grayscale hierarchy survives; status reads as icon + text.
- Toggling density preserves scroll, selection, and sort.

## Verify

Coarse-pointer detection on the actual tablet hardware; whether the row itself is clickable (nesting risk); ring clipping in the actions cell; screen-reader announcement of the per-row menu.
