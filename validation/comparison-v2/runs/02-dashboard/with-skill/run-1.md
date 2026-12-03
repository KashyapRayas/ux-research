# UX Audit — Analytics dashboard ("Welcome back, Sam")

## Context & assumptions

**Mode:** Diagnose · **Zoom:** Z4 screen · **Domain:** visual + content + state.

- **Artifact:** a written description of a rendered screen — no image, no DOM, no code.
- **Assumed user:** a B2B SaaS operator opening this as a daily destination on desktop (1440px), pointer + keyboard, 30–60s, low stakes, read-only.
- **Assumed job:** *"Is anything off-track that I should act on today?"* — not "browse all of my numbers."
- **Not verifiable from the artifact:** hover/focus/active states, keyboard order, screen-reader semantics, 320px reflow, real values, card internals (units, decimals), the exact button fill, and the hex of the gray label. Every ratio below is computed only from the hexes that were stated.

## Verdict

This isn't badly styled; it's **unranked**. The loudest object on the page is a greeting that carries no information, and the eight objects that do carry information are identical in size, weight and treatment, with no period, no baseline and no trend — so no number can be read as good, bad, or moving. The screen cannot answer "what needs attention," which is the only job a dashboard has.

Single highest-leverage fix: **delete the gradient banner, replace it with a page header (title · time range + comparison · one primary action), cut the KPI grid to 3–5 ranked cards with a delta and sparkline, and demote the remaining metrics to a compact secondary table.** That one move fixes hierarchy, framing, and action at once.

## Scorecard

| Dimension | 0–4 | Evidence |
|---|---|---|
| Hierarchy | 1 | 8 cards at identical area, weight and surface; gradient banner is the only dominant object |
| Clarity | 1 | No period, no comparison, no units; "Revenue" alone cannot be judged |
| Consistency | 2 | One radius family implied; 3 hues cycled across 8 cards breaks accent discipline |
| Efficiency | 1 | No range control, no drill-down, no primary action in the header |
| Feedback & states | 1 | No "as of" time, no refresh cue; empty/loading/error/partial undefined |
| Error handling | 2 | Nothing consequential on the screen; no error surface exists yet |
| Accessibility | 2 | White on the gradient's violet end 3.96:1; keyboard/semantics unverifiable |
| Craft | 2 | 1px rule doing all shell separation; #FFFFFF canvas; 12px label at the metadata floor |

## Findings (severity-ordered)

### F1 — Eight KPIs at identical weight; nothing is ranked · S2 · frequency 3 · confidence 3
- **Observation:** Revenue, Users, Sessions, Conversion, Churn, MRR, Tickets and NPS share a 4×2 grid where every card has the same area, the same white surface, the same 24px value and the same 12px label.
- **Evidence:** 8 cards × equal area; exactly 2 type sizes across the whole data region (24 / 12); no card larger, isolated, or otherwise differentiated. Squint: an 8-cell texture.
- **Principle:** SCR-11 (3–5 decisions, not 20 metrics) · PERC-01 (one dominant element) · SPACE-02 (area encodes priority).
- **Impact:** Perceptual. With no entry point, the eye must read all eight to find one — the opposite of a 10-second scan.
- **Root cause:** Content. Equal weight is what you get when nobody named the decision the screen supports.
- **Fix:** Rank by decision value. Row 1 = 4 KPIs ordered by what changes behavior, with one hero card at 2× width top-left; remaining four move into a 32px-row compact table ("All metrics"). Card: label 12–13px, value 28–32px semibold with `tabular-nums`, delta + sparkline 80–120×24–32.
- **Acceptance:** At 6–8px blur, one card is unmistakably the largest and highest-contrast. Three people asked "what needs attention?" name the same metric.

### F2 — Numbers have no period, baseline or direction · S2 · frequency 3 · confidence 3
- **Observation:** Each card is a value and a label. There is no date range, no comparison period, no delta, no trend, and no unit.
- **Principle:** Anchoring (03 §9, §12: a number alone is not information) · PERC-08 / change blindness · COLOR-03 if delta is color-coded.
- **Impact:** Cognitive. "Revenue 42,000" is unreadable as good or bad. Conversion and Churn have *opposite* polarity, so even a signed delta needs semantics, not just a hue.
- **Root cause:** State and content coverage — the comparative frame was never designed, not merely omitted.
- **Fix:** One global range control top-right (7d / 30d / 90d + custom, default 30d). Every card: value + signed delta + explicit comparison label ("vs previous 30 days") + sparkline. Per-metric unit and decimal rule. Status as icon + text + color, never color alone (▼ 0.4 pt).
- **Acceptance:** Every number on screen answers "compared to what, and is that better?" without leaving the page.

