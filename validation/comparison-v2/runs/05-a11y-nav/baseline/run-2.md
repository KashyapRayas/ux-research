# Accessibility Pass — Left Icon Rail

**Verdict:** Fails at Level A on three counts (4.1.2 names, 2.1.1 keyboard, 1.4.1 colour-only state). Two more failures sit just behind them (1.4.11 contrast, footer text). None of this is hard to fix — most of it is a half-day, and the rail has good bones (48px targets clear 2.5.8 comfortably).

Findings are ordered by severity, not by scroll position.

---

## 1. Findings

| # | Issue | WCAG 2.2 | Severity | Fix |
|---|---|---|---|---|
| 1 | 12 icon buttons have no accessible name | 4.1.2, 1.1.1 | **Blocker** | `aria-label` on each control |
| 2 | Rail is skipped by Tab entirely | 2.1.1, 2.4.3 | **Blocker** | Real buttons/links in DOM order; remove `tabindex="-1"` / `inert` / `pointer-events` hack |
| 3 | Active item signalled by colour only | 1.4.1 | **Blocker** | Add a non-colour indicator + `aria-current="page"` |
| 4 | Logo is a `<div onclick>` | 4.1.2, 2.1.1 | **High** | Use `<a>` or `<button>` |
| 5 | Icon contrast ~3:1 | 1.4.11 | **High** | Lift to 4.5:1 (see §3) |
| 6 | Footer `#999` on `#fff` at 11px | 1.4.3 | **High** | `#767676`+ and 12px+ (2.85:1 today) |
| 7 | No visible focus style in the rail | 2.4.7, 2.4.11 | **Medium** | 2px ring, 3:1, 2px offset |
| 8 | Tooltips absent; `title` alone wouldn't be enough | 1.4.13 | **Medium** | Real tooltip on hover **and** focus, dismissible |

Severity key: **Blocker** = a screen-reader or keyboard user cannot use the product. **High** = usable but degraded or non-compliant. **Medium** = polish/robustness.

---

## 2. The three blockers

### 2.1 No accessible names

A screen reader currently announces twelve of these:

> "button, button, button, button…"

The icon is the only information and it isn't in the accessibility tree. `aria-label` is the minimum; it should name the destination in the user's language, not the icon's name ("Settings", not "gear").

```html
<nav class="rail" aria-label="Primary">
  <ul>
    <li><a class="rail__item" href="/home" aria-label="Home">
      <svg aria-hidden="true" focusable="false">…</svg>
    </a></li>
    <li><a class="rail__item" href="/reports" aria-label="Reports">…</a></li>
  </ul>
</nav>
```

Decorative SVGs get `aria-hidden="true"` **and** `focusable="false"` — without the latter, IE/legacy Edge put the SVG itself in the tab order and you get an unnamed stop before every item.

Twelve icon-only items is also a recognition problem independent of compliance (3.3.2 applies once there are inputs). If any of the twelve are not true navigation destinations, consider removing them — see §5.

### 2.2 Tabbing skips the rail

This is almost always one of four causes: `tabindex="-1"` on the container, `inert`, a `<div>`-based "button" (see 2.3), or the rail rendered outside the main tab sequence and never focused. Whatever the cause, the effect is that a keyboard user cannot reach any of the twelve destinations — the nav is decorative for them.

Two valid patterns, pick one deliberately:

- **Natural tab order** (recommended). Twelve real links, twelve tab stops. Predictable, works with browser find, and matches user expectation for a nav landmark.
- **Roving tabindex.** One stop, arrow keys move, Home/End to ends, `aria-orientation="vertical"`, `role="toolbar"`. Better for a dense tool rail; costs discoverability and needs a documented keymap.

