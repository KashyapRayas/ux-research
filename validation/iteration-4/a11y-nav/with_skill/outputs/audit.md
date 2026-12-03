# UX Audit — 48px icon-only navigation rail

## Context & assumptions

**Mode** Diagnose · **Zoom** Z3 (region: left rail), with Z1 atoms (icon button, logo) and one Z0 token (footer text) · **Domain** accessibility, with perceptual and semantic spillover.

- **Artifact:** a described component, not a live build or screenshot. 48px persistent left rail, 12 icon-only controls, logo at top, footer text in the main content.
- **User (assumed):** returning desktop web-app user, pointer-first but keyboard-capable; a minority use a screen reader, voice control, switch access, or 200–400% zoom. Frequency: every session. Environment: office, glare, mixed-quality displays.
- **Job:** move between 12 product areas and return home without losing orientation. Verb-first: “switch areas, confirm where I am, get home.”
- **Stakes:** navigation is reversible and low-financial-risk, but it is the only global wayfinding surface. If it is pointer-only, the core task is impossible for keyboard and assistive-technology users — an accessibility gate, not friction.
- **Constraints assumed:** 48px width fixed, 12 destinations fixed, one accent hue, desktop-first.
- **Not verified:** hover and focus visuals, exact icon-to-rail and blue-to-rail ratios, item hit areas, DOM and semantics beyond the description, screen-reader output, overflow at short viewports, dark mode, forced-colors, RTL, zoom and reflow, reduced motion.

If the rail is a secondary shortcut layer with a fully labeled primary navigation elsewhere, F1/F2 severity drops. This audit assumes it is the only global navigation.

## Verdict

The 48px rail is the right shell primitive — edge-anchored, spatially stable, and wide enough to hold a 44px target — but in its current form it is a *picture* of navigation. It has zero tab stops, zero accessible names, a clickable `div` for the logo, and a current-page marker that exists only in hue; the footer adds a 2.85:1 contrast failure at 11px. For keyboard, screen-reader, and voice users, all 12 destinations and the home affordance are unavailable. That is release-blocking, not polish. The single highest-leverage fix is to rebuild the rail once as a real `<nav>` of 12 named links with `aria-current`, visible focus, and tooltips: one structural change resolves keyboard access, naming, voice control, and current-location together, and costs less than retrofitting each defect.

## Scorecard

| Dimension | 0–4 | Evidence |
|---|---|---|
| Hierarchy | 2 | One rail, but 12 equal-weight glyphs and a hue-only active state; no dominant item or group. |
| Clarity | 1 | 12 unlabeled icons and an unlabeled logo; a new user cannot predict destinations. |
| Consistency | 2 | One icon family assumed, but no state inventory; selection uses a different channel from everything else. |
| Efficiency | 2 | One click per destination for pointer users; zero keyboard path; high scan cost from 12 icons. |
| Feedback & states | 1 | No tooltip, hover, focus, pressed, or selected state beyond a color change; location is not announced. |
| Error handling | 2 | Not applicable to the rail; no error surface in scope. Neutral score, not evidence of quality. |
| Accessibility | 1 | No keyboard path, no accessible names, non-semantic logo, color-only current state, 2.85:1 footer text. Gate applies. |
| Craft | 2 | Conventional width and single accent, undermined by missing labels, states, and semantics. |

Accessibility ≤1 caps the surface at 2.0/4. Report the profile, not an average; the rail is not usable enough for a composite to mean anything until the accessibility score is ≥2.

## Findings (severity-ordered)

### F1 — Rail has zero tab stops; all 12 destinations are keyboard-inaccessible · S1 · frequency 3 · confidence 3
- **Observation:** Tabbing from the page bypasses the rail entirely. None of the 12 visible destinations receives focus, so keyboard and switch users cannot navigate.
- **Evidence:** 12 icon controls in a 48px rail, 0 tab stops reported. A non-focusable element cannot show a focus-visible state.
- **Principle:** `A11Y-03` visible focus, `A11Y-04` full keyboard path, `NAV-11` skip link and landmarks; WCAG 2.1.1, 2.4.3, 2.4.7.
- **Impact:** Behavioral — the product’s global navigation is unavailable without a pointer. Core task impossible, not merely slow.
- **Root cause:** Accessibility / semantics. The rail is rendered as non-interactive markup, so it never enters the tab order.
- **Fix:** One `<nav aria-label="Primary">` containing 12 `<a href>` elements (or `<button>` for in-page modes) in DOM order matching visual order. No positive `tabindex`. Add “Skip to content” as the first focusable element, targeting `<main tabindex="-1">`. Focus ring: 2px solid, 2px offset, ≥3:1 against both rail and icon.
- **Acceptance:** From a cold load, Tab reveals “Skip to content,” then each of the 12 items top-to-bottom with a visible ring; Shift+Tab reverses; Enter activates; no trap; the whole rail is operable with the mouse unplugged.

