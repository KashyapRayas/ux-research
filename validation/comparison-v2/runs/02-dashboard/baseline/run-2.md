# Dashboard Critique

**Diagnosis: this page is styled, not designed.** Every element has been given a visual treatment, but almost nothing has been given a *priority*. That's why it "feels off" even though nothing is individually broken — there's no answer to "where do I look first, and what should I do?"

---

## The root cause: uniform weight everywhere

Count the things shouting at equal volume: a full-bleed gradient banner, eight identical KPI cards, nine identical nav items, two filled primary buttons, and a floating purple pill. Nothing on the page is quieter than anything else, so the user's eye has no path.

The one element that *is* visually loudest — the gradient banner — contains no information. So the strongest visual moment on an analytics screen is a greeting. Meanwhile the actual data sits in a flat 4×2 field of equal-weight boxes. The page spends its hierarchy budget on decoration.

A dashboard's job is to answer two questions in under five seconds: **is anything wrong, and what should I do about it?** Right now the honest answer to both is "read all eight cards and decide for yourself."

---

## Region by region

### The hero banner
- **It costs the most valuable pixels on the page and returns nothing.** ~180px of above-the-fold space on a page people visit daily, spent on a one-time greeting. Greet people once, in the first session, or not at all.
- **Two filled buttons means zero primary actions.** "View reports" and "Manage team" have identical weight, so neither reads as the thing to do. Pick one.
- **"Manage team" is not an analytics task.** It's an admin/settings concern. It belongs in the sidebar footer or account menu, not competing with the core workflow.
- **Contrast failure.** White text on the light end of that gradient (`#a855f7`) lands around 3.3:1 — under the 4.5:1 threshold for body text. The white buttons nearly dissolve into the purple.
- The gradient itself is the loudest color on the page and is attached to the least important content. That's backwards.

### The KPI grid — the real problem
Eight cards, one plane, no argument.

- **These metrics don't belong in the same grid.** Revenue, MRR, Users, Sessions, Conversion, Churn, Tickets, NPS span finance, acquisition, product, support and CX. That's not a dashboard, it's a company scoreboard — and nobody can act on a scoreboard. Pick an audience and a decision: *"Is acquisition healthy?"* (Sessions → Users → Conversion → Churn) or *"Is revenue on track?"* (MRR, Revenue, Churn, Expansion). Eight unrelated numbers in a grid is the visual equivalent of "here is everything we have."
- **No number here is interpretable.** A value with no period, no comparison, and no trend is trivia. `$48,210` — good? bad? versus what? Every KPI needs three things: a **denominator** (this month), a **comparison** (vs. last month / vs. target), and a **direction** (delta + sparkline). That single change does more for this page than any restyle.
- **Directionality isn't encoded.** Churn going up is bad; Revenue going up is good. With identical cards, a user can't tell those apart at a glance. Color should carry *state*, not decoration.
- **No size differentiation.** If MRR matters most, it should be twice the size of NPS. Equal cards imply equal importance, which is false.

### Color and icons
- Blue/purple/green cycling by index is **color as noise**. It encodes nothing, teaches users to ignore color, and burns the palette that should be reserved for meaning (good / warning / bad).
- Colored icon chips also eat the card's best space. If the icon isn't aiding recognition, it's furniture.
- Icons as the only differentiator are also an accessibility liability — meaning carried by hue alone.

### Numbers and typography
- **24px semibold is close to the label's league.** Value and label need a much wider gap, and the label should sit *above* the value as an eyebrow (scan first, then read) or be much quieter below.
- **12px gray labels** are under the comfortable reading size and will fail at high density. Nudge to 13px and darken.
- No evidence of **tabular figures**, consistent decimal precision, or unit treatment. `$48,210` vs `48.2K` vs `0.034` in the same grid destroys scannability. Set one format rule and hold it.

### Sidebar
- **Same background as content, separated by a hairline** — at 240px this reads as "content slid left," not as a distinct navigation region. It also wastes the cheapest hierarchy cue available. A whisper-tint (`#F8FAFC`) or a subtle elevation does the work with no added noise.
- **Nine equal-weight items is a list, not a system.** Nine is at the edge of comfortable scanning even with grouping. Cluster into 3 groups with quiet section labels (e.g. *Analyze* / *Manage* / *Admin*), give the active item a real state (fill + weight, not just a tint), and demote the two or three rarely-used admin items behind a disclosure.

### The floating "Upgrade" pill
- Floats over content at bottom-right — it will collide with table footers, pagination, and any future FAB, and it permanently occupies the corner where "scroll for more" affordance lives.
- **Same purple family as the brand banner and the CTA**, so the commercial ask competes with the product's own primary action.
- Move it to the sidebar footer or top-right as a quiet secondary; make it dismissible; don't let it float over data.

---

## What's functionally missing

Beyond style, the page is missing controls no analytics dashboard can ship without:

1. **Page title + one primary action** in a real header ("Overview", with *Export* or *Create report*).
2. **Date range picker** — the single most-used control on the page. Without it, every number is out of context.
3. **Comparison toggle** (vs. previous period / vs. target).
4. **Filters / segment** — by plan, channel, region.
5. **"Last updated" timestamp.** Trust in analytics dies without a freshness signal.
6. **Drill-down affordance** — every KPI should be a door to its detail view. Right now the cards are dead ends.
7. **States** — empty, loading (skeleton, not spinner), partial-data, error. Never specified, always needed.

---

## What I'd do, in priority order

**P0 — make the page answer its question**
- Kill the gradient banner. Replace with a compact header: `Overview` · date range · comparison toggle · one primary action · last-updated.
- Rebuild the KPI row around **one audience and one decision**. Lead with 1–2 dominant metrics (larger, with a real trend chart). Demote the rest to a compact secondary strip or a small table.
- Give every KPI a period, a delta with direction and semantic color, and a sparkline. Make each card a link to its detail.

**P1 — restore hierarchy**
- Tint the sidebar and group the nine items into three labeled clusters with a true active state.
- Move "Manage team" to the sidebar footer. Remove the second filled button.
- Recolor: neutral by default, color reserved for state (positive / negative / attention). Drop the cycling icon palette.

**P2 — polish**
- Typography pass: label eyebrow above a larger value, tabular figures, one number format.
- Move the Upgrade pill out of the content area, make it dismissible, and pull it off the brand purple.
- Define the responsive grid: 4-up → 2-up → 1-up, and specify empty/loading/error.

---

## The shape I'd aim for

```
┌──────────────────────────────────────────────────────────────┐
│ Overview            [Last 30 days ▾]  [vs. prev ▾]  [Export] │
├──────────────────────────────────────────────────────────────┤
│  MRR  $142.8K  ▲ 6.2%     │  Churn  2.1%  ▼ 0.3pt  ⚠         │  ← 2 dominant
│  ~~~~~~~~~~~~~~~~~~       │  ~~~~~~~~~~~~~~~                  │
├──────────────────────────────────────────────────────────────┤
│  Revenue ▲  Users ▲  Sessions ▲  Conversion ▲                 │  ← compact
│  (quiet, single line each, delta only)                        │
├──────────────────────────────────────────────────────────────┤
│  the chart that explains it                                   │
└──────────────────────────────────────────────────────────────┘
```

The test I'd hold this to: **a new user should be able to say what's healthy, what's broken, and what to click next — without scrolling.** Today the page can't pass that, and it's not because of the colors.
