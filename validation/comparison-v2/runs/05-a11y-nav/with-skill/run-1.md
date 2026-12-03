# Accessibility pass — 48px icon rail

## Context & assumptions

Desktop app shell, 12 destinations, icon-only rail. Assumed: mouse-first product, rail is the only global nav, and the logo returns home. Cannot verify from the description: DOM order, focus-ring implementation, hit-area size, hover/focus states, whether icons are `<svg>` inside `<button>` or bare `<div>`s, or screen-reader output. Those are marked **Verify** below and are not counted as confirmed defects.

## Verdict

The rail fails at the first tier of the constraint hierarchy: keyboard and screen-reader users cannot reach it, and sighted users cannot name it. The icon contrast is *not* the problem — 3:1 meets WCAG 1.4.11 for non-text UI, though with zero margin. The real problem is that the rail was built as decoration (icons in divs, state in hue) rather than as navigation. One structural fix — a real `<nav>` of named links with a non-color current state — clears four of the five findings below.

## Findings (severity-ordered)

### F1 — Rail is absent from tab order and the accessibility tree · S1 · frequency 3 · confidence 3

- **Observation (Observed):** Tabbing from the page skips the rail entirely; 12 icons carry no labels, accessible names, or tooltips.
- **Evidence:** 12/12 items unreachable by Tab; 0 accessible names; no tooltip on hover.
- **Principle:** A11Y-03 — visible focus on every interactive element; BTN-08 — icon-only needs tooltip + `aria-label`; NAV-11 — skip link and landmarks.
- **Impact:** The primary navigation is unusable without a pointer. Screen readers announce nothing, so the app has no discoverable destinations.
- **Root cause:** Semantic. Items are non-interactive elements (or focusable elements with names stripped), not links.
- **Fix:**
  ```html
  <nav aria-label="Primary">
    <a href="/inbox" aria-label="Inbox">
      <svg aria-hidden="true">…</svg>
      <span class="tooltip" role="tooltip">Inbox</span>
    </a>
    …
  </nav>
  ```
  Use `<a>` for destinations, `<button>` only for actions. Never `tabindex="-1"` on the rail; do not reorder with CSS `order` so DOM order diverges from visual order. Tooltip: 300–500ms on hover, 0ms on keyboard focus, Escape dismisses — and it never substitutes for `aria-label`.
- **Acceptance:** Tab from the address bar reaches all 12 items in visual order with a visible 2px ring; VoiceOver/NVDA announces each as "link, <name>"; accessible-name count = 12.

### F2 — Current location is encoded in hue only · S2 · frequency 3 · confidence 3

- **Observation (Observed):** The active item is indicated only by turning the icon blue.
- **Evidence:** One state channel (color); no shape, weight, bar, or text change.
- **Principle:** A11Y-10 — never color-only meaning; NAV-02 — always show current location.
- **Impact:** ~8% of men cannot distinguish the active item; in grayscale or forced-colors the rail shows 12 identical states, so "where am I?" is unanswerable.
- **Root cause:** Perceptual/state coverage — one channel carrying a binary state.
- **Fix:** Add a shape cue: 3px inset bar on the inline-start edge, or a filled pill behind the icon, plus a heavier icon weight. Add `aria-current="page"` to the active link. Keep the blue but verify it is ≥3:1 against the rail surface.
- **Acceptance:** Grayscale screenshot still identifies exactly one active item; screen reader announces "current page" on it.

### F3 — Logo is a clickable `div` · S2 · frequency 2 · confidence 3

- **Observation (Observed):** The logo at the top is a `<div>` with an `onclick`.
- **Evidence:** No role, no `tabindex`, no key handler, no accessible name, no `href`.
- **Principle:** BTN-09 — buttons act, links navigate; 4.1.2 name/role/value; 2.1.1 keyboard.
- **Impact:** Keyboard users cannot go home; screen readers cannot see the control; no middle-click, new tab, or URL preview. If this is the only route home, it is S1.
- **Root cause:** Semantic — a native link replaced by a styled container.
- **Fix:** `<a href="/" aria-label="Home"><img src="logo.svg" alt=""></a>`. If it opens a menu instead, use `<button aria-haspopup="true" aria-expanded="false">`.
- **Acceptance:** Logo is a single tab stop; Enter activates; announced as "Home, link"; right-click offers open-in-new-tab.

### F4 — Footer text is 2.85:1 at 11px · S2 · frequency 3 · confidence 3

- **Observation (Observed):** `#999999` on `#ffffff` at 11px.
- **Evidence:** Computed 2.85:1. Fails 4.5:1 for normal text; fails even the 3:1 large-text floor. 11px is below the 14px reading baseline.
- **Principle:** 1.4.3 contrast; type minimums.
- **Impact:** Footer copy — often legal, status, or support links — is unreadable for low-vision users and in glare; 11px compounds it.
- **Root cause:** Perceptual token choice, not layout.
- **Fix:** Use `#595959` (7.0:1) or `#767676` (4.54:1) and raise to 12–13px. If it is legally required text, treat it as body copy, not metadata.
- **Acceptance:** Contrast ≥4.5:1 measured in both themes; 200% text zoom clips nothing.

### F5 — Twelve top-level destinations in one unlabeled rail · S3 · frequency 3 · confidence 2

- **Observation (Derived):** 12 items against a recommended 5–7 top-level destinations.
- **Evidence:** 12 icons, 48px rail, no grouping.
- **Principle:** NAV-01; NAV-08 — label groups, don't rely on icons alone.
- **Impact:** Scanning cost rises and icon metaphors collide (12 is past the point where distinct, guessable glyphs exist). This is a comprehension cost, not a blocker.
- **Root cause:** Information architecture compressed into the chrome.
- **Fix:** Promote 5–6 primary destinations to the rail; move the rest into a labeled "More" overflow or a 240px labeled sidebar. If all 12 are genuinely peer-level, the rail is the wrong pattern and should expand to a labeled sidebar at ≥1100px.
- **Acceptance:** A first-time user can predict ≥5 of the visible destinations without hover; total unlabeled icons ≤7.

## Verify (not confirmable from the description)

- **Target size:** 48px rail suggests 48px rows, which passes 24×24 and 44×44 — but only if the hit area fills the row. Test the actual clickable box.
- **Focus ring:** no state described. Require 2px ring, 2px offset, ≥3:1 against the rail.
- **Hover/selected icon contrast:** 3:1 is the floor, not a target. Confirm the blue selected icon is ≥3:1 against the rail *and* that hover does not drop below it.
- **Forced-colors mode:** verify the active pill/bar survives when author colors are replaced.
- **Landmark uniqueness:** if a top bar is also a `<nav>`, label both (`aria-label="Primary"` / `"Utility"`).

## What to keep

The 48px width and square icon rhythm are sound for a dense desktop shell: consistent with the 44–48px touch band, and the 3:1 icon contrast already meets 1.4.11. Fix the semantics and state encoding, not the geometry.
