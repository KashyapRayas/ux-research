# Dashboard Critique

**Short answer:** nothing on this page tells the user what matters. The dashboard is built from components (banner, KPI cards, sidebar) rather than from a decision. Every element has been given the same visual weight, so the page reads as a catalogue of numbers instead of an answer to a question. The "off" feeling is the absence of hierarchy, context, and point of view.

---

## 1. The core problem: no hierarchy anywhere

Hierarchy is the only mechanism that lets a person scan a screen in two seconds. This page removes it at every level.

- **Eight KPI cards, identical size and weight.** If Revenue, Churn, NPS and Tickets are visually equal, the design is asserting they are equally urgent. They are not. A user opens this page because one or two of these numbers are wrong. The layout gives them no way in.
- **Nine nav items, equal weight.** Same failure in the sidebar. No grouping, no section headers, no active state mentioned. Nine flat links is a list, not a navigation model.
- **Two filled buttons in the banner.** Two primaries means zero primaries. "View reports" and "Manage team" are unrelated tasks, so the user is being asked to choose between two destinations before they have read a single number.
- **Color is decorative, not semantic.** Blue, purple, green cycling per card encodes nothing — the color is assigned by position in the grid, not by meaning. Meanwhile purple is doing five jobs: brand, banner gradient, buttons, upgrade pill, and card icons. When one hue means everything, it means nothing.

## 2. The numbers have no context, so they are not information

This is the most serious issue after hierarchy. A number with no time range, no comparison, and no trend is not a metric — it is a string in a large font.

"4,281" is meaningless. "4,281, up 12% vs. last month, above the 4,000 target" is a dashboard.

Every card needs, at minimum:

1. **The value**, and its unit.
2. **A time window** — this is a 24px number for *what period*?
3. **A comparison** — vs. previous period, vs. target, or vs. forecast.
4. **Direction and magnitude** of change, with color used *only* here, where it means good/bad.
5. **A trend shape**, even a sparkline, because a delta alone hides whether a metric is recovering or collapsing.

There is no time-range control at the page level either, which means the whole grid is pinned to one undisclosed window. Users cannot answer the first question they will ask ("how are we doing *this week*?").

## 3. The metric set is not curated — it is assembled

Revenue and MRR overlap. Users and Sessions overlap. Conversion, Churn, MRR, Tickets and NPS have different owners, different cadences, and different units. Putting them in one 4×2 grid implies they are comparable and equally actionable.

NPS in particular does not belong here. It is a slow, qualitative, survey-based measure. It should not share a row with Tickets, which changes hourly and belongs to a support queue, not an executive summary.

**The test:** for each card, name the decision it drives and the person who makes it. Anything that fails the test should be a link, a detail view, or deleted. I would expect 3–4 of these eight to survive, and the rest to move into a secondary strip or an "all metrics" table.

## 4. Prime real estate is spent on decoration

The gradient banner occupies the highest-attention band on the page and delivers a greeting, two off-topic CTAs, and a brand gradient. "Welcome back, Sam!" is content a user reads once and then ignores forever. It consumes roughly the space of two KPI cards and pushes the actual data below the natural fold.

The floating purple "Upgrade" pill is worse: it floats over content permanently, competes with the page's real actions, and is the most saturated, most button-like element on screen. The user's eye lands on the monetization nag before it lands on Revenue.

Also, the banner's white-on-gradient buttons and the 12px gray labels both fail contrast in the realistic case — the gradient's light end and a light gray on white are the two most common contrast failures in dashboards of this style.

## 5. The sidebar is a flat plane, not a structure

The sidebar and content share `#ffffff` with a 1px divider. That is the weakest possible separation: the eye gets no spatial cue that navigation and data are different surfaces. It also makes the 240px column feel like wasted whitespace rather than a tool.

Combined with nine equal-weight items, the sidebar reads as an undifferentiated list of links — no current location, no grouping, no sense of where the user can go next.

---

## What I would change

**First, before any visuals:** write down the one question this screen answers and the one person it answers it for. "How is the business performing this month, and where do I need to act?" is a workable owner's question. Design against that sentence and most of the above resolves itself.

**Then, in priority order:**

1. **Replace the banner with a real page header.** Title, one-line scope, time-range selector (This week / Month / Quarter, with a custom option), a comparison toggle (vs. previous period / vs. target), and exactly one primary action (probably "Export" or "New report"). Greeting copy and "Manage team" move to the account menu.
2. **Tier the KPI grid.** Promote two or three metrics to hero cards with a large value, delta, sparkline, and target line. Demote the rest to a compact secondary row (smaller, single-line, no icons). Anything that is not watched daily goes behind "All metrics."
3. **Add context to every card.** Value, period, delta with direction, trend. Use red/green only for good/bad direction, never for decoration. Keep a single accent hue for brand and navigation.
4. **Curate the metric list.** Resolve Revenue/MRR and Users/Sessions redundancy. Move NPS out — it belongs in a customer-health view. Move Tickets to the support area unless he is the support owner.
5. **Restructure the sidebar.** Group into 3–4 sections with labels, cut to the 5–6 destinations people actually use, add a clear active state, and give the rail a distinct surface (`#fafafa` or a tint) so content and navigation separate without a hard border.
6. **Retire the floating upgrade pill.** Put upgrade in the account menu or a single inline prompt that appears once, contextually, and never occludes data.
7. **Check the reading order.** With this much flat weight, tab order and screen-reader order become the only structure a keyboard or AT user gets. Card headings should be real headings, deltas should be announced with their direction and period, and charts need text equivalents.

## The one-sentence version

This is a *metrics shelf*, not a dashboard: it lists numbers the team has, rather than answering the question the user came with. Fix the question first, then give two or three numbers the space and context to be read, and let everything else recede.
