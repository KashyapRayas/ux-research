# Quick critique — "Create project" form footer

**Scope and limits:** judged from the spec, not a rendering. Hover, focus-visible, loading, disabled, and the actual indigo value cannot be verified here; the two Verify items below give the test. Desktop 32px is a legitimate dense-control default — this is not a "make it bigger everywhere" note.

## What works

- **One filled, one ghost.** Exactly one primary action, and the ghost Cancel does not compete with it. This passes the squint test — one obvious next action (BTN-01, BTN-03). Ghost is the right weight for the escape hatch; an outline Cancel would have added a second bordered object beside the primary.
- **32px and 6px radius** are inside the pointer-first band (28/32/36/40; 4–6px controls), and 14px label is the correct default UI size.
- **White on indigo** is likely fine: a typical indigo-600 lands around 6:1. *Verify:* measure your actual token against #FFF; a lighter indigo-400/500 can drop under 4.5:1.
- **Side-by-side, Cancel left, Submit right** matches footer reading order and platform expectation.

## The one thing that matters most

**Mobile keeps the 32px height.** That is a thumb target on the action the entire form exists to produce — and it sits a few pixels from Cancel, whose outcome is the opposite (commit vs. discard). Two undersized, adjacent targets with opposite consequences is the worst pairing in the footer. 32px clears WCAG 2.2's 24px floor, so this is not a compliance failure; it is a motor and mis-tap failure under the 44px touch default (BTN-04, A11Y-02).

Root cause: a desktop control height inherited into a touch context rather than decided for one. Fixing the height without addressing the pairing (though — two 44px buttons side by side at 320px get cramped) leaves half the problem.

## The next fix

**"Submit" names the mechanism; it should name the outcome.** Change to **"Create project"** (BTN-02). It costs nothing, removes the ambiguity of *submit what, to where*, and echoes the form title so the button confirms which form is being committed. This is the highest comprehension gain per character in the whole footer.

## Corrected specification

### Desktop (pointer)

| | Submit | Cancel |
|---|---|---|
| Style | Filled, indigo | Ghost (no fill, no border at rest) |
| Label | **Create project** | Cancel |
| Height | 32px | 32px |
| Padding | 16px inline | 12px inline |
| Type | 14px / 20px, weight 500, #FFF | 14px / 20px, weight 500, neutral-700 |
| Radius | 6px | 6px |
| Min width | 64px | 64px |

- Order: `Cancel` then `Create project`; gap 8px between them.
- Submit is the only filled object in the footer region.
- Both are real `<button>` elements; Submit is `type="submit"` inside the form.

### Mobile (touch, ≤640px or `pointer: coarse`)

- **Height 48px for Submit, 44px for Cancel** (minimum acceptable: 44px both).
- **Stack full-width, Submit at the bottom:** Create project (48px, filled) below, Cancel (44px, ghost) above it, 12px gap. Bottom placement puts the primary in the thumb zone and removes the side-by-side mis-tap adjacency.
- Gap to the last field: ≥24px. Respect `env(safe-area-inset-bottom)`.
- Label 15px; keep 6px radius.
- Acceptable alternative: side-by-side at 50/50, both 44px, 12px gap — only if it survives 320px without clipping.

### States (both breakpoints)

- **Hover:** Submit +1 surface step; Cancel gains a faint neutral surface, no border.
- **Active:** −1 step or `scale(0.98)`, distinct from hover.
- **Focus-visible:** 2px ring, 2px offset, ≥3:1 against the indigo and the page (BTN-10). Test both buttons — a ring tuned for the page background often vanishes on the filled one.
- **Loading:** label swaps to a 14px spinner, width locked, `aria-busy="true"`, click suppressed to block double submit, focus retained (BTN-06).
- **Disabled:** do not use it as validation. Keep Submit enabled and validate on submit with inline errors (BTN-05).

### Acceptance

1. Measure hit areas: ≥44×44 on touch, ≥24×24 on pointer.
2. Tab order reaches Cancel before Create project, and the focus ring is visible on both.
3. Trigger submit twice fast: one request, no width jump.
4. Grayscale: Submit is still obviously dominant by fill alone.
5. At 320px, "Create project" at +40% expansion (e.g. German) neither clips nor wraps to two lines.

## Residual risk (worth one more look)

Cancel on a half-filled create form discards the typed name and description with no guard. Loss aversion says never lose input: either confirm when the form is dirty ("Discard draft?") or autosave a draft and make Cancel reversible. Not a button-styling defect, but it is the second-most expensive thing in this footer after the mobile target height.
