# Accessibility Pass — Icon-Only Left Rail

**Scope:** 48px left rail, 12 icons, no labels/tooltips/accessible names; ~3:1 icon contrast; active state = blue icon only; logo is a `div` with `onclick`; rail skipped by Tab; footer text `#999999` on `#ffffff` at 11px.
**Verdict:** Not shippable. Three blockers make the primary navigation unusable for keyboard and screen-reader users. Fixes are small and local — this is a day of work, not a redesign.

---

## Findings by severity

| # | Issue | WCAG SC | Severity | Fix |
|---|-------|---------|----------|-----|
| 1 | Rail is not keyboard reachable | 2.1.1, 2.4.3 | **Blocker** | Real `<a>`/`<button>` elements in DOM order; no `tabindex="-1"`; rail not `visibility:hidden` until hover |
| 2 | 12 icons have no accessible name | 4.1.2, 1.1.1, 2.4.4 | **Blocker** | Visible-or-visually-hidden label per item; `aria-label` on the link, `aria-hidden` on the SVG |
| 3 | Logo is `<div onclick>` | 2.1.1, 4.1.2, 2.4.7 | **Blocker** | `<a href="/" aria-label="Home">` |
| 4 | Active state conveyed by colour alone | 1.4.1, 1.4.11 | Major | Shape/weight/position change **plus** `aria-current="page"` |
| 5 | Icon contrast ~3:1 | 1.4.11 (floor), 1.4.3 (target) | Major | Treat icons as text-like: aim **4.5:1**; 3:1 is the legal floor, not the goal |
| 6 | Footer text fails contrast | 1.4.3 | Major | `#999` on `#fff` = **2.85:1**. Minimum `#767676` (4.54:1); ship `#595959` (7.0:1) |
| 7 | No skip link / no `<nav>` landmark | 2.4.1, 1.3.1 | Major | Skip link + `<nav aria-label="Primary">` |
| 8 | 48px rail cannot hold 44px targets | 2.5.8 (AA), 2.5.5 (AAA) | Minor→Major | 48×48 hit area per item is possible only with zero padding; verify actual target box |
| 9 | No tooltip contract defined | 1.4.13 | Minor | If added: hover **and** focus, dismissable, persistent, and equal to the accessible name |
| 10 | No focus-visible styling / likely clipped | 2.4.7, 2.4.11, 2.4.13 | Major | 2px ring, 3:1 against adjacent colours, `overflow: visible` on the rail |
| 11 | Unverified at zoom / forced colours | 1.4.4, 1.4.10, 1.4.12 | Minor | Test 200% text, 400% reflow, Windows High Contrast |

---

## 1–3. The blockers: keyboard, names, logo

**Why the rail is skipped.** One of these is true and each has the same cure: items are `div`s/`span`s with click handlers (not focusable), the rail has `tabindex="-1"`, or it is rendered out of DOM order / hidden until hover. Keyboard users currently cannot reach the *primary navigation at all* — the single most severe defect here.

Nothing beats native elements. An `<a href>` gives you Tab, Enter, focus ring, context menu, middle-click and Cmd-click-for-new-tab for free. The `div onclick` logo also loses all of those, so this is a functional regression for mouse users too.

```html
<a class="skip" href="#main">Skip to main content</a>

<nav class="rail" aria-label="Primary">
  <a class="rail__logo" href="/" aria-label="Acme home">
    <svg aria-hidden="true" focusable="false">…</svg>
  </a>

  <ul class="rail__list">
    <li>
      <a class="rail__item" href="/inbox" aria-current="page">
        <svg aria-hidden="true" focusable="false">…</svg>
        <span class="rail__label">Inbox</span>
      </a>
    </li>
    <li>
      <a class="rail__item" href="/search">
        <svg aria-hidden="true" focusable="false">…</svg>
        <span class="rail__label">Search</span>
      </a>
    </li>
    <!-- … -->
  </ul>
</nav>

<main id="main" tabindex="-1">…</main>
```

- `aria-hidden="true"` + `focusable="false"` on every SVG, otherwise VoiceOver reads the file name or a duplicate `<title>`.
- If labels must stay hidden, use a visually-hidden `<span>` — **not** `display:none`, which removes it from the name computation.
- Add a visible label on hover **and** focus (rail expands to ~200px or shows a `title`-style tooltip) so sighted and low-vision users get recognition rather than recall. Twelve unlabelled glyphs is a memory test.
- Distinct `aria-label` per `<nav>` if there is more than one (`Primary`, `Workspace`).

