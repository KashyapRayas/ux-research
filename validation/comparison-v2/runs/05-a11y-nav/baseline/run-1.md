# Accessibility pass — icon rail & page chrome

**Scope:** quick review of the left nav rail, logo, and footer text. Not a full audit — no screen-reader session, no zoom/reflow, no form or modal coverage.

**Verdict:** not shippable as-is. The rail is invisible to keyboard and assistive-tech users, and its meaning depends entirely on unlabeled glyphs plus colour. Three of the findings are blockers; the rest are one-sitting fixes.

## Findings

| # | Issue | Severity | WCAG |
|---|---|---|---|
| 1 | Rail is skipped by Tab | Blocker | 2.1.1, 2.4.3 |
| 2 | 12 icons with no accessible name | Blocker | 1.1.1, 4.1.2 |
| 3 | Logo is a clickable `div` | Blocker | 2.1.1, 4.1.2, 1.3.1 |
| 4 | Active state signalled by colour alone | High | 1.4.1 |
| 5 | Icon contrast at the 3:1 floor | High | 1.4.11 |
| 6 | Footer text 11px `#999` on white (~2.85:1) | High | 1.4.3, 1.4.4 |

### 1. Tab skips the rail — blocker
If the rail isn't reachable by keyboard, roughly a third of your users can't navigate at all. Almost always the cause is `div`s with click handlers, `tabindex="-1"`, or a container hidden from the a11y tree.

Fix: make it a real landmark with real controls.

```html
<nav aria-label="Primary">
  <ul>
    <li><a href="/dashboard" aria-current="page">…</a></li>
    <li><a href="/reports">…</a></li>
  </ul>
</nav>
```

- Use `<a href>` for navigation, `<button>` for actions. Never a clickable `div`.
- Order the DOM to match the visual order; don't reorder with CSS.
- One `<nav>` per distinct navigation set, each with its own `aria-label`.
- Give focus a visible ring at ≥3:1 against both the rail and the page (2.4.11) — a 2px offset outline is the cheapest reliable pattern. Do not remove outlines without a replacement.

### 2. Twelve unlabeled icons — blocker
An icon alone is not a name. A screen reader currently announces twelve anonymous links, and sighted users get no confirmation of what an unfamiliar glyph does. Icons are also not reliably universal — the difference between "analytics" and "reports" is not a picture.

Fix, in order of preference:
1. **Expanded rail with persistent labels.** 12 items is a lot to memorise; labels remove the guessing entirely and cost little at desktop widths.
2. If the rail must stay collapsed, add a tooltip on **hover and focus** plus an accessible name:

```html
<a href="/reports" aria-label="Reports">
  <svg aria-hidden="true" focusable="false">…</svg>
</a>
```

- Tooltips must appear on keyboard focus, not hover only, and be dismissible (1.4.13). A CSS `:hover` tooltip is not enough.
- Don't put the name in `title` alone — support is inconsistent and it never opens on touch.

### 3. Logo is a `div` with `onclick` — blocker
Not focusable, no role, no name; screen readers see decoration. If it goes home, it's a link:

```html
<a href="/" aria-label="Acme — home">
  <svg aria-hidden="true">…</svg>
</a>
```

If it's genuinely decorative, drop the handler. A click target on a non-control is a broken affordance for everyone.

### 4. Active item is blue text only — high
Colour-only state fails for colour-blind users, monochrome displays, and anyone not looking closely. Blue also collides with the hover/selected language if you use blue for both.

Fix: pair colour with at least one non-colour cue — a filled background pill, a 3px leading indicator bar, a weight change, or an icon fill swap — **and** expose it semantically with `aria-current="page"`. The semantic attribute matters more than the visual: it's what tells a screen reader "you are here."

### 5. Icon contrast at ~3:1 — high
3:1 is the floor for non-text UI, not a target. Icons here are the *only* label, so they carry text-level meaning; anti-aliasing and glare eat the margin on real hardware. Aim for **4.5:1** for the icon glyphs and keep 3:1 as the absolute worst case for the rail's own boundary.

Check the inactive state specifically — it's usually the one that drifts. And verify the blue in both light and dark themes; brand blues frequently fail on light rails.

### 6. Footer `#999999` at 11px — high
2.85:1 against white fails the 4.5:1 requirement for normal text, and 11px is below a comfortable reading size on any display. Two separate problems, both cheap to fix:

- Move to about `#595959` (~7:1) or darker. If the text is truly secondary, use size or weight to de-emphasise, not contrast.
- Raise to 13–14px. Small print is where legal and support copy lives; it's the worst place to be illegible.
- Confirm it survives 200% text zoom without clipping (1.4.4) and that line height stays ≥1.5.

## What's already right
- **48px targets** clear both the 24px AA minimum and the 44px AAA target — keep this if you add labels.
- A single vertical rail is a sensible, scannable structure; the problem is implementation, not the pattern.

## Suggested order of work
1. Convert rail and logo to semantic links/buttons inside a labelled `<nav>` — fixes 1 and 3 together.
2. Add `aria-label` to every item and `aria-current="page"` to the active one — fixes 2 and half of 4.
3. Add a non-colour active treatment and raise icon contrast — closes 4 and 5.
4. Fix footer colour and size — 6.

**Rough effort:** half a day for items 1–3, minutes for item 4.

## Verify before shipping
- Tab from the top of the page: focus enters the rail in visual order, every item shows a clear ring, and the active item announces "current page".
- VoiceOver (⌘F5) on the rail: each item reads a meaningful name, not "link".
- Grayscale screenshot: the active item is still identifiable.
- Contrast checker on icon glyphs and footer text in both themes.
- 200% browser zoom with the rail visible and the page still usable.
