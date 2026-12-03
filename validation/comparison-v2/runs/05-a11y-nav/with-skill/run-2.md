# Accessibility pass — icon-only left rail

## Context & assumptions

- **Artifact:** spec-level description of a 48px icon-only left rail (12 items), a logo above it, and footer text in the main content. No DOM, screenshot, or computed styles supplied.
- **Job:** move between ~12 app sections; repeated, high-frequency, pointer and keyboard.
- **Not verified:** actual markup, computed contrast, hover/focus rendering, screen-reader output, reflow. The footer ratio below is derived from the stated hex values; the "~3:1" icon ratio is approximate and must be measured, not assumed.

## Verdict

The rail fails at the first gate. It cannot be reached by keyboard, its twelve controls have no name for assistive tech and no label for sighted users, and its only orientation cue is hue. Adding `aria-label`s is not the top fix on its own — keyboard reachability is, because a name on something nothing can focus is invisible. The highest-leverage change is to rebuild each item as a native `<a>`/`<button>` inside one labeled `<nav>`, then mark the current item with `aria-current="page"` and a non-color shape cue. The 48px geometry is sound and should not change.

## Findings (severity-ordered)

### F1 — Rail is skipped entirely by Tab · S1 · frequency 3 · confidence 3
- **Observation:** Tabbing from the page never enters the rail.
- **Evidence:** Stated behavior; twelve items with no focus stops implies `div`/`li` handlers or `tabindex="-1"`.
- **Principle:** A11Y-04 (full keyboard path), A11Y-03 (visible focus), NAV-11 (landmarks + skip link).
- **Impact:** Keyboard, switch, and voice users cannot change sections at all. Every destination in the product is unreachable.
- **Fix:** One `<nav aria-label="Main">`; each item a native `<a href>` or `<button>`; no positive `tabindex`; `:focus-visible { outline: 2px solid; outline-offset: 2px }` at ≥3:1 against the rail; a skip link first, targeting `<main tabindex="-1">`.
- **Acceptance:** Tab from page load reaches the rail in ≤2 stops; every stop shows a 2px ring; Enter activates the item.

### F2 — Icon-only items have no accessible name and no visible label · S1 · frequency 3 · confidence 3
- **Observation:** Twelve icons, no text, no tooltip, no `aria-label`.
- **Evidence:** Stated in the artifact.
- **Principle:** BTN-08 (icon-only buttons need tooltip + accessible name), NAV-08 (don't rely on icons alone), COG-03 (recognition over recall), NAV-01 (≤7 top-level destinations).
- **Impact:** A screen reader announces twelve anonymous "link/button". A sighted new user must memorize twelve metaphors. Twelve unlabeled destinations also exceeds the seven-item scanning limit, so Hick's law compounds the recall cost.
- **Fix:** `aria-label` equal to the destination name; a tooltip on **hover and focus** (hover-only fails 1.4.13 and does not exist on touch); group the twelve into 2–3 labeled sections or move rare ones behind "More"; add an expand-to-labels control. Tooltips alone do not fix this — they are not announced and do not survive touch.
- **Acceptance:** VoiceOver/NVDA reads "Inbox, link, current page" (and equivalents) for all twelve; a first-time user can name each destination from icon + tooltip without guessing.

### F3 — Logo is a `div` with an `onclick` handler · S1 · frequency 2 · confidence 3
- **Observation:** The top-of-rail logo is a non-semantic container with a click handler.
- **Principle:** A11Y-05 (native semantics), BTN-09 (buttons act, links navigate).
- **Impact:** Not focusable, not announced, no keyboard activation; also breaks Cmd/Ctrl+click, middle-click, and open-in-new-tab.
- **Fix:** `<a href="/" aria-label="Acme home">` around the logo — a link, because it navigates. Use a `<button>` only if it opens a menu.
- **Acceptance:** Tab reaches it; Enter navigates; SR announces "Acme home, link"; middle-click opens a new tab.

### F4 — Active item is indicated by blue hue alone · S2 · frequency 3 · confidence 3
- **Observation:** Only the icon's color changes on the current item.
- **Principle:** A11Y-10 / COLOR-03 (never color-only), NAV-02 (show current location).
- **Impact:** Roughly 8% of men with color-vision deficiency, plus grayscale, forced-colors, glare, and low-vision users lose "where am I" — the first orientation question. Blue is also the interaction accent, so "current" and "hoverable" look identical.
- **Fix:** Redundant channels: a filled background pill (~10–12% accent tint), a 3px bar on the leading edge, a 600-weight icon, and `aria-current="page"`. Keep blue as one channel, not the only one.
- **Acceptance:** A grayscale screenshot still identifies the current item; forced-colors mode still identifies it; SR announces "current page".

### F5 — Footer text is #999999 on #ffffff at 11px · S2 · frequency 3 · confidence 3
- **Observation:** Measured **2.85:1**, below both the 4.5:1 text floor and the 3:1 large-text floor. 11px is also below the 14px reading minimum (13px for dense UI).
- **Principle:** A11Y-01 (text 4.5:1), TYPE-01.
- **Impact:** Fails AA outright; the small size compounds it. Low-vision users — the people most likely to need help, legal, or contact text — cannot read it.
- **Fix:** `#595959` (**7.00:1**) or `#6B6B6B` (**5.33:1**) if it must recede, at ≥12px (13px preferred).
- **Acceptance:** Contrast checker reports ≥4.5:1; computed size ≥12px; no clipping at 200% text zoom.
- **Escalate to S1** if this footer carries legally required or support information.

### F6 — Icon contrast sits exactly on the 3:1 floor · S3 · frequency 3 · confidence 2
- **Observation:** Icons are "about 3:1" against the rail.
- **Principle:** A11Y-01 / WCAG 1.4.11 — meaningful graphics need 3:1.
- **Impact:** ~3:1 passes the non-text minimum but is the floor, not a target; "about" means the true value may be below it, and hover, disabled, and dark-mode states will be worse. Because the icon is the only label, its legibility *is* the interface.
- **Fix:** Raise default icons to ≥4.5:1 (the same `#595959`), keep inactive/active distinct by luminance, and measure rather than estimate.
- **Acceptance:** Measured ratio ≥4.5:1 for every icon state; the rail boundary itself ≥3:1.

## What works — keep

- **48px width and item height** meet the 44px touch target (A11Y-02). Don't shrink them to gain label space; expand the rail instead.
- **Fixed left edge, persistent shell** is correct for spatial memory and cognitive mapping (NAV-03).
- **One accent hue for interaction** is the right instinct (COLOR-01); only the color-only *encoding* is wrong.

## Recompose check

- **Grayscale:** the active item disappears entirely — the rail becomes twelve identical icons.
- **Five questions in ≤2s:** "Where am I?" fails (F4), "What can I do?" fails (F2), "How do I get there?" fails (F1). The rail answers none of the orientation questions for a non-pointer user.
- **Walk the path:** fails at the first Tab, with no recovery, because no path exists.
- **Structure:** the rail is likely an unlabeled `div`, not a `nav` landmark, so it is also invisible to landmark navigation.

## Residual risk / tests to run

Tab from a cold load and count stops before the rail; open the VoiceOver rotor (Cmd+F5) and check Landmarks and Links; emulate achromatopsia in DevTools → Rendering → Emulate vision deficiencies; switch on Windows forced-colors; measure every icon state with a contrast picker; check 320px and 400% zoom for reflow. A clean axe run would not catch F1, F2, or F4 — these need the manual pass.
