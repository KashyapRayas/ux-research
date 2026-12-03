# UX Audit — Analytics dashboard (default view)

## Context & assumptions

**Artifact:** a described screenshot of a desktop analytics dashboard. No DOM, live URL, or design file — all measurements are the values stated in the description plus geometry inferred from them.

**User (inferred):** "Sam" — a manager or operator who opens this screen daily, probably first thing, to decide whether the business is healthy and what needs attention. Not a first-time visitor; the greeting is being shown to someone who has been here before.

**Job (verb-first):** *assess whether anything is off, then go fix it.* Secondarily: report a number to someone else.

**Platform:** desktop web, pointer and keyboard. Sidebar visible, so ≥1024px assumed.

**Stakes:** decisions about revenue, churn, and support load. Wrong or uncontextualized numbers produce wrong priorities; these are not cosmetic metrics. No destructive actions on this screen.

**Success metric:** a user can answer "is anything wrong?" in under 10 seconds and reach the relevant detail in one click.

**What could not be verified:** hover, focus-visible, pressed, disabled, and loading states; keyboard order; screen-reader names, heading order, and landmarks; responsive behavior at 320/768/1440/1920; whether cards link anywhere; whether the numbers have units, decimals, or tabular figures; real data values; exact type sizes and grays beyond those stated; the button label size; and the sidebar's active state. Nothing below claims a test that was not run.

**Contrast assumption:** "white-on-purple buttons" is read as white label text on a purple fill. The ratios below hold in either polarity, because contrast is symmetric — purple text on white measures the same as white text on purple.

## Inventory

```
Z4 Screen: Analytics dashboard — default
  Regions: sidebar (240px) | content top (gradient banner) | KPI grid (4×2) | floating pill (bottom-right)
  Components: 9 nav items · 1 gradient banner · 1 greeting · 2 filled buttons ·
              8 KPI cards (icon, 24px value, 12px label) · 1 floating "Upgrade" pill
  States present: default only
  States missing: loading · empty/new account · zero-range · partial data (one source down) ·
                  stale · per-module error + retry · permission-denied · offline ·
                  hover / focus-visible / active / disabled on nav, cards, buttons, pill
  Header inventory: title 0 · time range 0 · refresh timestamp 0 · primary action 0
  Per-card inventory: comparison 0/8 · period 0/8 · delta 0/8 · trend 0/8 · unit 0/8
```

## Verdict

The raw materials are close: a 240px sidebar inside the 220–280px range, a disciplined 24/12 type pair inside each card, one aligned grid, borders instead of shadows, and a single indigo–purple hue family rather than a random rainbow. What breaks is distribution, not taste. The loudest object on the page is a gradient greeting; the eight objects that carry the information are identical in size, weight, and salience; none of them states a period, comparison, unit, or trend; and the page has no title, time range, freshness cue, or primary action. The result answers none of the questions a person opens a dashboard to ask — *is anything wrong, what needs me, what changed* — and routes nowhere. The single highest-leverage fix is to replace the banner-first, eight-equal-tile layout with a 48–56px header (title, 30-day range, "updated" timestamp, one primary action) and a 3–5 tile KPI row where each tile carries value + delta vs the previous period + sparkline, with one primary trend and a "needs attention" list beneath.

## Scorecard

| Dimension | 0–4 | Evidence |
|---|---|---|
| Hierarchy | 1 | Squint: a full-width gradient band, then 8 identical cards, then a floating pill. Zero first reads among the metrics; the decorative element outranks the content. |
| Clarity | 1 | 0/8 cards say what period they cover or what "good" looks like. No page title. "View reports" does not name the report or the destination. |
| Consistency | 2 | Type, spacing, and grid are consistent; color is not — 3 icon hues, 2 accent surfaces, a gradient, and no evidenced nav active state. |
| Efficiency | 1 | No range control, no evidenced drill-down, 8 metrics to scan before finding the one that matters, no primary action to leave the screen with. |
| Feedback & states | 1 | Default only. No freshness timestamp, no range state, no per-module loading/error/stale. Cannot confirm any non-default state exists. |
| Error handling | 1 | No per-module error or retry is visible; a failed query would plausibly blank the grid. Unverified. |
| Accessibility | 1 | Measured AA failure on the only two actions (4.47:1 → 3.96:1 at body size) and 12px labels at risk. Keyboard, focus, semantics, and AT unverified. **Gate:** caps overall at 2.0. |
| Craft | 2 | Deliberate 24/12 card hierarchy, aligned grid, no shadow stacking, no chart junk. Undercut by a decorative gradient, hue rotation, and a floating promo. |

