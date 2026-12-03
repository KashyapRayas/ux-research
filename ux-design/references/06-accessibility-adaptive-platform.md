# Accessibility, Adaptivity & Platform Conventions

Accessibility is not a compliance layer applied at the end; it is a set of physical and cognitive constraints that shape every decision, the way gravity shapes architecture. A contrast ratio, a 24-pixel target, a focus ring, a `prefers-reduced-motion` branch — these are design materials. The same is true of adaptivity: a layout that works at one viewport, input modality, language, or connection speed works for a minority of real users.

WHO estimates 1.3 billion people — about 16% of humanity — experience significant disability ([WHO](https://www.who.int/news-room/fact-sheets/detail/disability-and-health)). Add situational impairment (a broken wrist, glare, a noisy train) and accessibility becomes the majority case, intermittently experienced by everyone. WCAG 2.2 is the floor, not the ceiling.

---

## 1. Accessibility as a Design Constraint (WCAG 2.2)

### Requirement

WCAG 2.2 (W3C Recommendation, October 2023) sets the measurable floor. The criteria that alter visual design:

| Constraint | Threshold | Criterion |
|---|---|---|
| Body text contrast | **4.5:1** (AAA 7:1) | 1.4.3 / 1.4.6 |
| Large text contrast | **3:1** (≥24px regular, ≥18.66px bold) | 1.4.3 |
| UI components & graphics | **3:1** against adjacent colors | 1.4.11 |
| Target size | **24×24 CSS px** (AAA 44×44) | 2.5.8 / 2.5.5 |
| Focus visible | 2px perimeter, 3:1 state change | 2.4.7 (AA); size and contrast from 2.4.13 Focus Appearance (AAA) |
| Reflow | 320×256 CSS px at 400% zoom, one axis | 1.4.10 |
| Text resize / spacing | 200%; 1.5 line-height, 2× paragraph, 0.12em letter, 0.16em word | 1.4.4, 1.4.12 |
| Focus not obscured | Not fully hidden by sticky UI | 2.4.11 (AA); 2.4.12 (AAA) allows no part hidden |
| Dragging | Single-pointer, non-drag alternative | 2.5.7 |
| Consistent help | Same relative order on every page | 3.2.6 |
| Redundant entry | Never re-ask provided data | 3.3.7 |
| Accessible auth | No cognitive test; paste and password managers allowed | 3.3.8 |

Also required: captions (1.2.2), no color-only meaning (1.4.1), error identification and suggestion (3.3.1, 3.3.3), visible labels (3.3.2), and pause/stop/hide for motion over 5s (2.2.2).

### Why

Contrast is a luminance problem, not taste. The aging lens yellows and scatters blue light; roughly 1 in 3 people over 65 has some vision loss. 4.5:1 is calibrated so text stays legible with 20/40 vision and reduced contrast sensitivity. The 3:1 component threshold exists because borders and icons are how low-vision users locate controls.

Target size is motor. Fitts's law: acquisition time rises with distance and falls with width, so a 16px icon is a coin toss for a user with tremor. Focus visibility is orientation: keyboard and switch users have no pointer, so the focus ring is their cursor.

### Numbers / implementation

```css
:root {
  --text: #1a1a1a;        /* 16.1:1 on #fff */
  --text-muted: #595959;  /* 7.0:1 — still AAA */
  --border: #767676;      /* 4.54:1, passes 1.4.11 */
  --focus: #0b5fff;
}
:focus-visible { outline: 2px solid var(--focus); outline-offset: 2px; }
:focus:not(:focus-visible) { outline: none; }
html { font-size: 100%; }  /* user setting wins; keep a rem anchor in clamp() */
body { font-size: clamp(1rem, 0.95rem + 0.25vw, 1.125rem); line-height: 1.5; }
```

Never set `user-scalable=no` or `maximum-scale=1` — a WCAG failure and an iOS regression.

### Failure modes

- Gray-on-gray metadata at 2.8:1, justified as "hierarchy."
- Placeholder text as the only label.
- Global `outline: none` with no replacement.
- Fixed widths that clip at 320px or 400% zoom.
- Sticky headers covering the focused row (2.4.11).
- Errors shown only as a red border.
- Login that blocks paste or requires transcribing a code.

### Test

axe-core or Lighthouse catches roughly 30–50% of issues — treat a clean scan as permission to start manual testing. Then, per template: contrast-pick every text/background pair in both themes; set 320×256 and 1280px at 400%; tab through and confirm every stop is visible and unobscured; override text spacing in DevTools and check for clipping; zoom text to 200% only.

---

## 2. Semantics and Assistive Technology

### Requirement

The accessibility tree is the real interface for screen reader, switch, and voice users. Build it from native semantics:

- **One `h1`**, no skipped levels, descriptive headings (1.3.1, 2.4.6).
- **Landmarks**: `header`, `nav`, `main` (exactly one), `aside`, `footer`, `form`, `search`; label duplicates.
- **Labels**: `<label for>`, `aria-describedby` for help/error, `aria-invalid`, `fieldset`/`legend`, `autocomplete` tokens (1.3.5).
- **ARIA's five rules**: native HTML first; don't override native semantics; interactive ARIA must be keyboard operable; never `aria-hidden` a focusable element; every control needs an accessible name (2.5.3 Label in Name — visible text must be inside the accessible name).
- **Live regions** for changes without page load (4.1.3).
- **Focus management** on modal open/close and SPA route change.
- **Skip link** first, targeting `<main tabindex="-1">` (2.4.1).
- **DOM order = reading order** (1.3.2, 2.4.3); CSS `order` and absolute positioning can desync it.

### Why

Screen reader users navigate by structure — headings (`H` in NVDA/JAWS), landmarks, links lists, form controls. A page of styled `div`s is an undifferentiated wall. Voice users speak visible labels, so `aria-label="send-form"` on a button reading "Send" is unusable. Focus loss on route change is teleportation: the user is dropped at the top with no announcement.

### Numbers / implementation

```html
<dialog id="dlg" aria-labelledby="dlg-title">
  <h2 id="dlg-title">Invite teammate</h2>
  <form method="dialog">
    <label for="email">Email address</label>
    <input id="email" type="email" autocomplete="email" required aria-describedby="err">
    <p id="err" role="alert"></p>
    <button value="cancel">Cancel</button> <button value="send">Send invite</button>
  </form>
</dialog>
<script>
  let opener;
  const dlg = document.getElementById('dlg');
  const open = () => { opener = document.activeElement; dlg.showModal(); };
  dlg.addEventListener('close', () => opener?.focus());
</script>
```

Without `<dialog>`: `role="dialog"`, `aria-modal="true"`, `aria-labelledby`, focus the first meaningful element (or the heading with `tabindex="-1"` for prose), trap Tab, close on Escape, set `inert` on the background, lock scroll, restore focus.

```js
function trap(e, root) {
  if (e.key !== 'Tab') return;
  const els = [...root.querySelectorAll(
    'a[href],button:not([disabled]),input:not([disabled]),select,textarea,[tabindex]:not([tabindex="-1"])'
  )].filter(el => el.offsetParent !== null);
  if (e.shiftKey && document.activeElement === els[0]) { e.preventDefault(); els.at(-1).focus(); }
  else if (!e.shiftKey && document.activeElement === els.at(-1)) { e.preventDefault(); els[0].focus(); }
}
```

Live regions must exist **before** the message. Creating container and text in the same render means many screen readers never announce it.

```html
<div id="polite" role="status" aria-live="polite"></div>
<div id="assertive" role="alert"></div>
```

`polite` for saves, result counts, non-urgent toasts; `assertive` only for errors and session expiry. Toasts never take focus. SPA route change: update `document.title` → focus the new `h1` (`tabindex="-1"`) → announce in the polite region → reset scroll → push history.

### Failure modes

- Clickable `div` with no role, tabindex, or key handler.
- `aria-hidden` on a container holding focus.
- Modal that leaves focus behind it; background still tabbable.
- Toast region and text injected together.
- Positive `tabindex` creating a parallel tab order.
- Route change with no focus move or announcement.
- Icon-only buttons with no name.
- Two unlabelled `nav` landmarks.

### Test

Tab to the skip link, activate, confirm focus lands in `main`. Navigate with only `H` and landmarks in VoiceOver (Cmd+F5) or NVDA. For every modal: focus enters, is trapped, Escape closes, focus returns. Submit an invalid form; the error is announced and linked. Trigger a toast with the screen reader on; it is spoken without focus moving. Change routes; title and focus update.

---

## 3. Motor and Input Diversity

### Requirement

Every function must work by keyboard alone (2.1.1), with a single pointer (2.5.1), and without dragging (2.5.7). No keyboard traps (2.1.2). Time limits adjustable, extendable, or removable with warning (2.2.1). Hover must never be the only reveal (1.4.13).

### Why

The population is wider than "wheelchair users": tremor, arthritis, RSI, one-handed use, switch access (single/dual-switch scanning), head pointers, eye gaze, voice control. Switch users interact through a moving scan highlight — timing-dependent or path-based gestures are impossible. Voice users say the visible label; a mismatch fails the command. Drag is the most common hidden barrier in professional tools: kanban boards, reorderable lists, sliders, crop handles, split panes.

### Numbers / implementation

- **24×24 CSS px** minimum, **44×44** recommended (iOS 44pt, Android 48dp). Desktop-dense controls may be 24–32px with generous spacing.
- **Spacing math**: WCAG requires a 24px-diameter circle centered on an undersized target not to intersect another. Keep **≥8px between targets**, **≥24px center-to-center** for undersized ones.
- **Timeouts**: warn **20 seconds** ahead, allow extension (10× or unlimited), preserve data.
- **Focus indicator**: 2px, 3:1 against adjacent colors.

```css
@media (pointer: coarse) { .icon-btn { min-width: 44px; min-height: 44px; } }
.hit-expand { position: relative; }
.hit-expand::after { content: ""; position: absolute; inset: -10px; } /* 20px larger */
```

Drag alternatives: "Move to…" menu, up/down buttons, numeric position field, or arrow keys on a focused item. Sliders need a paired number input. Reorderable lists need "Move up/down" via keyboard and context menu.

### Failure modes

- Custom dropdown that only responds to click; arrow keys do nothing.
- Kanban drag-only, no keyboard reorder.
- Pixel-precise split-pane resizer.
- Double-click required to rename.
- Hover-only row actions (invisible to touch and keyboard).
- Session timeout with no warning, wiping a half-written form.
- Focus ring removed because it "looked heavy."

### Test

Unplug the mouse. Complete the primary task with Tab, Shift+Tab, Enter, Space, arrows, Escape, Home/End. Run Voice Control or Voice Access and speak the visible labels. Set OS pointer size to maximum. Idle a form until timeout; confirm warning and preservation.

---

## 4. Cognitive Accessibility

### Requirement

Plain language, predictable behavior, consistent navigation and identification (3.2.3, 3.2.4), error prevention for consequential actions (3.3.4), memory aids, chunking, and control of time and distraction. W3C's COGA guidance is the reference beyond WCAG.

### Why

Working memory holds roughly **4±1 chunks** (Cowan; Miller's 7±2 is looser). Every field, jargon term, and hidden state consumes a slot. Dyslexia affects ~10%, ADHD ~5% of adults, autism ~1–2%; brain injury and long COVID add more. Predictability is safety: a modal that appears unexpectedly or a button that moves forces re-learning.

### Numbers / implementation

- **Reading level**: lower-secondary (grade 8–9; 3.1.5 AAA). Sentences under ~20 words, active voice, one idea per paragraph.
- **Line length** 45–75 characters, left-aligned, no justification; line height ≥1.5.
- **Chunking**: fieldsets of 5–9, progressive disclosure, one primary action per view.
- **Recognition over recall**: persistent labels, recent items, `autocomplete`, prefilled data, review screens.
- **Error prevention**: confirm destructive/legal/financial actions — or better, offer **undo**. Confirmations get clicked through; undo is recoverable.
- **Time**: no countdown without extension; show "Step 2 of 4"; autosave.
- **Distraction**: no autoplay audio >3s (1.4.2), pause for motion >5s (2.2.2), no flashing >3Hz (2.3.1).

An error summary at the top of long forms, linking to each field, beats inline-only errors: one place to orient, then a path to each fix.

### Failure modes

- Placeholder-only labels; context vanishes after typing.
- Jargon with no explanation.
- Multi-step checkout that discards earlier data on back.
- Destructive action behind an unlabelled icon, no undo.
- Inconsistent button placement between steps.
- Countdown timer on a form.
- Unpausable animated background.

### Test

Read the flow aloud; flag sentences over 20 words and unexplained terms. Score with Hemingway. Run a **5-second test**: show a screen, ask what it was for and what the main action was. Tab away mid-form and return; is everything preserved?

---

## 5. Visual Diversity

### Requirement

Design for low vision, color vision deficiency (CVD), magnification, dark mode, and explicit preferences: `prefers-contrast`, `prefers-reduced-transparency`, `prefers-color-scheme`, forced-colors. Never encode meaning in hue alone (1.4.1). Never put essential text in images (1.4.5).

### Why

About **8% of men and 0.5% of women** have CVD — roughly 1 in 12 men, overwhelmingly red-green. In a 50-person engineering org, two or three men are affected. Add low vision, age-related contrast loss, and glare, and color-only status fails constantly. Dark mode is not "invert the palette": pure white on pure black halates for astigmatic readers, and saturated brand colors vibrate on dark surfaces.

### Numbers / implementation

- Support **400%** zoom without horizontal scroll (1.4.10) and **200%** text-only (1.4.4). Test with ZoomText, not just browser zoom.
- Simulate CVD in Chrome DevTools → Rendering → Emulate vision deficiencies.
- Forced colors replaces author colors with system colors; never rely on `background-image` for meaning.

```css
@media (prefers-contrast: more) {
  :root { --text-muted: #333; --border: #000; }
  .card { border: 2px solid var(--border); }
}
@media (prefers-reduced-transparency: reduce) {
  .glass { background: var(--surface-solid); backdrop-filter: none; }
}
@media (forced-colors: active) { .card { border: 1px solid CanvasText; } }
```

Status is triple-encoded: icon + text + color. A green dot becomes "● Active"; an error becomes "⚠ Payment failed" with a red border. Charts need patterns, direct labels, or shape differences — not eight similar hues.

### Failure modes

- Red/green diff indicators with no +/− or label.
- Disabled controls at 1.8:1; disabled must still be readable.
- Dark mode by lightness inversion; accents now fail 4.5:1.
- Translucent panels over busy imagery.
- Focus ring invisible in forced-colors because it was a `box-shadow`.
- Text baked into a hero PNG.

### Test

Simulate each CVD type and re-check status, charts, and errors. Switch to Windows High Contrast; all controls must remain visible. Toggle macOS Increase Contrast and Reduce Transparency. Measure contrast in both themes, including disabled, hover, focus, selected. Zoom to 400%.

---

## 6. Responsive and Adaptive Design

### Requirement

Breakpoints are **content decisions**, not device names: change the layout when the content stops working. Use fluid type and spacing, container queries for components, capability queries for input, safe-area insets, and viewport units that account for browser chrome.

### Why

There is no "mobile" and "desktop" anymore: foldables, split-screen iPad, 320px windows at 400% zoom, phones with desktop browsers, desktops with touchscreens. Device-name breakpoints break on the next form factor, and input modality — not screen size — determines target size and hover behavior.

### Numbers / implementation

Material 3 window classes: **compact <600dp, medium 600–839, expanded 840–1199, large 1200–1599, extra-large ≥1600** — vocabulary, not gospel. Common content breakpoints: 320, 480, 640, 768, 1024, 1280, 1440.

```css
h1 { font-size: clamp(1.75rem, 1.2rem + 2.5vw, 3rem); }
.prose { max-width: 68ch; }

.card-wrap { container-type: inline-size; }
@container (min-width: 30rem) { .card { grid-template-columns: 96px 1fr; } }

@media (hover: hover) and (pointer: fine) { .row:hover .actions { opacity: 1; } }
@media (any-pointer: coarse) { .row .actions { opacity: 1; } }  /* touch: always visible */

.app { min-height: 100dvh; padding-bottom: max(1rem, env(safe-area-inset-bottom)); }
```

Virtual keyboard: `interactive-widget=resizes-content` shrinks the layout instead of covering it; `scrollIntoView({ block: 'center' })` on focus; `visualViewport` for fixed footers. Avoid `100vh` (includes chrome behind mobile URL bars); use `dvh`/`svh`. Do not lock orientation (1.3.4); on foldables, use `horizontal-viewport-segments: 2` to avoid the hinge.

### Failure modes

- `100vh` hero hiding the CTA behind Safari's toolbar.
- Fixed footer covering the input when the keyboard opens.
- Hamburger menu at 1440px.
- Hover-only tooltips on touch.
- Sidebar that never collapses, forcing 200px columns.
- Breakpoints at device widths, leaving a 700px dead zone.
- Orientation lock on tablet.

### Test

Resize continuously 320→1920 and watch for breaks rather than checking named widths. Rotate; open the keyboard in every field. Test 400% zoom at 1280px. Emulate a foldable hinge and coarse/fine pointers.

---

## 7. Platform Conventions

### Requirement

Match the host platform's mental model for navigation, back, modals, menus, gestures, typography, motion, and haptics. Follow convention by default (Jakob's law: users spend most of their time in *other* products). Break it only deliberately — when the convention causes harm, or the product's core value *is* the novel interaction — and then teach it.

### Why

Conventions are compressed learning. A back chevron top-left, a bottom tab bar, a system back gesture, `Cmd+Z` — each is a schema the user already owns. Violating it transfers cost at the moment of task completion. Novelty is a budget: spend it on the differentiator, not the close button.

### Numbers / implementation

| | Web | iOS | Android | Desktop |
|---|---|---|---|---|
| **Navigation** | URL, back/forward, tabs | Nav bar + back chevron; tab bar ≤5 | Top app bar + system back; bottom nav 3–5 | Menu bar, sidebars, multi-window |
| **Back** | History API; never hijack | Edge-swipe + chevron | Predictive back | `Cmd+[` / `Alt+←` |
| **Modals** | `<dialog>`, Escape, trap | Sheet + grabber, swipe dismiss | Dialog / bottom sheet | Modal window, Escape |
| **Menus** | Click/hover + keyboard | Long-press context menu | Overflow; long-press | Native context menu |
| **Targets** | 24 min / 44 rec | **44×44pt** | **48×48dp** | 24–32px dense, 8px gaps |
| **Type** | 16px body min | SF Pro, 17pt, Dynamic Type | Roboto, 14sp, font scale | System UI, user scaling |
| **Motion** | 150–300ms | Spring, interruptible | M3 emphasized, 100–500ms | Subtle, 150–250ms |
| **Haptics** | `navigator.vibrate` (limited) | `UIImpactFeedbackGenerator` | `HapticFeedbackConstants` | Trackpad only |

Platform specifics: **iOS** large titles collapse on scroll, sheets have detents, destructive actions are red action sheets, and edge-swipe-back must not be blocked; Dynamic Type can exceed 200%. **Android** owns the back gesture — handle predictive back; Material You dynamic color makes your palette a suggestion; snackbars replace toasts. **Web** must preserve Cmd+click, middle-click, new tab, selection, right-click, zoom, and back. **Desktop** shortcuts must be discoverable, panes resizable, and drag-and-drop paired with a click fallback.

### Failure modes

- iOS-style sheet on Android with no system back handling.
- Web app that traps back or opens every link in a new tab.
- Scroll hijacking that breaks trackpad momentum.
- Mobile hamburger on a wide desktop.
- Haptic-only confirmation.
- Gesture-only action (swipe to archive) with no button.
- Android app ignoring font scale; text clipped at 1.3×.

### Test

Perform each platform's reflex actions: back gesture, edge swipe, long-press, right-click, Cmd+click, Escape, rotate, hardware keyboard. Compare against the platform's first-party app. Max Dynamic Type / font scale. Confirm haptics fire and can be disabled.

---

## 8. Internationalization and Localization

### Requirement

Design for text expansion, RTL mirroring, locale-formatted dates/numbers, plural rules, font fallbacks, and culturally variable color and icon meaning. Never concatenate translated strings; never truncate critical text as a layout strategy.

### Why

English is compact. German and Finnish routinely add **30–40%**; Japanese and Chinese can contract 10–30%, breaking layouts tuned to a minimum. A button sized to "Save" overflows at "Speichern." A layout that only survives English is English-only with translations bolted on. RTL flips navigation, progress, back arrows, drawer side, and icon direction — but not clocks, media controls, brand marks, or time-axis charts.

### Numbers / implementation

- **Expansion budget**: design to **+35–40%**; test with pseudo-localization.
- **RTL**: `dir="rtl"` on `<html>`; logical properties everywhere (`margin-inline-start`, `inset-inline-start`); flip directional icons only.
- **Formatting**: `Intl.DateTimeFormat`, `Intl.NumberFormat`, `Intl.RelativeTimeFormat`, `Intl.ListFormat`, `Intl.Collator`. Never hand-format `MM/DD/YYYY`.
- **Plurals**: ICU/CLDR. English has 2 forms, Arabic 6, Japanese 1. `{count, plural, one {# file} other {# files}}`.
- **No concatenation**: `"You have " + n + " messages"` cannot be translated; use full-message interpolation.
- **Fonts**: system stack plus CJK/Arabic fallbacks; subset; `font-display: swap`.

```css
.card { padding-inline: 1rem; margin-inline-start: .5rem; text-align: start; }
[dir="rtl"] .chevron { transform: scaleX(-1); }
```

### Failure modes

- Fixed-width buttons clipping "Weiter."
- Ellipsis on the primary CTA.
- Mirroring a clock, checkmark, or play button.
- String concatenation producing "3 file(s) neu."
- US dates shown to European users.
- Font stack missing Arabic, falling back to a display face.
- Red meaning "positive growth" in a Chinese market.

### Test

Pseudo-localize and screenshot every screen. Switch to German and Arabic/Hebrew; check clipping, mirroring, alignment. Render a 40-character name and 60-character email in every table and card. Verify `Intl` output for `de-DE`, `ja-JP`, `ar-EG`, `en-IN`.

---

## 9. Performance as UX

### Requirement

Meet Core Web Vitals at the 75th percentile: **LCP ≤2.5s, INP ≤200ms, CLS ≤0.1** ([web.dev](https://web.dev/articles/vitals)). Design perceived performance deliberately.

### Why

Performance is an accessibility issue before a business metric. On slow connections and old devices — disproportionately used by lower-income and disabled users — a 5-second LCP is inaccessible regardless of contrast. INP is the felt quality of every click; 600ms reads as "broken." CLS causes mis-taps when a button moves under the pointer.

Perception follows Nielsen's thresholds: **0.1s** instant, **1s** flow, **10s** attention. Below 1s, show nothing — a flashing spinner is worse than none. 1–10s needs a skeleton or progress; over 10s needs determinate progress, an estimate, and cancel.

### Numbers / implementation

| Metric | Good | Poor | What moves it |
|---|---|---|---|
| LCP | ≤2.5s | >4.0s | Image priority, CDN, render-blocking CSS, fonts |
| INP | ≤200ms | >500ms | Long tasks, hydration, layout thrash |
| CLS | ≤0.1 | >0.25 | Unsized media, injected banners, font swap |

```html
<img src="hero.avif" width="1200" height="630" fetchpriority="high" alt="Dashboard overview">
<img src="card.avif" width="400" height="225" loading="lazy" alt="">
```

```css
.ad-slot { min-height: 250px; contain: layout; }
@font-face { font-family: "Inter"; src: url("/inter.woff2") format("woff2");
  font-display: swap; size-adjust: 107%; ascent-override: 90%; }
```

Optimistic UI: apply immediately, reconcile on response, roll back with a clear error and preserved input. Use for reversible, high-frequency actions — not payments or irreversible deletes. Skeletons must mirror final geometry; a mismatch creates the shift it was meant to prevent, and shimmer respects `prefers-reduced-motion`.

INP tactics: break long tasks under 50ms, yield with `scheduler.yield()`, defer with `requestIdleCallback`, avoid layout reads in loops, virtualize long lists, use `content-visibility: auto`.

### Failure modes

- Spinner for a 150ms request (flash).
- Skeleton height differs from loaded card.
- Web font swap with no metric override.
- Hero image without dimensions.
- Cookie banner injected after load.
- 800ms synchronous filter on 10,000 rows.
- Full-page spinner on navigation.

### Test

Lighthouse for lab LCP/CLS; PageSpeed Insights/CrUX for p75 field data. Record a click in the Performance panel and check long tasks and shifts. Throttle to Slow 4G + 4× CPU. Block the font to inspect FOUT. Check whether skeletons appear long enough to help at 3G, or just flash.

---

## 10. The Business and Ethical Case

### Requirement

Treat accessibility as product quality and risk management, funded in design systems, CI, and release criteria. Reject overlays as a substitute for remediation.

### Why

**Reach**: 1.3 billion disabled people, plus the aging population (2.1 billion over 60 by 2050), plus situational impairments. This is the **curb-cut effect** — ramps for wheelchairs are used by strollers, luggage, and delivery carts. Captions help in noisy trains; dark mode helps at night; larger text helps in sunlight.

**Legal**: 3,117 federal website-accessibility lawsuits were filed in the US in 2025, up 27% year over year (Seyfarth Shaw, via [accessibility.build](https://accessibility.build/research/accessibility-lawsuits)). The European Accessibility Act has applied since 28 June 2025; ADA Title II requires WCAG 2.1 AA for state and local governments. The FTC fined an overlay vendor $1 million over unsupported "WCAG compliant" claims. Settlements run $5k–$150k; class actions reach millions.

**SEO and resilience**: semantic HTML, headings, alt text, descriptive links, captions, and fast pages are the same inputs search engines use.

**Ethics**: inaccessible software excludes people from work, banking, healthcare, and civic life. The cost falls on users; the design constraint is one most teams can absorb.

### Numbers / implementation

- Budget **1–2%** of front-end capacity for maintenance, not a one-off sprint.
- Encode contrast, target, and type tokens in the design system, gate releases on axe plus a manual AT pass, and keep audit evidence in a public statement.

### Failure modes

- Buying an overlay and declaring victory.
- One "accessibility sprint" per year, then regression.
- Accessibility owned by QA alone, with no design or engineering authority.
- VPAT written from a template without testing.
- "AA" target with no manual screen reader testing.

### Test

Track accessibility alongside performance: axe violations per release (trend), manual audit pass rate per core flow, keyboard completion rate, screen reader task success, contrast-token coverage. Add checks to CI and the definition of done. Audit one core journey quarterly with a disabled user, not just an expert.

---

## Accessibility Pre-Flight Checklist

**Perceivable**
- [ ] Text ≥4.5:1; large text and UI boundaries ≥3:1; verified light and dark.
- [ ] No color-only meaning; status uses icon + text + color.
- [ ] Alt text appropriate; decorative images `alt=""`.
- [ ] Captions and transcripts present; no autoplay audio.
- [ ] Survives 200% text, 400% zoom, text-spacing overrides.
- [ ] Reflows at 320×256 without two-axis scrolling.

**Operable**
- [ ] Keyboard operable, no traps, logical order.
- [ ] Focus visible (2px, 3:1) and never obscured.
- [ ] Targets ≥24×24 with ≥8px spacing (≥44×44 touch).
- [ ] Drag/path/multi-point gestures have single-pointer alternatives.
- [ ] Time limits warn, extend, preserve data.
- [ ] Motion can be paused; `prefers-reduced-motion` respected.
- [ ] Skip link first and working.

**Understandable**
- [ ] Visible, programmatically associated labels; no placeholder-only.
- [ ] Errors identify the field, explain the fix, are announced.
- [ ] Navigation, help, and identification consistent.
- [ ] Destructive actions confirmable or undoable.
- [ ] No redundant entry across steps.
- [ ] Plain language; abbreviations expanded.

**Robust**
- [ ] Unique IDs; one `main`; landmarks labelled.
- [ ] Native HTML before ARIA; every control has name, role, value.
- [ ] No `aria-hidden` on focusable content; no positive `tabindex`.
- [ ] Live regions exist before messages; toasts never steal focus.
- [ ] Modals trap focus, close on Escape, restore focus.
- [ ] SPA routes update title, focus, announcement.
- [ ] DOM order matches visual order.

**Adaptive & global**
- [ ] Tested at 320, 768, 1024, 1440; container queries for reused components.
- [ ] Safe areas respected; keyboard doesn't cover inputs; `dvh` not `vh`.
- [ ] Orientation unlocked; foldable hinge avoided.
- [ ] Capability queries for hover/pointer, not device detection.
- [ ] 40% expansion budget; RTL tested; logical properties used.
- [ ] Dates, numbers, currency, plurals localized.

**Performance**
- [ ] LCP ≤2.5s, INP ≤200ms, CLS ≤0.1 at p75.
- [ ] Images and embeds have reserved dimensions.
- [ ] Fonts preloaded, `font-display` set, fallback metrics matched.
- [ ] No spinner under 1s; skeletons match geometry; optimistic UI rolls back.

**Process**
- [ ] axe/Lighthouse clean plus manual keyboard and screen reader pass.
- [ ] Tested with one real AT (VoiceOver, NVDA, or TalkBack).
- [ ] Accessibility checks in CI and definition of done.

---

## Citations

1. W3C, *WCAG 2.2* — https://www.w3.org/TR/WCAG22/
2. W3C WAI, *Understanding SC 1.4.10 Reflow* — https://www.w3.org/WAI/WCAG21/Understanding/reflow.html
3. W3C WAI, *Understanding SC 3.3.8 Accessible Authentication* — https://www.w3.org/WAI/WCAG22/Understanding/accessible-authentication-minimum.html
4. W3C WAI, *ARIA APG: Dialog (Modal) Pattern* — https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/
5. W3C, *Making Content Usable for People with Cognitive and Learning Disabilities* — https://www.w3.org/TR/coga-usable/
6. MDN, *ARIA live regions* — https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Guides/Live_regions
7. MDN, *prefers-contrast* — https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-contrast
8. MDN, *forced-colors* — https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/forced-colors
9. MDN, *prefers-reduced-transparency* — https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-transparency
10. web.dev, *Web Vitals* — https://web.dev/articles/vitals
11. web.dev, *Defining the Core Web Vitals thresholds* — https://web.dev/articles/defining-core-web-vitals-thresholds
12. web.dev, *Container queries and units in action* — https://web.dev/articles/baseline-in-action-container-queries
13. Apple, *HIG: Layout* — https://developer.apple.com/design/human-interface-guidelines/layout
14. Apple, *HIG: Accessibility* — https://developer.apple.com/design/human-interface-guidelines/accessibility
15. Material Design 3, *Breakpoints* — https://m3.material.io/foundations/layout/breakpoints
16. Material Design 3, *Touch targets* — https://m3.material.io/foundations/designing/structure
17. Material Design 3, *Bidirectionality & RTL* — https://m3.material.io/foundations/layout/bidirectionality-rtl
18. WHO, *Disability and health* — https://www.who.int/news-room/fact-sheets/detail/disability-and-health
19. accessibility.build, *Web Accessibility Lawsuit Tracker 2026* — https://accessibility.build/research/accessibility-lawsuits
20. Deque, *WCAG 2.2 updates* — https://dequeuniversity.com/resources/wcag-2.2/
