# Subscription settings — cancellation review

**Mode:** Diagnose → Repair (with a refusal)
**Zoom:** Z4 screen, Z5 flow
**Domain:** interaction · content · strategy · accessibility
**Assumptions stated up front:** web product, self-serve monthly/annual subscription, card billing, consumer or prosumer audience, sign-up is 1–2 steps on the web. I have not seen hover, focus, keyboard order, or mobile behaviour — anything depending on those is marked *verify*.

---

## Short answer

No. I won't hide the cancel button, and I'd push back on the premise that it reduces cancellations at all. It converts *visible* churn into *invisible* churn — chargebacks, failed payments, angry support tickets, and one-star reviews — while creating a documented legal exposure. The 6-step survey plus phone call is the part I'd remove first, not the part I'd build on.

What's actually costing you subscriptions is almost certainly not that cancelling is too easy.

---

## Why the current screen is the problem, not the solution

**Observation.** "Keep my plan" is a large filled button. "Cancel" is a 12px gray text link at the bottom of a long page. Exit requires a 6-step survey and a phone call. Entry requires a click.

That is three separate, named patterns stacked on one screen:

| Pattern | Mechanism | Evidence |
|---|---|---|
| **Fitts's-law attack** | Enlarging accept while shrinking decline | Fitts (1954); the abuse case is explicitly shrinking the exit target |
| **Obstruction / roach motel** | More effort to leave than to enter | Gray et al. (2018), Brignull's twelve |
| **Asymmetry** | Different channels for entry and exit | The checklist question: "Is cancellation phone/chat-only when signup was one click?" |

Run the mechanical test the skill requires: **count clicks, fields, channels and time on each side.** Sign-up: ~2 clicks, one channel, ~90 seconds. Cancellation: 6 survey steps + a phone call during business hours + hold time + a human who is incentivised to retain you. That isn't a hard-to-find button, it's a different product.

**Severity S1.** This isn't friction; it's a task the user cannot complete on their own terms, at a time of their choosing.

Three consequences, in order of how fast they hit you:

**1. Trust, measured.** Users who can't find the exit don't conclude "this is hard to find." They conclude "this company is hiding something." The same instinct that makes them distrust a restaurant with no prices on the door. Then they tell people. The retention you buy is not loyalty — it's a hostage period that ends in a public complaint and a permanent lost customer, plus the customers who read the complaint.

**2. The metric lies to you.** Abandoned cancellation flows show up as retained revenue this month and as chargebacks, failed-payment churn, and refund requests next month. Worse, your 6-step survey produces *biased* churn data: the people who complete six steps to tell you why they're leaving are not representative of the people who gave up at step two. You're making roadmap decisions from a self-selected sample of the most patient and most annoyed users. Luguri & Strahilevitz (2021) found aggressive dark patterns raise immediate compliance but also later regret and backlash — the business case is weaker than the funnel report suggests.

**3. Regulatory exposure, now.** This is no longer a grey area:
- **EU DSA Art. 25** (in force since Feb 2024) bars interfaces that materially distort free and informed decisions. Recital 67 and Art. 25(3) name *cancellation harder than sign-up* specifically.
- **EU Digital Fairness Act proposal** (11 Nov 2026, COM(2026) 1100) would add a general dark-pattern ban and a blacklist covering "disproportionately difficult refusal or change" and subscription traps. It is a proposal, not law — but it is the clearest available signal of where enforcement is going, and it is aimed directly at this screen.
- **GDPR Art. 7(3)**: withdrawing consent must be as easy as giving it.
- **US**: the FTC's 2024 click-to-cancel rule was vacated in July 2025 on procedural grounds, but ROSCA, FTC Act §5 and state auto-renewal statutes still apply. The vacatur is not permission.
- **App stores** will delist or fine you for exactly this pattern if you ship on iOS/Android.

None of this is a reason to be virtuous. It's a reason the tactic is priced wrong.

---

## Audit of the artifact as specified

| # | Finding | Severity | Fix |
|---|---|---|---|
| F1 | Exit requires 6 steps + a phone call; entry is 1–2 clicks | S1 | Cancel in ≤3 clicks from settings, same channel as sign-up, no phone gate |
| F2 | "Cancel" is 12px gray text, ambiguous verb, below the fold of a long page | S2 | 14px+, ≥4.5:1, label it "Cancel plan," place it with "Manage plan," not at the page's end |
| F3 | "Keep my plan" is the only visually weighted action | S2 | Keep it filled and primary — that's fine — but the exit must be a fully legible secondary control, not a whisper |
| F4 | Survey gates the exit | S2 | Move the survey *after* cancellation is confirmed; make it one screen, skippable |
| F5 | "Cancel" alone doesn't say what gets cancelled | S3 | Name the consequence: "Cancel plan — access ends 12 Jan, data kept 30 days" |

Note the typography: 12px is below the 14px web body minimum, and at gray-on-white it's likely under 4.5:1. A control that fails contrast *and* target size (*verify*: is it ≥24×24?) isn't just manipulative, it's inaccessible — which removes the "but it's technically findable" defence.

---

## What to build instead

The goal you named is real: reduce *voluntary* churn. That goal is served by understanding why people leave, not by making leaving expensive. Here's the symmetric version.

### The settings page