**Profile:** 1 + 1 + 2 + 1 + 1 + 1 + 1 + 2 = 10/32 → **1.3 / 4**. The accessibility gate would cap the score at 2.0; the cap does not bind because the other dimensions are already below it. This is below "adequate" (2) on six of eight dimensions — consistent with "feels off" rather than "looks ugly."

## Findings (severity-ordered)

Ranked by severity band, then frequency × confidence. S2 = task possible but slow, confusing, or error-prone.

### F1 — KPI grid: eight equal cards with no delta, period, or trend — the screen cannot say what changed · S2 · frequency 3 · confidence 3

- **Observation:** A 4×2 grid of eight identical cards — Revenue, Users, Sessions, Conversion, Churn, MRR, Tickets, NPS. Each is an icon, a 24px semibold number, and a 12px gray label. There is no comparison, baseline, sparkline, unit, or time range anywhere on the screen.
- **Evidence:** 8 KPIs against a 3–5 default; 0/8 cards show a delta or "vs previous period"; 0 timestamps; 0 sparklines; mixed cadences and owners in one undifferentiated row (acquisition, revenue, support, satisfaction). Card values are 24px against a 28–36px recommendation for KPI values, so the number is not even the loudest thing in its own card.
- **Principle:** `SCR-11` — dashboard = 3–5 decisions, not 20 metrics; composite §12/§9 — KPI = value + delta + baseline + sparkline; **anchoring** — a number without a comparator is not information.
- **Impact:** Perceptual and cognitive. There is no first read, so attention is spread evenly across eight numbers; none of them answers "higher or lower than what?", so the user must hold eight values in working memory (capacity ≈4) and fetch context elsewhere. The screen's job — "is everything OK?" — is unanswerable.
- **Root cause:** Perceptual (missing hierarchy) + Content (missing comparison and period). The comparison omission is the upstream cause; equal card size is the symptom.
- **Fix:** Cut to 3–5 tiles chosen by the decision the team actually makes — e.g. MRR, churn, conversion, open tickets breaching SLA. Each tile: 12–13px label; 28–36px value, weight 600, tabular numerals; delta as "▲ 4.2% vs previous 30 days" with sign and arrow (color only as reinforcement); 80–120 × 24–32px sparkline. Row 2: one primary trend chart at 60–65% width (one question, labeled axes, 240–320px tall) and a 35–40% "Needs attention" list of 3–5 rows linking to records. Move Users, Sessions, NPS, and Revenue detail into an "All metrics" drill-down.
- **Acceptance:** ≤5 cards. Every number carries a period and a comparison. Squint shows one leading tile. A user can say "up or down vs last month" for each tile in under 5 seconds. Changing the range updates every tile coherently.

### F2 — Page header: no title, range, freshness, or primary action — no "you are here" and no next step · S2 · frequency 3 · confidence 3

- **Observation:** Content begins with the greeting banner. There is no page title, no date-range control, no "updated N min ago," and no action at the top right. The only actions are two buttons inside the banner and a floating Upgrade pill.
- **Evidence:** 0/4 header elements present (title, time range, refresh timestamp, primary action). The banner occupies the top of the content region at full width — the highest-attention band — and contains no system information.
- **Principle:** `SCR-03` — page header = identity + primary action + secondary utilities; composite §12 — time range and filters top-right; `NAV-02` — always indicate current location; `FBK-10` — surface system status.
- **Impact:** Behavioral. The user cannot tell what period the numbers cover, whether they are current, or what to do next; every visit ends in a navigation hunt. A revenue figure with no period is not a weaker figure — it is an ambiguous one.
- **Root cause:** Perceptual (wrong region owns the top) + state coverage (no freshness or range state).
- **Fix:** 48–56px header: `h1` "Overview" (20–24px), 12–13px "Updated 2 min ago · refreshes every 5 min," right-aligned range select (7 / 30 / 90 days, default 30, labeled "vs previous period"), one filled primary action matched to the job (e.g. "Create report"), overflow for export and settings. Keep the range and freshness in the URL/state so a shared link reproduces the view.
- **Acceptance:** Title is the `h1`. Range control visible without hover; changing it updates all widgets. Freshness is visible without interaction. Exactly one filled button in the header. The five orientation questions are answerable in under 2 seconds.