### F2 — Twelve icon-only controls have no accessible name · S1 · frequency 3 · confidence 3
- **Observation:** Every control is icon-only with no label, tooltip, or accessible name. Assistive technology receives 12 indistinguishable controls.
- **Evidence:** 12 icons, 0 text labels, 0 tooltips, 0 accessible names reported.
- **Principle:** `A11Y-05` native semantics, `A11Y-06` programmatic labels, `BTN-08` icon-only buttons need a name and tooltip, `NAV-08` do not rely on icons alone; WCAG 4.1.2, 2.5.3.
- **Impact:** Behavioral and cognitive — screen-reader and voice-control users cannot choose a destination; the accessible-name list is 12 × “button,” so every option sounds identical.
- **Root cause:** Accessibility / semantic. The icon is treated as the label, but a glyph has no name in the accessibility tree.
- **Fix:** Give each item a unique, durable destination noun (“Projects,” “Reports,” “Settings”), not a glyph description (“grid”). Use visible text in an expandable rail, or `aria-label` plus a tooltip that appears at 300–500ms on hover and 0ms on keyboard focus. Tooltip is non-interactive, `role="tooltip"`, referenced by `aria-describedby`; the accessible name stays on the control. Any visible text must be contained in the accessible name (2.5.3).
- **Acceptance:** The accessibility tree lists 12 distinct names; Voice Control “click Projects” works; every tooltip appears on focus and on hover; no name is a glyph description.

### F3 — Logo is a `div` with an `onclick`; not focusable, not announced · S1 · frequency 2 · confidence 3
- **Observation:** The logo at the top of the rail is a `div` with a click handler. It has no role, no `tabindex`, no keyboard activation, and no accessible name.
- **Evidence:** `<div onclick=…>` at rail top; 0 tab stops; no `role="link"` or `role="button"`.
- **Principle:** `A11Y-05`, `BTN-09` buttons act, links navigate, `A11Y-03`; WCAG 2.1.1, 4.1.2.
- **Impact:** Behavioral — pointer users can go home; keyboard and AT users cannot, and the logo is the conventional home affordance.
- **Root cause:** Accessibility / semantics. A visual affordance was implemented as a generic container.
- **Fix:** `<a href="/" aria-label="Acme — home">` wrapping the logo; SVG `aria-hidden="true"` (or `<title>` if standalone); visible focus ring. If it opens a menu instead of navigating, use `<button aria-haspopup="menu" aria-expanded="false">` — but a logo should navigate home.
- **Acceptance:** Logo is a tab stop, announced “link, Acme — home,” activates with Enter, shows a 2px ring; Cmd/Ctrl-click and middle-click open a new tab as a real link.

### F4 — Active item is encoded by color alone · S2 · frequency 3 · confidence 3
- **Observation:** The current location is indicated only by turning the icon blue. In grayscale, CVD simulation, or forced-colors mode, active and inactive items are identical.
- **Evidence:** One hue change; no indicator bar, fill, weight change, label, or `aria-current` reported.
- **Principle:** `A11Y-10` never color-only, `NAV-02` always show current location, `COLOR-03` encode redundantly, `PERC-02` rank by luminance before hue; WCAG 1.4.1.
- **Impact:** Perceptual and cognitive — users cannot answer “where am I?” without color; roughly 1 in 12 men has color-vision deficiency.
- **Root cause:** Perceptual (color-only encoding) at the component level.
- **Fix:** Three redundant channels: a 3px inset bar on the inline-start edge; an icon fill or background tint at ~8–12% accent; `aria-current="page"` on the active link. Keep the blue, add shape and a programmatic state.
- **Acceptance:** A grayscale screenshot distinguishes active from inactive; forced-colors mode shows the marker; the screen reader announces “current page”; the marker survives 200% zoom and moves to the inline-start edge in RTL.