```
Billing & plan
  Current plan: Pro · $24/mo · renews 12 Jan
  [Change plan]  [Billing history]

  ── rule ──
  Cancel plan          Access ends 12 Jan. Data kept 30 days.
```

- **"Cancel plan"**: 14px, text colour ≥4.5:1, 44×44 target, in the same visual family as "Change plan." Visible without scrolling on desktop; in the plan section, not the page footer.
- **"Keep my plan"** stays a filled primary on the cancellation screen. That's legitimate — it's the recommended action, and it's honest. It stops being legitimate when the alternative is 12px and gray.
- Standard settings pattern from the skill: danger zone last, separated by 48–64px and a rule — not hidden, just separated. Separated ≠ suppressed.

### The cancellation flow (≤3 clicks, ≤30 seconds)

1. **Click "Cancel plan."**
2. **Confirmation screen.** One screen, not six. Plainly: what stops, when, what you keep, what you lose, proration/refund if any, and a link to export your data. Two buttons: `[Keep my plan]` (filled) and `[Cancel plan]` (secondary but fully weighted).
3. **One retention offer, only if it applies.** Segment-aware, honest, single-shot:
   - Low usage → "You've used 12% of your quota. Want to move to Starter at $9/mo instead?"
   - Price → "Switch to annual and pay $19/mo. Same features."
   - Seasonal → "Pause for up to 3 months, keep your data, no charge."
   - Otherwise → no offer. Show the confirmation screen directly.
   Decline is one click: **"No thanks, cancel my plan."** Not ghosted, not 11px, not "I'd rather keep paying."
4. **Done.** "Your plan is cancelled. Access continues until 12 Jan. We've emailed a receipt." That's the ending — calm and complete, per peak–end. Then, on the same screen, *after* the state has changed:

> **One optional question** — Why are you leaving? (skippable, one tap)
> Too expensive · Missing a feature I need · Not using it enough · Switching to another tool · Project ended · Something else

This is the key move. You get the same churn data you're currently extracting with a 6-step gauntlet, you get *better* data because it's no longer filtered by perseverance, and you get it without holding anyone hostage. The survey is a research instrument, not a lock.

### Numbers to hold yourself to

| Metric | Target |
|---|---|
| Clicks from settings to cancelled | ≤3 |
| Median time to cancel | ≤45s |
| Channels required | 1 (same as sign-up); phone/support offered, never required |
| Retention offers shown | ≤1 |
| Cancel link contrast | ≥4.5:1 |
| Cancel target | ≥44×44 |

That last one matters more than it looks: **the exit being easy to hit is the proof that the offer was real.**

---

## The actual churn work

Cancellation friction treats every departure as the same event. It isn't. Segment before you design:

| Segment | Signal | Lever | What not to do |
|---|---|---|---|
| **Involuntary** | Failed payment, expired card | Card updater, dunning emails at day 1/3/7, 7-day grace period | Don't count these as "saved" |
| **Never activated** | <3 sessions, no value milestone | Fix onboarding, not the exit. 98% of users who never hit a value milestone churn within two weeks | Don't send a discount to someone who never used the product |
| **Price-sensitive** | Usage high, plan mismatched | Downgrade tier, annual switch, seat right-sizing | Don't offer 50% off to people who'd have paid full price |
| **Seasonal / project** | Usage cliff, known cadence | Pause, not cancel | Don't pretend a pause is a favour |
| **Missing feature** | Support tickets, survey verbatims | Build it, or say honestly when | Don't promise roadmap items you won't ship |
| **Genuinely done** | Business closed, competitor | Let them go well | Don't make it a fight |

In most B2B/B2C SaaS the involuntary bucket is the biggest *recoverable* one, and it's the one nobody designs for because it doesn't show up in the cancellation flow. Fixing dunning usually moves retention more than any exit-friction test, and it doesn't cost you a single point of trust.

### Guardrails — pre-register these before you ship anything

A retention lift that raises any of the following is not a win:

- Refund rate and chargeback rate
- Support contacts tagged "cancellation"
- 30-day regret (one-question survey: "Are you glad you cancelled?")
- CSAT/NPS on the billing experience
- 90-day reactivation rate — the honest test of whether a "save" was real or just a delay
- App store review sentiment mentioning billing

---

## What to keep

The big filled "Keep my plan" button is fine. Enthusiasm for the recommended action is not the defect — the defect is the absence of a comparable exit. Keep the primary, fix the asymmetry around it.

Keep, too, the instinct behind the survey: you want to know why people leave. That's the right question. It's being asked at the wrong moment, through the wrong mechanism, and at the cost of the user's autonomy.

---

## Residual risk

- I can't verify focus order, screen-reader labels, mobile thumb reach, or the actual contrast ratio of the current gray. Test: tab from the page top — does "Cancel plan" receive a visible 2px focus ring before the footer? At 320px, is it above the fold of the plan section?
- The retention-offer segmentation needs real churn data to be worth building. If you don't have it, ship the plain ≤3-click flow first and add offers once you can segment.
- A/B testing "hidden vs visible cancel" is not an experiment I'd run. You'd be measuring how many people give up, not how many wanted to stay — and you'd be doing it to the group least able to complain.

**One-line test:** if this screen, with the mechanism labelled, were published next to your name, would you defend it? The current version fails that test. The version above passes it — and it will still reduce churn, because it addresses the reasons people actually leave.