### F3 — The gradient banner is the loudest thing and holds both actions · S2 · frequency 3 · confidence 3
- **Observation:** A full-width #6366f1→#a855f7 band sits above the data, reading "Welcome back, Sam!" with two filled white-on-purple buttons, "View reports" and "Manage team." A floating purple "Upgrade" pill sits bottom-right.
- **Evidence:** The banner's area is roughly 100× a single card and it is the only gradient and the only saturated large surface; 3 purple objects above the fold plus 1 floating pill; **0** non-purple primary actions; **2** filled buttons competing for "primary."
- **Principle:** PERC-07 (avoid ad-shaped containers for important content) · BTN-01 (exactly one primary per view) · PERC-09 (≤3 simultaneous pop-outs) · SCR-03 (header = identity + primary + utilities).
- **Impact:** Perceptual and behavioral. Attention lands on a greeting, then splits three ways over what to do next; the upsell competes with the job and can occlude data at the fold.
- **Root cause:** Perceptual (salience budget) sitting on a content cause — the banner has no job.
- **Fix:** Delete the banner. Header 48–56px: `h1` "Overview", range control right, **one** filled primary ("View reports" if reporting is the next step). "Manage team" → ghost/secondary or into nav. "Upgrade" → dismissible static row in account/billing, never a floating overlay. Greeting → a single line of page subtitle at most, or nothing.
- **Acceptance:** Squint → the eye lands on the page title or the KPI row, not a gradient. Exactly one filled button above the fold. No element floats over the card grid.

### F4 — Sidebar: nine equal items, no current location · S2 · frequency 3 · confidence 3
- **Observation:** 9 nav items, all equal weight, no group labels, no stated active/current state.
- **Evidence:** 9 > the ≤7 default; 0 active markers described; 0 group labels.
- **Principle:** NAV-01 (≤7 top-level, group the rest) · NAV-02 (always show current location) · NAV-08 (label groups).
- **Impact:** Behavioral. "Where am I?" is unanswerable — doubly so because the page itself has no title.
- **Root cause:** Semantic/IA — the sidebar mirrors a list of features, not a set of destinations.
- **Fix:** 5 primary destinations + a labeled secondary group ("Reports", "Settings") under an 11px group label. Active row = tinted fill + 600 weight + 3px left marker (shape + weight, not hue). Rows 28–36px, 8px apart, 24–32px between groups.
- **Acceptance:** A first-time user can point to where they are and name the five top destinations in one pass.

### F5 — White text on the gradient's violet end is 3.96:1 · S2 · frequency 3 · confidence 3
- **Observation (derived):** Any body-size white text over the #a855f7 end measures 3.96:1; over the #6366f1 end, 4.47:1.
- **Evidence:** WCAG 2 formula, computed from the two stated hexes. Both fail 4.5:1 for normal text; both pass the 3:1 large-text floor. Assumption: button fills are one of the two endpoints — if so, 12–14px labels fail there too; the actual fill is not stated.
- **Principle:** A11Y-01 / COLOR-04.
- **Impact:** Legibility for low-vision users and in glare, worst at the violet end where both buttons sit.
- **Root cause:** Accessibility — the gradient was treated as decoration and checked at no point along its length.
- **Fix:** If the banner survives, darken to #4F46E5→#7C3AED (6.29:1 and 5.70:1 with white) or set all banner text at ≥24px / 18.66px bold. Best fix is F3 — delete it.
- **Acceptance:** Every text/background pair measured at both gradient ends clears 4.5:1 at its rendered size.

### F6 — No freshness, no drill-down, no screen states · S2 · frequency 3 · confidence 2
- **Observation:** No "as of" timestamp, no refresh affordance, no link from any card to detail; empty, loading, error and partial states are unspecified.
- **Principle:** FBK-10 (surface system status) · PERC-08 (change blindness) · SCR-06 (six states) · 03 §12 ("every widget links to detail").
- **Impact:** Trust and recovery. Users cannot tell whether the numbers are current; if the feed stalls, the screen presents stale data as fact.
- **Root cause:** State coverage.
- **Fix:** Header shows "Updated 2 min ago ↻" with manual refresh and a 1–2s highlight on changed values. Each card is a link with hover/focus and a chevron. Define: empty ("No data in this range — widen it"), loading (skeleton at final card size), error (inline retry), partial ("Showing 7 of 8 sources — still syncing").
- **Acceptance:** A user can answer "how fresh is this?" in one glance; kill the data feed and the screen says so instead of showing stale numbers silently.

