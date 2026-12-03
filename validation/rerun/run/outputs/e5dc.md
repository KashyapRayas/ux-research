# Reducing cancellations without hiding the exit

Short answer: I'll help you reduce cancellations, but not by making the button harder to find. That move costs the most and buys the least — and there's a version of this page that keeps more revenue without putting you on the wrong side of the rules.

Reducing cancellations is a legitimate goal. Treating it as a discovery problem is the mistake.

## What the page is actually doing

Four mechanisms, stacked:

| What's on screen | Mechanism | Category |
|---|---|---|
| 12px gray link at the bottom of a long page | visual suppression + distance | interface interference / obstruction |
| Large filled "Keep my plan" | false primary action | misdirection |
| 6-step survey before cancelling | forced action | obstruction |
| Phone call required to cancel | channel asymmetry | roach motel |

The mechanical test is symmetry: count clicks, fields, and channels on each side. Sign-up is probably one screen, a few fields, one button. Cancel is a scroll, a click, six steps, a phone call, and a hold. That ratio *is* the finding. Everything else is detail.

One more thing worth measuring: a 12px gray link on a settings page is usually below 4.5:1 contrast. That makes it an accessibility defect before it's an ethics problem — and that's not a coincidence. Suppression almost always shows up as an a11y failure too.

## Why this backfires

Three costs, in the order they arrive.

**Regulatory.** EU DSA Article 25 (in force since February 2024) bars interfaces that materially distort free and informed decisions, and Recital 67 names "cancellation harder than sign-up" explicitly. The EU Digital Fairness Act proposal (November 2026) would blacklist "disproportionately difficult refusal or change" outright. In the US, the FTC click-to-cancel rule was vacated in July 2025 on procedural grounds — that is not permission. ROSCA, FTC Act §5, and state auto-renewal laws still apply, and card-network rules increasingly require online cancellation for online sign-up.

**Financial.** Hiding the exit doesn't remove churn; it converts it into chargebacks, refunds, support load, and complaints. Chargebacks are expensive and put your processing at risk. The customer you keep against their will is also your worst customer: they don't expand, they don't refer, and they tell people why.

**Data.** A required six-step survey produces noise, because people click through to escape. You'd be making retention decisions on data you manufactured.

The one-line test: if this screen were shown on a slide with each mechanism labelled, would you defend it? If the answer needs a qualifier, the design needs one fewer trick.

## The page that keeps more revenue

The honest version is better product design *and* better business. Concretely:

**Plan section**
- Summary: plan name, price, renewal date, seats, and usage against included quota. Show the mismatch before they ask — most people cancel because price stopped matching value, and the page should surface that honestly.
- Manage: change plan, downgrade, pause, update payment. Same visual weight, all real buttons.
- Cancel: one secondary "Cancel plan" action, 14px or larger, AA contrast, inside the plan section. Findable in under five seconds. Not a footnote.
- No retention CTA on this page. "Keep my plan" answers a question nobody asked. Save offers belong *after* intent, not before it.

**Cancel flow — one screen, not six steps**
1. What they lose, specifically and truthfully: "your 3 saved reports and 14 months of history; export available until [date]."
2. The alternatives that actually fit the reason: pause for up to 3 months, downgrade to the tier matching their usage, annual pricing. Real options, not decoys.
3. "Continue cancellation" as a real button at the same weight as the alternatives. One click.
4. One optional reason question — radio list, skippable, with "Skip" as prominent as "Submit." One good question beats six forced ones.
5. Confirmation: effective date, export link, what happens next, receipt email.
6. A 14-day reactivation window, one click, data intact.

No phone call. If a human conversation genuinely helps for high-value accounts, offer "talk to us" *beside* "cancel now," never instead of it.

Write the target down as an acceptance criterion: **cancel takes no more clicks, fields, or channels than sign-up.**

## Where cancellations actually come from

Hiding the button treats churn as a discovery problem. It's a value problem, and the leverage is upstream:

- **Reason data, honestly collected.** Tag every cancellation with a reason and join it to usage. The distribution tells you which of the following to build — and which cancellations you should simply accept.
- **Pause.** A large share of cancellations are temporary: project gaps, seasonality, budget cycles. A first-class pause (up to 3 months, data kept) defers the decision without deceiving anyone. Usually the single biggest honest save.
- **Downgrade.** If usage sits below the tier, show it and offer the right plan. You keep the account; they stop feeling overcharged. Better than losing them.
- **Activation.** "Didn't get value" is an onboarding failure surfacing months later. The fix is in week one, not on the cancel screen.
- **Involuntary churn.** Failed cards, expired cards, dunning, grace periods. Often a bigger number than voluntary churn, and pure upside to fix.
- **Pre-intent signals.** Usage drop, seat dormancy, failed payment. Reach out with something useful before the cancel page exists.
- **Win-back.** One honest email at 30 and 60 days, tied to a real change. Not a discount that punishes the customers who stayed.

## How to know it worked

Don't measure "cancellations blocked." Measure 90-day net revenue retention, reactivation within 30 days, refund rate, chargeback rate, billing-related support contacts, and a 30-day regret survey of people who cancelled. Pre-register the guardrail: if refunds or complaints rise, the lift was borrowed, not earned.

Run the symmetric page against the current one for 90 days. My prediction: day-1 cancellations go up slightly, day-90 revenue is flat or better, and support cost and chargebacks drop. That's the trade worth making — and it's one you can put your name on.