### F3 — Content top: a gradient welcome banner is the dominant element and holds two equal "primary" buttons · S2 · frequency 3 · confidence 3

- **Observation:** A full-content-width `#6366f1 → #a855f7` gradient reads "Welcome back, Sam!" and carries two filled white-on-purple buttons, "View reports" and "Manage team." It is the largest saturated area on the page and the first thing the eye lands on.
- **Evidence:** 1 gradient band spanning the content width; 2 filled buttons at equal weight (0 primary, 2 pseudo-primaries); 0 pieces of system status in the band; both button labels are navigation ("View…", "Manage…") rather than the screen's next action. The greeting is addressed to a returning daily user, for whom it carries no new information.
- **Principle:** `PERC-01` — one dominant element per view; `PERC-07` — avoid ad-shaped containers for important content; `BTN-01` — exactly one primary action; `COLOR-01/02` — one accent, hierarchy by luminance; teardown §11 #1 — no decorative gradients on functional surfaces.
- **Impact:** Perceptual and behavioral. First fixation goes to a greeting; the data is second. Two filled buttons cancel each other, so neither reads as the next step. Banner-shaped content is exactly what users have learned to filter out (banner blindness), so the one region with actions is also the region most likely to be ignored.
- **Root cause:** Perceptual (decorative element owns dominance) + semantic (a greeting where status belongs).
- **Fix:** Remove the banner from the default view. Show a welcome moment once — first login or empty state — not on every visit. Move "View reports" and "Manage team" into the header/nav at secondary weight, with the destination named. If a band remains, reserve it for an actionable alert ("2 data sources failed to sync · Reconnect") with one link; never a gradient, never two equal buttons.
- **Acceptance:** Blur test: the first blob is a metric, not a greeting. Grayscale: exactly one filled button on screen. Zero decorative gradients on functional surfaces. The banner region is either absent or carries one actionable alert with one action.

### F4 — Accessibility: the only two actions measure 4.47:1 to 3.96:1 — they fail AA at body size · S2 · frequency 3 · confidence 3 · release gate

- **Observation:** White label text on a fill that runs from `#6366f1` to `#a855f7`. Computed WCAG 2.x ratios: **4.47:1** at the indigo end and **3.96:1** at the purple end. Normal-size text requires 4.5:1; only large text (≥24px regular / ≥18.66px bold) may sit at 3:1. The 12px gray KPI labels are the other risk: at a common `#9CA3AF` they measure ≈2.54:1.
- **Evidence:** Hex values as stated; ratios computed with the WCAG relative-luminance formula. Both endpoints are below 4.5:1, so no position on the gradient passes for 13–16px labels. The 24px "Welcome back, Sam!" heading itself may pass as large text at 3:1; the button labels are the failure.
- **Principle:** `A11Y-01` / `COLOR-04` — text ≥4.5:1; WCAG 1.4.3.
- **Impact:** Low-vision users lose the only two actions on the screen. The 12px labels are the sole identifiers of eight numbers and sit at the smallest, lowest-contrast size on the page. This is a conformance failure, not a preference, and it gates release independently of rank.
- **Root cause:** Accessibility (token choice) + craft (gradient chosen for effect, contrast never measured).
- **Fix:** Do not set white on purple-500. Any filled control uses a fill that clears 4.5:1 with white — e.g. `#4338ca` (≈7.5:1) or darker; or use a white surface with indigo text (`#3730a3` on white ≈8:1). KPI labels move to a token at ≥4.5:1 (`#595959` ≈7:1). Verify the focus ring at 2px, 2px offset, ≥3:1 against both the control and the page.
- **Acceptance:** Every text/background pair measured ≥4.5:1 (≥3:1 for large text and UI boundaries), in both themes and on hover/focus. Focus visible on every interactive element. axe clean **plus** a manual keyboard and screen-reader pass — a clean scan alone is not evidence.

### F5 — Sidebar: chrome and canvas share `#ffffff` behind a 1px line, with nine flat items · S3 · frequency 3 · confidence 2