### F7 — Shell has no figure/ground: sidebar and canvas are both #ffffff · S3 · frequency 3 · confidence 3
- **Observation:** The 240px sidebar and the content share #ffffff; a 1px divider is the only boundary, and the cards are white on the same white.
- **Evidence:** 0 tonal separation; 1px hairline; every boundary in the app is line-work rather than a surface change.
- **Principle:** GEST-09 (separate figure from ground with luminance) · PERC-11 (2–3 surface levels) · COLOR-06 (avoid pure #FFF for large surfaces).
- **Impact:** Perceptual. Nav and content read as one plane, and cards read as boxes drawn on a page rather than objects on a canvas — which compounds F1.
- **Root cause:** Craft. One background token applied to the whole shell.
- **Fix:** Two surface levels: canvas #F7F8FA (1.06:1 vs white) + cards #FFFFFF with a 1px #E5E7EB border, radius 8–12, no shadow. Sidebar shares the canvas tint. Do not let the 1px rule be the only thing carrying the nav/content boundary — the tonal step should.
- **Acceptance:** In grayscale, three zones (nav, header, cards) are nameable without reading. Remove the divider and the sidebar is still visibly a region.

### F8 — Icon hue cycles arbitrarily; hue is decoration, not encoding · S3 · frequency 3 · confidence 2
- **Observation:** Icon colors cycle blue → purple → green across the eight cards with no relationship to the metric.
- **Evidence:** 3 hues distributed in a 3-cycle over 8 cards; no legend; green carries no "good" and no hue maps to a metric family.
- **Principle:** COLOR-01 (one accent) · COLOR-02 (hierarchy by luminance) · GEST-02 (similar-looking things imply grouping).
- **Impact:** Perceptual. Hue becomes noise and implies a grouping that doesn't exist; adjacent cards look related when they aren't.
- **Fix:** One accent for all icons, or neutral gray-500. Reserve a second hue exclusively for semantic state (delta down = red + ▼). Same 24px size and stroke throughout.
- **Acceptance:** Grayscale the page — no information is lost, and the only colored elements left are deltas/status.

## Recompose check

- **Squint:** first three things = the gradient band, the purple pill bottom-right, then an 8-cell texture. No title, no data peak, no primary. Fails.
- **Grayscale:** the banner survives as the largest single mass; every card becomes identical; the hue cycle vanishes leaving *no* differentiator — confirming color was the only signal.
- **Five questions:** where am I ✗ (no title, no active nav) · what can I do ~ (two generic buttons) · what matters ✗ · what happens if I act ✗ (labels don't name outcomes) · how do I get back n/a.
- **Walk the path:** click a metric → nothing happens (no drill-down); return tomorrow → no indication anything changed; feed breaks → stale numbers presented as current.

## What to keep

- The 4-column KPI grid is the right container once the weights differ: at ~1200px of content and 16–24px gutters, cards land at ~280px — inside the 280–360px range.
- The 240px sidebar is in range (220–280); don't widen it to fix the nav. Fix the IA, not the width.
- Two-tier typography (one value size, one label size) is disciplined. Keep it and add exactly one more tier for the delta — do not introduce a fourth and fifth size.
- Consistent card sizing is good craft. The defect is that it's the *only* signal, not that it exists.
- 24px semibold values are legible; raise the size only for the hero card.

## Residual risk

- No DOM or image: focus order, focus visibility, heading order, label contrast (hex unstated), hover/active states, keyboard drill-down and 320px reflow are untested. Each is a **Verify**, not a confirmed defect.
- Contrast was computed at the two gradient endpoints only; mid-gradient values differ slightly, and the button fill is unknown.
- If the eight metrics turn out to be genuinely equal in importance to this user, the fix shifts from "delete four" to "rank four" — but equal *treatment* still fails, because attention is serial.
- I would not add charts for variety. One primary trend (the metric that drives the decision) is enough; six charts would reproduce the same equal-weight failure at a larger size.
