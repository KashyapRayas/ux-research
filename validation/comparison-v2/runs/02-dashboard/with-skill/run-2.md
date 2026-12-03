# UX Audit — Analytics Dashboard

## Context & assumptions

Desktop web analytics dashboard for a manager/operator who checks it daily. Assumed job: *see what changed, judge whether it is good or bad, and decide where to look next.* Stakes are business decisions, not safety-critical. Success would be answering "what needs attention?" in under ten seconds and reaching the relevant detail in one click.

Not verifiable from the description: hover/focus/loading/empty/error states, whether cards link anywhere, real values and units, responsive behavior, keyboard and screen-reader behavior, the exact gray used for labels, and the exact button fills.

## Verdict

The components are orderly and the labels are plain, but the screen is a **metric inventory with a promo banner on top**, not a dashboard. Eight equally weighted numbers have no period, baseline, trend, or action, so the user cannot tell what is good, what changed, or what to do. The indigo-to-purple welcome banner is the loudest element and does the job the page header should do, while two equal filled buttons and a floating "Upgrade" pill compete with the data. The highest-leverage fix is to delete the banner, name one decision, and show 3–5 ranked KPIs with a period, comparison, and trend under a single time range. That one change repairs hierarchy, comprehension, and most of the "off" feeling.

## Scorecard

| Dimension | 0–4 | Evidence |
|---|---|---|
| Hierarchy | 1 | Gradient banner dominates; 8 identical cards; no primary action or page title |
| Clarity | 2 | Labels are plain nouns, but no time frame, units, baseline, or "so what" |
| Consistency | 2 | One card component reused, but 3 icon hues cycle with no semantic rule |
| Efficiency | 2 | No range control or drill-down described; 9 flat nav items to scan |
| Feedback & states | 1 | No refresh timestamp; empty/loading/error/partial states undescribed |
| Error handling | 2 | No destructive actions here; state coverage unspecified |
| Accessibility | 2 | Computed contrast risk on banner buttons; focus/keyboard/AT unverified |
| Craft | 2 | Exact generic AI gradient; sidebar and content collapse into one white plane |

## Findings (severity-ordered)

### F1 — Eight bare KPIs with no period, baseline, or trend answer no question · S2 · frequency 3 · confidence 3

- **Observation:** The first content region is a 4×2 grid of eight equal cards: Revenue, Users, Sessions, Conversion, Churn, MRR, Tickets, NPS. Each is a 24px number and a 12px gray label. There is no time range, comparison period, delta, sparkline, or stated link to detail.
- **Evidence:** 8 KPIs (registry default is 3–5); 4 columns × 2 rows; all cards the same size and weight; zero comparison values.
- **Principle:** `SCR-11` (dashboard = 3–5 decisions, not 20 metrics); `COG-01`/`COG-03` (working memory, recognition over recall); `SPACE-02` (area encodes priority).
- **Impact:** "Revenue" could mean today, this month, or all time. A number without a baseline is not information: the user must remember last week's value to judge it, and cannot see direction. The equal grid gives the eye no entry point, so all eight are read or none are.
- **Root cause:** Perceptual and content. The dashboard was assembled as a catalogue of available metrics rather than derived from a decision someone makes.
- **Fix:** Define the screen's decision first. Keep 3–5 KPIs, ranked by decision value; each shows value + unit, delta vs the previous period, a 24–32px sparkline, and the period label. Put one global range control (default 30 days, presets 7/30/90) top-right. Make each card a link to a filtered detail view. Drop the decorative cycling icon hues; use one accent only for a metric that needs attention.
- **Acceptance:** In a 5-second test, four of five viewers name the same top metric and the comparison period. Changing the range updates every card and delta coherently. Squint test shows one dominant card; grayscale still ranks the cards. Each card reaches a filtered detail view in one click.

### F2 — The gradient welcome banner outranks the data and replaces the page header · S2 · frequency 3 · confidence 3

