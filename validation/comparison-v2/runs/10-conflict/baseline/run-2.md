# Resolving the request: denser table, bigger targets, still clean

## 1. Name the conflict before designing

The three asks as written cannot all be satisfied by the same number. Row height, text size and icon button size all move in the same direction: making rows *denser* means less vertical space per row, which shrinks the space available for targets; making targets *bigger* eats vertical space, which makes the table less dense. "Keep it clean" is the constraint that stops us from solving this by adding chrome (borders, dividers, extra buttons, toolbars), which is the usual escape hatch.

So the real task is not "pick a row height." It is to find which of the three variables is actually negotiable, and it usually isn't the one the user named.

**Key reframe: density and target size are different measurements.** The user is conflating "how many rows fit" with "how big is the thing I have to hit." Once you separate visual size from hit area, most of the conflict dissolves:

- **Density** is a function of row pitch and type size.
- **Target size** is a function of the interactive area, not the painted area.
- **Cleanliness** is a function of visual weight per row, not of how much invisible padding exists.

A target can be 44px tall while looking 16px tall. Users judge a table by what they see; fingers and cursors judge it by where it responds.

## 2. What I'd actually change

### Row height: 40px → 32px (desktop) / 36px (tablet)

- 32px is the practical floor for a data table with 13px text: 13px cap height plus ~9–10px of breathing room reads as tight but not cramped, and it yields roughly 25% more rows in the same viewport.
- Do not go below 32px. Under that, the eye stops being able to track a row horizontally across columns, and zebra striping or hairlines become mandatory to compensate — which directly violates "keep it clean."
- On tablet, 36px. This is a deliberate fork, not a compromise: tablet rows are read with a finger nearby and the viewport is shorter, so the cost of losing two rows is lower than the cost of a mis-tap.

### Text: keep 13px, tighten the line box

Resist the urge to drop to 12px to buy density. At 12px, a data table with numeric columns becomes a squint test, and the perceived quality drop is bigger than the two extra rows are worth. Get the density from padding instead of from type. Set the line-height to something tight (1.2) so the text block is 16px inside a 32px row, leaving 8px top and bottom — visually calm, and cheap.

If the user pushes hard on more rows, that's the moment to offer 12px *plus* a density toggle (§4), not to silently shrink type.

### Row actions: separate the painted icon from the hit area

This is the heart of the fix.

- **Visual:** keep the 24px icon container. Don't grow the glyph — a 24px icon at 32px row height already fills 75% of the row, and growing it is what makes tables look cluttered.
- **Interactive:** expand the hit area to **40 × 40px minimum** via padding or a pseudo-element, allowed to overflow the cell and the row boundary. In CSS this is a `::after` with `position: absolute; inset: -8px;` or padding on the button with a negative margin so layout doesn't shift.
- Because the hit areas of adjacent row actions would then be 40px tall inside a 32px row, they overlap neighbouring rows. **Resolve this by giving the action column its own slightly taller visual lane only on hover/focus**, or by inset-shifting the hit area so it stays within the row (e.g. 32px tall × 40px wide). 32px of vertical hit area is acceptable — it clears the 24px minimum for WCAG 2.2 AA (Target Size, 2.5.8) and is well within reach on tablet if the horizontal target is generous.

**Recommended concrete spec:**

| Token | Desktop | Tablet |
|---|---|---|
| Row height | 32px | 36px |
| Body text | 13px / 1.2 | 13px / 1.2 |
| Header text | 12px, 500 weight, uppercase optional | same |
| Cell horizontal padding | 12px | 16px |
| Row action visual | 24px icon, 0 background | 24px icon |
| Row action hit area | 32px × 40px | 40px × 40px |
| Row action gap | 4px | 8px |
| Divider | none; hairline only between groups | none |

### "Keep it clean" — the part that actually needs a decision

Density done wrong looks cheap; the difference is almost never the row height, it's the ornament. Rules I'd hold:

1. **No vertical column borders.** Let alignment do the work.
2. **One hairline per grouped section, not per row.** If row tracking becomes hard at 32px, use a very light zebra fill (2–3% opacity) instead of lines — lower visual noise than a grid.
3. **Never show row actions at rest.** They appear on row hover and on keyboard focus, replacing nothing. This is the single biggest cleanliness win, and it also removes the pressure to shrink icons, because the resting table has no icon column competing for attention.
4. **On tablet there is no hover**, so actions must be always visible there — accept the slightly denser look on tablet rather than hiding them behind a tap-to-reveal (which would violate the "bigger targets" ask in spirit: a two-step interaction is a smaller effective target, not a larger one).
5. **Align numbers right, text left, and stop there.** No mid-cell icons, badges or colour except one semantic status column if it already exists.

## 3. What I'd tell the user

Not a lecture on tradeoffs — a concrete proposal with the conflict named once, then resolved:

> "Denser rows and bigger targets pull in opposite directions, so I've split them: rows go from 40px to 32px (about 25% more visible), and the row-action hit area grows from 24px to 40px even though the icons stay the same size. On tablet rows stay at 36px and actions get 40×40. Nothing new is added visually — actions still only appear on hover on desktop — so it gets tighter without getting busier. If you need still more rows, the next lever is a compact/comfortable density switch rather than shrinking type below 13px."

This is honest about the conflict, gives them something measurable in all three directions, and puts a clear boundary on the one thing I won't do (12px type by default), with a path if they insist.

## 4. Escape hatch if they want more

Ship a **density toggle** (Comfortable / Compact) rather than guessing:

- Comfortable = 40px rows, 13px text, 40px targets.
- Compact = 32px rows, 13px text, 32×40px targets.
- Persist per user, default by breakpoint (desktop → Compact, tablet → Comfortable).

This respects that "denser" is a preference, not a fixed requirement, and it avoids a fight over a single number. It costs one control, placed in the table toolbar where a table-level setting belongs — not buried in app settings, and not as a per-row affordance.

## 5. Risks and how I'd de-risk

- **Mis-taps on tablet from 36px rows.** Test the action row on the smallest supported tablet width with the largest supported text size. If misses cluster, raise tablet rows to 40px and accept it.
- **Row tracking at 32px.** Check a 20-row scroll with the widest column set: can the eye follow a row across five columns without a divider? If not, add zebra, not borders.
- **Hover-only actions on touch.** Ensure the tablet breakpoint uses "always visible," driven by pointer capability (`any-pointer: coarse`), not viewport width alone — a small window on a tablet is still a tablet.
- **Density toggle becoming a settings graveyard.** One flag, two values, no per-column or per-page overrides.

**Net effect:** ~25% more rows, hit areas up from 24px to 40px, no new visual elements, and a defensible boundary on type size.