- **Observation:** The 240px sidebar and the main content are both `#ffffff`, divided by a 1px line. Nine nav items sit at equal weight; no group labels and no current-location marker are described.
- **Evidence:** 0 luminance steps between the frame and the work; 9 top-level items against a 3–7 default; 0 group labels; active state not observable in the artifact. The 1px divider is the entire boundary, so it disappears under a 6–8px blur.
- **Principle:** `PERC-11` / `GEST-09` — separate figure from ground with luminance, not outline alone; `NAV-01` — ≤7 top-level destinations, group the rest; `NAV-02` — always show current location; `NAV-08` — label groups.
- **Impact:** Perceptual and wayfinding. The frame merges with the content, so the eye has no "chrome vs work" boundary; with nine equal rows there is no anchor for "where am I?" and no grouping to predict destinations. Confidence is 2 rather than 3 because the active state may exist and simply not be described.
- **Root cause:** Perceptual (figure–ground) + system consistency (flat nav model with no active pattern).
- **Fix:** Give one surface a small luminance step — sidebar `#F7F8FA` on a `#FFFFFF` canvas, or the inverse — and keep the divider as reinforcement rather than the only cue. Group the nine items into 2–3 labeled groups (11px muted labels, 24–32px group gap). Active row: surface step + weight 500 + a 2px inset accent bar, not a full accent fill. Demote 2–3 destinations into "More" so ≤7 remain visible. Keep 240px and 28–32px rows.
- **Acceptance:** Squint: the frame separates from the content without relying on the divider. Grayscale: the active row is the most distinct item. ≤7 visible top-level items, each inside a labeled group. Deep-link any destination and the active marker is correct.

### F6 — KPI icons: blue/purple/green cycle with no rule — color is decoration, so it cannot signal status · S3 · frequency 3 · confidence 3

- **Observation:** The eight card icons rotate through blue, purple, and green. Nothing about the metric determines the hue; the sequence simply repeats every three cards.
- **Evidence:** 3 hues across 8 same-role cards; 0 meaning attached to any hue; 3 saturated elements above the fold (gradient band, white-on-purple buttons) plus 8 tinted icons and a purple pill. `PERC-09` caps simultaneous pop-outs at ~3; this screen has well over that.
- **Principle:** `COLOR-01` — one accent hue for interaction; `COLOR-10` — semantic colors are roles, not decoration; `GEST-02` — similar things look similar; `PERC-09` — ≤3 pop-outs.
- **Impact:** Cognitive and accessibility-adjacent. Users learn that color is arbitrary, so the one place color should carry meaning — churn rising, tickets breaching SLA — has no signal value left. Red and green cannot be introduced later without relearning. Under CVD the hues separate poorly, but nothing is lost because nothing was encoded.
- **Root cause:** Perceptual (signal inflation) — color applied per element instead of per meaning.
- **Fix:** All KPI icons in one neutral tint (`#6B7280` or the text-secondary token), one icon set, 16–20px, 1.5–2px stroke. Reserve color for deltas and exceptions: sign + arrow + label, with green/red or a single amber "needs attention." One accent (indigo) for the primary action, selected nav, and focus only.
- **Acceptance:** Count accent hues on screen = 1 (plus semantic status). Icons are identically tinted. Grayscale: every status is still readable via sign, arrow, or text. CVD simulation changes no meaning.

### F7 — Bottom-right: a persistent purple Upgrade pill holds the cheapest target and competes with the task · S3 · frequency 2 · confidence 2

- **Observation:** A floating purple "Upgrade" pill sits bottom-right over the content, present on every visit.
- **Evidence:** 1 persistent floating promo; a third saturated purple element; it occupies the corner the eye reaches most cheaply and where a primary or help affordance would normally live; floating elements overlap content at narrow widths. Not verifiable: dismissal behavior, scroll behavior, and z-index.
- **Principle:** `PERC-03` — one isolate per group, ≤2–3 per screen; `BEH-16` — no pressure or dark patterns adjacent to core work; `CRAFT-08` — remove one thing.
- **Impact:** Perceptual and behavioral. It is motion-adjacent, persistent salience competing with the numbers; an upsell sitting next to the metrics a manager is judged on reads as pressure, and at 320px it covers rows.
- **Root cause:** Perceptual (competing salience) + strategy/content (a promo without an owner on the screen).
- **Fix:** Move upgrade to the sidebar footer or the account menu as a secondary text link with no fill. If it must persist, make it dismissible with a remembered 30-day suppression, dock it in the shell instead of floating, and guarantee no overlap at 320px and 400% zoom.
- **Acceptance:** Squint: the pill is not among the first three blobs. Dismissal persists across sessions. No overlap with content at 320px or 400% zoom. Upgrade is reachable from the account menu.