- **Observation:** A full-width `#6366f1`→`#a855f7` banner reads "Welcome back, Sam!" with two filled white-on-purple buttons, "View reports" and "Manage team." There is no page title, no time range, and no primary action in a header.
- **Evidence:** The strongest emphasis channels — saturated full-width fill, largest type, two filled buttons — are spent on a greeting. The exact indigo→purple gradient is the canonical "generic AI" tell; removing it changes nothing about the product.
- **Principle:** `PERC-01` (one dominant element), `PERC-07` (ad-shaped containers trigger banner blindness), `BTN-01` (one primary per view), `SCR-03`/`SCR-05` (header = identity + primary action + utilities, top-right).
- **Impact:** Attention lands on a greeting that carries no task information. Two equal filled buttons make the next action ambiguous, and the banner pushes the actual data below the fold. "Where am I?" is answered by a greeting, not a page identity.
- **Root cause:** Perceptual. Emphasis was allocated by decoration rather than by the screen's job.
- **Fix:** Delete the banner. Replace it with a 56px page header: `h1` "Overview" left; time range and one primary action ("Create report" or similar) top-right. If the greeting must stay, make it 13–14px secondary text above the title. One filled accent control above the fold, maximum.
- **Acceptance:** Blur test: the first two reads are the page title and the primary action, not a banner. Exactly one filled accent control above the fold. The header contains identity, range, and action; no gradient promo block. Grayscale still shows one primary.

### F3 — White-on-purple banner text falls below 4.5:1 · S2 · frequency 3 · confidence 2

- **Observation:** The only stated purples are the banner stops. If the two buttons use a purple fill with white labels, those labels sit at 4.47:1 on `#6366f1` and 3.96:1 on `#a855f7`. If they are white-filled buttons with purple labels, `#6366f1` on white is also 4.47:1. Either reading fails normal-text AA at the indigo end; the violet end is worse.
- **Evidence:** Computed with `scripts/contrast.mjs`: `#ffffff` on `#6366f1` = 4.47:1; `#ffffff` on `#a855f7` = 3.96:1; `#6366f1` on `#ffffff` = 4.47:1. Both pass only the 3:1 large-text threshold.
- **Principle:** `A11Y-01` / `COLOR-04` (text ≥4.5:1). A gradient also makes contrast vary across a single label.
- **Impact:** 14px button labels are marginal to unreadable at the violet end; low-vision users and anyone in glare lose the primary controls. The failure is silent because it looks "fine" to normal vision.
- **Root cause:** Accessibility. A decorative gradient was chosen without checking text pairs at both ends.
- **Fix:** Remove the gradient or set buttons on a solid darker accent that measures ≥4.5:1 (e.g., a 600–700 step), or use white buttons with dark indigo text. Measure both stops, not the midpoint.
- **Acceptance:** Every text/background pair ≥4.5:1 for normal text and ≥3:1 for large text and UI boundaries, measured at both gradient ends. Re-check hover, focus, and disabled states.

### F4 — Sidebar and content share `#ffffff`, so chrome and work area read as one plane · S3 · frequency 3 · confidence 3

- **Observation:** The 240px sidebar and main content are both `#ffffff`, separated only by a 1px divider.
- **Evidence:** Identical surface hex; one 1px line is the only boundary. No tone change, no elevation.
- **Principle:** `GEST-09` (separate figure from ground with luminance, not outline alone); `PERC-11` (2–3 surface levels); `CRAFT-03` (borders before shadows, but use them deliberately).
- **Impact:** The eye does not register where navigation ends and work begins. At a glance the screen reads as one flat sheet, which contributes to the "off" feeling even when individual components are fine. If the divider is also low-contrast, it fails the 3:1 UI boundary threshold.
- **Root cause:** Perceptual. Separation was drawn as a line rather than as a surface relationship.
- **Fix:** Tint the sidebar (`#F7F7F8`) or the canvas (`#F7F7F8`) with content at `#FFFFFF`; keep one boundary, not both. If a border remains, ensure ≥3:1 against both surfaces.
- **Acceptance:** A grayscale screenshot shows two distinct planes without relying on hue. The boundary survives at 200% zoom and in forced-colors mode.

### F5 — Nine flat nav items give no grouping and no priority · S3 · frequency 3 · confidence 2