Do not ship a rail that is neither. Also place the rail first in DOM order (it's first visually) and add a skip link to `#main`, otherwise keyboard users tab twelve items on every page.

### 2.3 Active state is colour-only

"Turns blue" fails 1.4.1 and also fails the practical test: the blue is likely *darker or lighter* in the same hue family as the resting grey, so a low-vision or colour-blind user sees "slightly different icon."

Give the active item at least two independent signals:

- A 3px left indicator bar (shape), and/or
- A filled/outlined state change or heavier stroke weight, and
- A tinted pill background *in addition to* the icon colour, and
- `aria-current="page"` so the state exists for assistive tech, not just pixels.

The blue itself still needs ≥3:1 against the rail for the icon and ≥3:1 for the indicator against its surround.

---

## 3. Contrast numbers

I ran the stated values rather than eyeballing them.

| Pair | Ratio | Required | Result |
|---|---|---|---|
| Icons (~#7A7A7A-ish) on rail | ~3.0:1 | 3:1 (1.4.11) / 4.5:1 if treated as text | **Marginal fail** |
| `#999999` on `#ffffff` @ 11px | **2.85:1** | 4.5:1 | **Fail** |
| `#767676` on `#ffffff` | 4.54:1 | 4.5:1 | Pass |
| `#595959` on `#ffffff` | 7.0:1 | 7:1 (AAA) | Pass |

Two notes the table can't hold:

- **3:1 is a floor, not a target.** "About 3:1" measured by eyedropper is usually 2.8–3.1 depending on antialiasing and which pixel you sample. Any hover/active/disabled variant will drift below it. Design to 4.5:1 so the resting state has headroom and the state variations survive.
- **11px is doing damage on its own.** Even at 4.5:1, 11px footer text is uncomfortable for a large share of users. Push it to 12–13px; you'll likely pass contrast by accident once the size is sane.

---

## 4. The logo

`<div onclick>` is a heading you can't click with a keyboard, doesn't appear in the rotor, and doesn't show a pointer or focus affordance. If it navigates home:

```html
<a class="rail__logo" href="/" aria-label="Acme — home">
  <svg aria-hidden="true" focusable="false">…</svg>
</a>
```

If it does something else, it's a `<button>`. There is no third case where a div is correct. Note it also needs an accessible name — a logo with no text and no `alt`/label is silent.

---

## 5. Product-level concerns

These aren't compliance failures but they're the reason a rail like this usually underperforms.

- **Twelve unlabelled icons asks the user to memorise a vocabulary.** For a 48px rail, 5–8 items is the comfortable ceiling; beyond that, recognition collapses and usage concentrates on the top three. Audit whether all twelve earn a permanent slot, or whether four belong in a "More" overflow.
- **Labelling costs you nothing but pixels.** A rail that expands on hover/focus to show text (or shows a tooltip with the label within 400ms) removes the memorisation tax entirely and keeps the collapsed state clean.
- **Tooltips must be reachable.** If you add them, they must appear on keyboard focus as well as hover, stay while hovered, be dismissible with Esc, and not disappear on pointer move toward them (1.4.13). `title` attributes fail all of this — don't use them.
- **Focus must not be obscured.** With a fixed rail, check that the focus ring on the first and last items isn't clipped by overflow or covered by a sticky header.
- **Short viewports.** Twelve 48px targets plus a logo exceeds ~640px of height. At 400% zoom or a 13" laptop with browser chrome, check the rail scrolls rather than clipping (1.4.10) — and that keyboard focus scrolls it into view.

---

## 6. Order of work

1. Swap the logo div for a link; add `aria-label` to all twelve items. *(~1h, unblocks screen readers)*
2. Fix the tab sequence; verify with Tab only, eyes closed to the mouse. *(~1–2h)*
3. Add the non-colour active indicator + `aria-current="page"`. *(~1h design + 1h build)*
4. Restyle icons to 4.5:1; footer to `#767676`/13px. *(~1h)*
5. Add focus ring tokens; verify 3:1 against rail and adjacent background. *(~1h)*
6. Decide: tooltips on focus+hover, or expand-on-hover labels. *(design decision)*
7. Audit the twelve items for real value. *(product conversation)*

---

## 7. How I'd verify

Keyboard-only pass with the mouse unplugged (Tab, Shift+Tab, Enter, Esc). VoiceOver over the rail — expect "Primary, navigation" then twelve named links, one of them "current page". Contrast check on the *rendered* pixels, not the tokens. 200% and 400% zoom. And one pass with the OS "reduce transparency / increase contrast" setting on, since icon-only rails are the component that breaks first.

**Not assessed:** the rest of the page. Give me the main content and I'll do the full sweep — headings, form labels, and the footer links are the usual next three failures.