## 4. Active state must not be colour-only

A blue icon is the only signal that you are *here*. Roughly 1 in 12 men has a colour-vision deficiency, and the blue may also lose contrast against the rail. Add a second, redundant channel:

```css
.rail__item[aria-current="page"] {
  background: #e8eefc;
  color: #1a4fd6;
  box-shadow: inset 3px 0 0 #1a4fd6; /* position cue */
  font-weight: 600;                  /* weight cue */
}
@media (forced-colors: active) {
  .rail__item[aria-current="page"] { border: 2px solid; }
}
```

Also check 1.4.11 here: the active background must differ from the inactive rail by **3:1**, not just look "a bit different". And `aria-current="page"` is what actually tells assistive tech — colour tells nobody who cannot see it.

## 5. Contrast: 3:1 is the floor you are standing on

WCAG 1.4.11 requires 3:1 for graphical objects needed to understand content, so ~3:1 is *technically* passing — but measurement is usually taken on the brightest pixel of an anti-aliased glyph, so real perceived contrast is lower. These glyphs *are* the labels; treat them as text and target **4.5:1** against the actual rail background (not white).

- Sample the darkest edge pixel, not the icon's fill colour.
- If icons sit at 3:1, they vanish for low-vision users on a dim laptop screen or in glare.
- Re-check every state separately: default, hover, active blue, disabled.

## 6. Footer text

`#999999` on `#ffffff` is **2.85:1** — fails the 4.5:1 normal-text threshold, and 11px is nowhere near "large text" (needs 18.66px bold / 24px regular to qualify for 3:1). This is body copy nobody can read.

```css
:root { --text-muted: #595959; } /* 7.0:1 */
.footer { color: var(--text-muted); font-size: 0.8125rem; } /* 13px, rem-based */
```

Minimum acceptable is `#767676` (4.54:1). Ship `#595959`. Bump to 12–13px and use `rem` so 1.4.4 text-resize works.

## 7–11. Landmark, targets, focus, tooltips, zoom

- **Skip link:** with the rail before `<main>`, every page starts with 12 stops. One skip link fixes 2.4.1 for keyboard and screen-reader users.
- **Target size (2.5.8, WCAG 2.2 AA):** minimum 24×24; 44×44 is the comfortable target. A 48px rail with 12 items means items are likely 20–24px glyphs in a tight column — measure the actual clickable box, not the icon. If the rail is 48px wide and items are 48px tall, you are fine vertically but must confirm no padding collapse.
- **Focus:** `:focus-visible { outline: 2px solid #1a4fd6; outline-offset: 2px; }`. Verify the ring is not clipped by `overflow:hidden` on the 48px rail (2.4.11 Focus Not Obscured) and that it reaches 3:1 against both rail and page background.
- **Tooltips (1.4.13):** must appear on keyboard focus as well as hover, be dismissable with Esc, stay while the pointer is over them, and their text must match the accessible name (2.5.3 Label in Name).
- **Zoom/reflow:** at 400% and 200% text, a fixed 48px rail will clip labels and the expanded state. Test 1.4.10 and 1.4.12; allow the rail to expand or collapse to a labelled drawer.
- **Consistency:** keep the same order, grouping and labels on every page (3.2.3), and insert separators / grouped `role="group"` blocks — 12 undifferentiated icons is a scan problem, not just a colour problem.

---

## Acceptance criteria

1. Tab from page top → skip link → logo → all 12 items → main, in visual order.
2. VoiceOver/NVDA rotor lists a `Primary` navigation with 12 links, each with a distinct name; the active one announces "current page".
3. Axe/Lighthouse: zero contrast failures; all interactive elements have names and roles.
4. At 200% text and 400% zoom, no clipping and no horizontal scroll of the rail.
5. Windows High Contrast Mode: active item is still distinguishable; focus ring visible.
6. `prefers-reduced-motion`: no rail animation.
7. Mouse-only: Cmd-click an item opens a new tab (proves it is a real link).

## Don't regress

The 48px density, single-column layout and icon style are fine — the failures are semantics, state encoding and colour, not the visual concept. Keep the rail; give it names, keyboard access, a second active-state cue, and darker tones.
