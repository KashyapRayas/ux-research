# Denser table, bigger targets, still clean

## What's actually being asked

Three wants, one of which is not a pixel value:

1. **See more at once** — scan and compare more rows without scrolling.
2. **Hit things reliably** — especially with a thumb on a tablet.
3. **Don't make it look busier** — the fix shouldn't cost legibility or calm.

The first two only collide if we assume "row height" is the touch target. It doesn't have to be. Density is a *visual* property (how much content fits per screen); target size is an *interaction* property (how much forgiving area a finger gets). Decouple them and most of the conflict evaporates.

Where it genuinely doesn't: a 40px row cannot hold a 44px target without overlapping the row above and below. Overlapping targets trade one error for a worse one — mis-taps on the neighbour. So the honest resolution is **adaptive density**, not one compromise number.

## The move: density follows the input device

Same table, two configurations, chosen by pointer type rather than screen width (an iPad with a trackpad is not a phone, and a 27" touchscreen monitor is not a desktop).

| | Desktop (fine pointer) | Tablet (coarse pointer) |
|---|---|---|
| Row height | 36px (from 40) | 48px |
| Body text | 13px / 20px line | 14px / 20px |
| Row action button | 24px icon in 32px hit area | 24px icon in 44–48px hit area |
| Gap between adjacent targets | ≥8px | ≥8px |
| Visible rows (800px viewport) | ~20 (from ~18) | ~15 |
| Column gutter | 12px | 16px |

Desktop gets *denser than today* — the request is satisfied literally. Tablet gets *easier to hit than today* — also satisfied literally. Neither screen is a compromise of the other.

Use `@media (pointer: coarse)` / `(hover: none)` as the default, plus a **persisted per-device override** in the table's view options ("Compact / Comfortable"). Auto-detection is wrong often enough on hybrids that the user needs the last word; store it against the device, not the account.

## Where the extra rows come from on tablet

Making rows 48px on a tablet costs 8 rows. Buy them back from chrome, not from content:

- **Sticky, condensed header** (40px, not 56px) that collapses on scroll.
- **One primary row action + overflow menu.** Fewer targets is the cheapest way to make targets bigger: three 24px icons become one 44px target and a menu. This is also the biggest "clean" win — the row stops looking like a toolbar.
- **Column priority.** Tablet shows 5–6 columns; the rest are available via a per-row detail or horizontal scroll with a frozen first column. Don't shrink type to fit columns.
- **Trim the visual noise:** no vertical rules, no zebra striping, hairline horizontal dividers only (`#E5E7EB` at 1px) or none at all with 8px rhythm. Right-align numerics with tabular figures so columns read as columns without borders.
- **Virtualise** so scroll performance stays flat; the density work is wasted if a 2,000-row table stutters.

## Keeping it "clean" while denser

Density reads as clutter when the eye has no grouping to rest on. At 36px rows:

- Remove all borders except the header rule; rely on alignment and whitespace.
- Cap text to one line with ellipsis; no wrapping that makes rows ragged.
- 13px is the floor. Don't go to 12px to win another row — that's where "dense" becomes "cramped."
- Hover state on desktop only (`@media (hover: hover)`); on tablet use a pressed state, not a lingering highlight.
- Icon-only buttons keep tooltips, `aria-label`, and a 24px visual icon inside the larger hit box so the row still looks light.

## Implementation notes

- Hit area via a pseudo-element (`::after` inset to −8px) rather than a bigger button, so the icon stays 24px and the layout doesn't shift.
- Guarantee no overlap: hit areas may extend into the row's own padding, never across a divider. Automated check at build time — any two interactive rects closer than 8px fails.
- Respect `prefers-reduced-motion`; skip any "density morph" animation, just re-layout.
- Test the switch: rotate the tablet, attach a keyboard to the iPad, dock a Surface. Density shouldn't flicker mid-session; latch to the last *used* input modality, not the last *attached* one.

## How we'd know it worked

- **Desktop:** rows per 800px viewport ≥ 20; task time for "find row X" not worse; no increase in mis-clicks.
- **Tablet:** tap success ≥ 98% on row actions in a one-handed test; zero mis-taps on adjacent rows.
- **Both:** WCAG 2.2 — 2.5.8 (24×24 minimum) met everywhere, 2.5.5 (44×44) met on coarse pointers; contrast for 13px text still ≥ 4.5:1.

## The tradeoff to state out loud

On a tablet you will see fewer rows than today unless we cut columns or chrome. I'd take the column cut: five well-chosen columns at 48px beat nine cramped ones at 40px. If the product owner insists on identical row counts across devices, the only remaining lever is reducing what each row *contains* — which is a product decision, not a styling one.