## Recompose check

**Squint / 6–8px blur.** First three blobs, in order: the gradient band, the 4×2 card texture, the floating pill. No individual metric survives, and the chrome/canvas boundary disappears because the only separation is a 1px line. That is the "feels off" in one sentence: the loudest thing carries no information, and the information is a flat texture.

**Grayscale.** The banner becomes a mid-gray band and stays dominant. The eight cards become identical rectangles — removing hue changes no rank, which proves hue was never doing hierarchy work. The two buttons read as two equal filled pills. Status is not encoded at all, so nothing is lost and nothing is gained: the color was decorative.

**200 ms flash.** "Welcome back, Sam!" and two buttons. Not one number is recallable. For a screen whose job is assessment, the first pass retrieves the greeting.

**Five orientation questions.** *Where am I?* Unanswered — no title, no active nav. *What can I do?* Two vague buttons plus an upsell. *What matters most?* Nothing; eight ties. *What happens if I act?* Unclear — "View reports" names no report. *How do I get back / undo?* No drill-down or return context exists yet.

**Thumbnail (25%).** Top band heavy, bottom-right heavy, middle flat. The composition is balanced as a poster and unbalanced as a tool: weight sits on decoration and promo, not on the content.

**Walk the path.** Open daily → scan eight numbers → cannot tell whether they are good → try "View reports" → destination unknown. Interrupt and return: no saved range, no freshness cue, so the user cannot tell whether what they see is current. Break a data source: no per-module error or stale state is specified, so the likely failure is an empty or wrong grid with no explanation. Repeat 20 times: the greeting is re-read every time and never pays for itself. At 320px: the 4-column grid has no stated collapse, and the floating pill overlaps content.

**Seams.** *Dominance* fails (Z3 banner outweighs Z4 content). *Necessity* fails (greeting, pill). *Resilience* fails (no loading/empty/error/stale). *Accessibility* fails (contrast on the only actions). *Continuity* unverified (nav active state, card destinations).

**After the proposed fix, re-run.** One header line (title, range, freshness, one action), one leading tile, one trend, one attention list. Squint yields a first metric; grayscale keeps the delta readable by sign and arrow; five questions are answerable in under 2 seconds; the range control makes "what changed" answerable without a second screen.

## What to keep

- **The 240px sidebar width.** Inside the 220–280px default; no reason to change it.
- **The 24px/12px card type pair.** Two sizes, clear rank inside the card, no decorative weight stacking. The issue is the value's absolute size (28–36px recommended), not the pairing logic.
- **The grid discipline.** One aligned card grid, consistent gutters, no card-in-card nesting, no shadow stacking, borders before shadows. This is the low-noise part of the design and should survive the rewrite.
- **The single hue family.** Indigo–purple is coherent raw material; the problem is that it is spent on a gradient, a pill, and decorative icons instead of one action and one status system.
- **No chart junk.** The instinct to lead with numbers rather than a wall of charts is right. Add one trend chart with a question, not six for variety.
- **The greeting copy itself.** "Welcome back, Sam!" is warm and well written. It belongs in a first-run or empty state, not in the permanent header.

## Residual risk

- **The 3–5 chosen metrics are a product decision, not a visual one.** I inferred a manager/operator job. Confirm which decisions this screen exists to support before deleting Revenue, Users, Sessions, or NPS; the wrong five are worse than the wrong eight.
- **Contrast is computed from stated hexes, not sampled pixels.** Assumes sRGB and 13–16px button labels. Measure the real pairs, including hover and focus, in both themes.
- **States may exist and simply not be described.** Loading, empty, stale, per-module error, permission-denied, and keyboard states were not observable. Score 1 means "unproven," not "proven absent" — run the state inventory before shipping the redesign.
- **Responsive behavior is unknown.** The 4-column grid's collapse point and the pill's overlap at 320px need a real viewport test, not an inference.
- **Do not fix this by adding.** The failure is not too little color, motion, or chart variety; it is a missing question and a missing comparator. Adding gradients, badges, or more cards will deepen the same defect.
- **Keep the first-run moment.** Removing the banner removes the only welcoming surface a new account has. Preserve it as an empty state with a connect-data path, not as a permanent header.