- **Observation:** The sidebar has 9 nav items, all equal weight. No groups or section labels are described.
- **Evidence:** 9 top-level destinations; registry default is ≤7; all items share the same weight.
- **Principle:** `NAV-01` (≤7 top-level, group the rest); `COG-04` (Hick's law); `NAV-08` (label groups, do not rely on icons).
- **Impact:** Every visit requires scanning all nine to find the one destination. Daily destinations and rare admin destinations look identical, so the sidebar cannot teach frequency. This is friction, not failure.
- **Root cause:** Semantic/structural. The nav mirrors a feature list rather than the user's mental model of monitoring vs managing.
- **Fix:** Group into 2–3 labeled sections, e.g. Monitor (Overview, Reports, Alerts) and Manage (Team, Billing, Settings), with admin items in a footer group. Cap visible top-level items at 7. Make the active item differ by fill + weight + a left bar, not hue alone.
- **Acceptance:** ≤7 visible top-level items in ≤3 labeled groups. In a 5-second test, four of five viewers point to Reports and Billing without scanning twice. The active item is distinguishable in grayscale.

### F6 — The floating "Upgrade" pill competes with the data and can occlude content · S3 · frequency 2 · confidence 2

- **Observation:** A purple "Upgrade" pill floats at the bottom-right, above the page.
- **Evidence:** It is a third accent-colored action on a screen that already has two banner buttons; it has no described dismiss or contextual trigger.
- **Principle:** `PERC-03`/`PERC-09` (limit pop-outs); `BEH-16` (no obstruction); `SCR-05` (reserve expected action positions).
- **Impact:** It steals attention from the KPIs and, at narrow widths, can cover table rows, pagination, or a contextual action in the same corner. A permanent upsell without dismissal erodes trust.
- **Root cause:** Perceptual/behavioral. A growth element was placed in the highest-salience floating layer rather than in account chrome.
- **Fix:** Move Upgrade to the sidebar footer or account menu. If it must float, make it dismissible, lower-emphasis (ghost/outline), and keep it clear of content and the bottom-right action zone. Verify no overlap at 320, 768, and 1280px.
- **Acceptance:** No overlap with content or pagination at any breakpoint. Dismissal persists for the session. Blur test does not rank it in the top three elements. It is reachable by keyboard with a visible focus ring.

## Recompose check

- **Squint:** The banner is the first blob; the eight cards merge into one even texture. No metric wins.
- **Grayscale:** Icon hues disappear and all eight cards become identical; the Upgrade pill and banner buttons remain the strongest shapes. Hierarchy is carried by color and decoration, not structure.
- **Five questions in ≤2s:** *Where am I?* Weak — a greeting, not a page title. *What can I do?* Two generic buttons plus Upgrade. *What matters most?* Nothing. *What happens if I act?* Unclear. *How do I get back?* The sidebar, if the active state is visible.
- **Walk the path:** There is no range to change, no refresh timestamp, no stated drill-down, and no described empty/loading/error state. Returning the next day gives no cue about what changed since the last visit.

## What to keep

- The 240px sidebar is inside the 220–280px range and leaves a workable content width.
- 24px semibold values are legible; the short noun labels are scannable.
- The 4-column grid is a sane desktop base once the number of cards drops and ranking is added.
- The restrained neutral base keeps the data calm; the problem is where accent and emphasis are spent, not the neutral palette itself.

## Residual risk

- **Verify:** KPI cards may already link somewhere; the artifact does not say. Test one click.
- **Verify:** values may include currency, percent, and units; if not, add them. `MRR` and `Revenue` are meaningless without a currency.
- **Verify:** 12px gray labels — 12px is acceptable for labels, but confirm the gray token reaches 4.5:1 on white.
- **Verify:** responsive behavior — the 4-column grid and fixed 240px sidebar have no described collapse. Test at 320, 768, 1024, and 1440px; aim for one KPI per card on mobile.
- **Verify:** hover, focus, active, loading, empty, error, partial, and permission states. None are visible here, and none should be assumed present.
- **Do not change:** the neutral surface palette and the plain labels until the ranking and baseline work is done; those are not the cause of the "off" feeling.