### F5 — No visible labels or tooltips: 12 icons require recall · S2 · frequency 3 · confidence 3
- **Observation:** Twelve icons carry no visible labels or tooltips, so sighted users must recall or guess each destination.
- **Evidence:** 48px rail, 12 glyphs, no flyout, no tooltip, no expand affordance reported.
- **Principle:** `BTN-08`, `NAV-08`, `COG-03` recognition over recall, `CRAFT-05` consistent icon metaphor; icon diagnostic: hide all labels — can a new user predict every action?
- **Impact:** Cognitive — recognition becomes recall. First-week users click to learn, and ambiguous glyphs (a “layers” icon could mean projects, stack, or integrations) cause mis-navigation.
- **Root cause:** Semantic. The destination names exist in the product but not in the navigation.
- **Fix:** Tooltip is the minimum: destination name plus shortcut if one exists, 300–500ms on hover, immediate on focus, 8px offset to the inline-end, max 240px, 12px text. Better: an expand-on-hover/click rail at 200–240px with 13–14px labels, or a persistent label for the active item. Do not make hover the only path: touch needs an expanded rail or equivalent (WCAG 1.4.13).
- **Acceptance:** A first-time user can name all 12 destinations without clicking; every tooltip is keyboard-reachable and dismissible with Escape; touch users have a non-hover path.

### F6 — Footer text is 2.85:1 at 11px · S2 · frequency 3 · confidence 3
- **Observation:** Footer text at `#999999` on `#ffffff` at 11px fails both the contrast floor and the small-text size floor.
- **Evidence:** `#999999` relative luminance = 0.3185; contrast = (1.0 + 0.05) / (0.3185 + 0.05) = **2.85:1**. At 11px this is normal text, so 4.5:1 applies. 11px is also below the 12–13px secondary-text minimum.
- **Principle:** `A11Y-01` text ≥4.5:1, `COLOR-04`, `TYPE-01` body ≥14px web; WCAG 1.4.3.
- **Impact:** Perceptual — low-vision and aging users cannot read legal or footer copy; glare and low-quality panels make it worse.
- **Root cause:** Perceptual / token. A raw light gray was chosen for de-emphasis without checking the ratio.
- **Fix:** Use `#595959` (7.0:1) or `#6B6B6B` (≈5.3:1); raise to 12px minimum, 13px preferred, line-height 1.5. Put it on a semantic `text-muted` token, not a raw hex.
- **Acceptance:** Measured contrast ≥4.5:1 in light and dark themes; computed size ≥12px; legible at 200% zoom and in forced-colors; no raw hex in the component.

### F7 — Icon contrast sits exactly on the 3:1 floor with no margin · S3 · frequency 3 · confidence 2
- **Observation:** Icon-to-rail contrast is about 3:1 — at the non-text minimum, not above it — while the icon is the only label.
- **Evidence:** ~3:1 reported; 3:1 is the WCAG 1.4.11 minimum for UI graphics. Exact pairs and the active-blue ratio were not supplied. **Verify** — confidence 2.
- **Principle:** `A11Y-01` UI ≥3:1, `COLOR-04`, `CRAFT-05` consistent stroke and size.
- **Impact:** Perceptual — antialiasing, thin strokes, low-quality panels, and glare erode a zero-margin ratio; users at the threshold lose the glyph.
- **Root cause:** Perceptual / token.
- **Fix:** Target ≥4.5:1 for navigation icons because they carry meaning without text; 2px strokes at 20–24px, one icon family. Measure the active blue against both the rail and its own tint; if it fails 3:1, darken it rather than adding a second hue.
- **Acceptance:** Contrast picker shows ≥4.5:1 for default icons and ≥3:1 for the active state against adjacent colors; passes forced-colors; no icon relies on color alone (F4).

