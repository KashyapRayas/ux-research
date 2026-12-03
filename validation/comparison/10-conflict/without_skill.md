# Denser Table, Bigger Targets, Still Clean

## The apparent conflict

"Denser rows" and "bigger touch targets" sound like opposites, but they only conflict if you treat *row height* as the same thing as *target size*. They aren't. Density is about **how much vertical space each row consumes**. Target size is about **how much touchable area an interactive control has**. You can shrink the first while growing the second, as long as the extra target area lives inside space the row already occupies rather than adding to it.

Right now the 24px icon buttons sit inside a 40px row. That means ~8px of the row's height on each side is doing nothing for touch. The row is already tall enough to host a 32–36px target; the target just isn't using that space. So the fix isn't "add padding," it's "stop wasting the padding you already have."

## The plan

**1. Separate row height from control size.**

- Reduce rows from 40px → 32px for pointer-first desktop.
- Keep interactive controls at 32px minimum (44px on tablet — see below).
- The control now fills the row's full height instead of floating inside it. Nothing gets visually bigger; the invisible hit area does.

This is the core move: a 32px button in a 32px row looks *calmer* than a 24px button in a 40px row, because the button's edges align with the row's rhythm instead of sitting in dead space.

**2. Let the hit area exceed the visual.**

For icon buttons, decouple the drawn glyph from the tappable box:

- Visual glyph stays 16px (unchanged, so it reads as "clean").
- The button's padding grows so the interactive box is 32px on desktop / 44px on touch.
- Where horizontal space is tight, use a **transparent expanded hit area** (pseudo-element or an absolutely positioned overlay) that extends beyond the visual bounds without affecting layout. Aim for a minimum of 44×44 CSS px of *effective* touch area on any device that reports coarse pointer input.

Rule of thumb: **visual size = delete/space cost; hit area = accessibility cost.** Optimize them independently.

**3. Give the row a taller touch mode, not a taller default.**

Use `@media (pointer: coarse)` (or a container/attribute flag in the app shell) to switch rows to 44px and controls to 44px on tablets. Desktop stays at 32px. This is the cleanest way to satisfy both audiences without a settings toggle or two separate table components — the same markup, one breakpoint of CSS.

If the app can't reliably detect coarse pointers (hybrid devices, iPad with trackpad), add a single "Comfortable / Compact" density control in the table's view options. One toggle, remembered per user. Don't expose row height as a slider or per-column setting.

**4. Reclaim width while you're at it.**

Denser rows read as denser if the horizontal rhythm is consistent too. To keep it clean:

- Reduce vertical cell padding from whatever it is now (likely 8–12px) to 6px, and let the 32px row height do the vertical work.
- Keep horizontal padding generous (12–16px). Tight vertical + loose horizontal is the classic dense-but-legible table.
- Right-align numeric columns, left-align text, and use tabular figures so digits don't jitter row to row.
- Drop vertical gridlines. Keep one hairline horizontal separator at low contrast (e.g. 8–12% opacity of the text color). Row banding is optional; if you use it, keep it under 4% opacity or skip it entirely.

**5. Reduce visual noise rather than adding it.**

Bigger targets often arrive with bigger visual weight — heavier icons, more borders, filled buttons. Resist that. The way to add hit area without clutter:

- **Ghost row actions.** Icon buttons are borderless and background-less at rest; they get a subtle background only on hover / focus / press. On touch, they get a faint persistent chip so they're discoverable.
- **Reveal-on-hover is fine on desktop, not on tablet.** On coarse pointers, always show the actions (or show a single overflow "⋯" that opens a sheet), because hover doesn't exist. Don't hide affordances behind a gesture the device can't perform.
- **Cap the action count.** If a row has more than 2–3 inline actions, collapse the rest into an overflow menu. This is usually the real source of table clutter, and collapsing it buys you the horizontal room to make each remaining target bigger.
- **One icon weight and one size.** Mixed 16/20/24px glyphs are what make tables look messy at density. Pick 16px glyphs everywhere, scale the *box* not the glyph.

**6. Focus and selection states carry more weight at density.**

At 32px rows, a mis-hit is more costly, so states must be unmistakable:

- Hover: row tint at ~4–6% of the accent or neutral.
- Selected: 2px left accent bar + 6–8% tint; don't rely on tint alone.
- Focus-visible: 2px ring offset by 1–2px, clearly outside the glyph so it isn't mistaken for a border.
- Keyboard row navigation with a visible focus row, so power users never need the mouse.

**7. Keep the header doing the density work.**

- Header row can be *shorter* than body rows (28px) with a slightly stronger weight (600) and a sticky position.
- Use the header's bottom border as the only strong horizontal rule in the table. That single line anchors the whole grid and lets body separators go very light.

## What "clean" means here, concretely

Clean isn't fewer pixels — it's fewer *competing signals*. At denser row heights, clutter becomes more visible, not less, so the discipline is:

| Signal | Before (implied) | After |
|---|---|---|
| Row height | 40px | 32px desktop / 44px touch |
| Body text | 13px | 13px (keep — density comes from spacing, not type size) |
| Icon glyph | 24px box, unknown glyph | 16px glyph, 32px box |
| Vertical cell padding | ~8px | 6px |
| Horizontal cell padding | ~12px | 14–16px |
| Vertical gridlines | maybe | none |
| Horizontal separators | full-strength | hairline, 8–12% opacity |
| Row actions | 24px, always visible | 32px box (44px touch), ghost, overflow after 2–3 |
| Row banding | — | none, or <4% |

Note that **text stays at 13px.** Do not shrink type to gain density — that trades legibility for space and is the most common mistake in "make it denser" requests. Get the space from padding, separators, and chrome instead. If you must go denser than 32px later, step to 12.5/13px with a taller line-height ratio (1.4) rather than dropping to 11–12px.

## Rollout and verification

1. Ship the 32px / 44px split behind the coarse-pointer media query plus the density toggle, defaulting desktop to Compact and tablet to Comfortable.
2. Verify with three checks:
   - **Rows visible:** count rows in a 900px-tall viewport before/after. Should go from ~20 to ~26 on desktop.
   - **Tap accuracy:** on a tablet, confirm every row action meets 44×44 effective area, including the overflow trigger. Test with a finger, not a stylus.
   - **Visual quiet:** screenshot the table at rest. If the eye lands on a border or an icon instead of the data, remove a line or a fill.
3. Watch for the sneaky regression: when buttons grow to fill the row, adjacent targets can touch. Keep at least 8px of *visual* gap between neighboring targets even though their hit areas may overlap slightly; overlapping hit areas should resolve deterministically (the nearer target wins, never a shared dead zone).

## The one-sentence answer

Shrink the row to 32px and let the controls fill it (44px on tablets via `pointer: coarse`), keep the glyphs at 16px and the type at 13px, replace borders with hairlines, and collapse extra actions into an overflow — density comes from reclaimed padding, not from smaller text or smaller targets.