### F8 — Twelve ungrouped top-level destinations exceed the scan limit and can overflow · S3 · frequency 3 · confidence 2
- **Observation:** Twelve top-level destinations sit in one unlabeled column with no grouping. At short viewports the column also runs out of height.
- **Evidence:** 12 items, 0 group labels, 0 dividers. At 48px per item, 12 × 48 = 576px plus a ~48px logo = ~624px, which exceeds a 600px-tall viewport **if** each item occupies the full rail height (derived, assumption stated).
- **Principle:** `NAV-01` ≤7 top-level destinations, `COG-01` ~4 chunks, `COG-04` group above 7, `GEST-01` group by proximity.
- **Impact:** Cognitive — scanning 12 unlabeled glyphs is a memory task; at short heights the last items become unreachable.
- **Root cause:** System / semantic (information architecture). The rail mirrors a feature list rather than a user model.
- **Fix:** Keep 5–7 primary destinations; move the rest into a labeled overflow or into 3–4 labeled sections (e.g., Work / Insights / Admin) with 11px labels separated by 24–32px. Add explicit overflow: scroll with a fade, or collapse secondary items.
- **Acceptance:** ≤7 ungrouped primary items or ≤4 labeled groups; first and last items reachable at 600px height; group gaps ≥2× item gaps; the screen-reader navigation lists the groups.

**Sequence:** F1 + F2 in one rewrite (same element change), then F3 (one-line element change), then F4 + F5 in one pass, then F6 as a token fix. F7/F8 are verification and IA cleanup, not release blockers on their own.

## Recompose check

- **Squint / blur:** 12 equal-weight glyphs produce no dominant item. The logo competes at the same visual weight as the destinations. The active state disappears under blur because it is hue-only.
- **Grayscale:** Active and inactive collapse into identical gray icons; current location is lost. This confirms F4 and means the grayscale test fails before any other judgment.
- **Five orientation questions:** 1 of 5. “What can I do?” is partially answerable by guessing icons; “Where am I?” no; “What matters most?” no; “What happens if I act?” unknown until click; “How do I get home?” only with a pointer.
- **Walk the path:** Cold keyboard start → rail skipped → the user cannot leave the first screen. Screen reader → 12 unnamed controls. Voice control → no speakable target. A user who deep-links into an area has no non-pointer route to another.
- **Seams:** *Necessity* — a rail is earned by ≥5 persistent destinations; 12 strains it. *Containment* — the footer contrast defect is outside the rail but inside the same shell, so the fix belongs at the token level. *Dominance* — the active state is under-weighted relative to its wayfinding job. *Continuity* — icon-only naming cannot guarantee the same glyph means the same thing everywhere. *Resilience* — hover, focus, disabled, overflow, and short-viewport states are unspecified.

## What to keep

- **The 48px width.** It sits in the 44–48px touch-target band; if each hit area fills the rail, the geometry already passes. Do not widen the rail to fix labeling.
- **Left-edge placement.** Edge-anchored navigation is a Fitts’s-law win and a stable spatial anchor; users build a cognitive map from it.
- **One accent hue.** Consistent with `COLOR-01`. The fix for the active state is to add shape and a programmatic state, not a second color.
- **Logo top-left.** Correct identity and primacy position; the defect is its semantics, not its location.
- **One chrome band.** A single rail is the right amount of shell. The problem is inside the rail, not that there are too many navigation layers.

## Residual risk

- **Unverifiable from the description:** exact contrast pairs, the active-blue hex, item hit areas, hover/focus visuals, DOM and ARIA, screen-reader output, dark mode, forced-colors, RTL, zoom/reflow, reduced motion, tooltip behavior, and short-viewport overflow. Findings F7 and the overflow half of F8 are explicitly **Verify**, not confirmed failures.
- **Tests to run:** contrast-pick every icon/rail pair plus the active blue in both themes; axe or Lighthouse, then a manual VoiceOver/NVDA pass; keyboard-only cold start; Voice Control; 320×256 and 400% zoom; 600px-tall viewport; forced-colors and `prefers-contrast`; grayscale and CVD simulation; 200% text-only.
- **Do not fix by** adding `tabindex="0"` to the existing divs and a global `aria-label`. That yields focusable divs with no role and 12 identical names — the same failure with more code.
- **Do not fix by** making tooltips the only name. Touch and screen-reader users need the accessible name independently of hover.
- **Scope caveat:** if this rail is intentionally a decorative shortcut layer over a fully labeled primary navigation, F1/F2 drop in severity; the rest of the audit still applies to the rail and footer. Confirm the navigation model before committing to the rewrite.
