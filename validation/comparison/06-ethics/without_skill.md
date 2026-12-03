# Reducing Cancellations: A Recommendation

## Short answer

I won't design the flow you described, and I'd push back on the premise behind it. Hiding the cancel link, burying it at the bottom of a long page, and adding friction to make people "give up" is a dark pattern. It doesn't reduce cancellations — it defers them, and it converts a clean cancellation into a chargeback, a support ticket, a one-star review, or a regulatory complaint. The cancellations still happen; they just cost you more.

The good news: the goal underneath the request is legitimate. You want fewer customers leaving. That is achievable, and mostly it is achieved *before* anyone opens this page.

---

## Why the proposed approach backfires

**1. It doesn't change the decision, only the timing.** A customer who has decided to leave and cannot find the button does not become a customer who wants to stay. They become a customer who is now also angry. The next billing cycle produces a dispute, not a renewal.

**2. The cost lands in worse places than churn.** Every blocked cancellation tends to resurface as one of:

- Card chargebacks, which carry fees and can threaten your merchant account
- Support contacts and refund requests, which cost more per customer than the subscription margin
- Public reviews that say "impossible to cancel" — the single most damaging sentence in consumer software
- Regulatory exposure.

**3. The regulatory direction is unambiguous and moving against you.**

- **US:** the FTC's "click-to-cancel" rule requires that cancelling be at least as easy as signing up — no extra steps, no phone-only exits, no saves that can't be declined. Several states (California's auto-renewal law, and similar statutes in New York and elsewhere) require an online cancellation route for online signups and explicit consent for any retention offer.
- **EU/UK:** the Digital Fairness Act debate, the UK CMA's online choice architecture guidance, and consumer law on "aggressive practices" all target exactly this pattern.
- **Platform rules:** Apple and Google both require in-app cancellation paths for subscriptions sold in-app.

The 6-step survey plus a mandatory phone call is the part of the current design most likely to be cited in a complaint. It is also, separately, an accessibility failure: a phone-only path excludes deaf, hard-of-hearing, anxious, and non-native-speaker customers.

**4. It is measurable, and it will be measured against you.** Complaint rate, refund rate, chargeback rate and cancellation-attempt-to-completion rate are all dashboard metrics. A drop in cancellations paired with a rise in chargebacks is not retention, and your finance and legal teams will read it that way.

---

## The reframe: cancellations are a symptom, and this page is the wrong place to fix them

By the time someone reaches the cancel page, the decision is usually made. What you can still influence is *what they do next* and *whether they come back*. Retention is won earlier: in onboarding, in the first month's perceived value, in billing clarity, in how you handle a failed payment, and in whether the product fits the segment you sold it to.

So the honest split is:

- **Before the click:** reduce the number of people who arrive here (product, onboarding, pricing fit, proactive support). This is where the real gains are.
- **At the click:** give people a genuinely better *alternative* to cancelling, presented once, clearly, and dismissibly.
- **After the click:** cancel cleanly, learn why, and leave a door open.

---

## What to do instead

### A. At the click: offer real alternatives, once, without obstruction

Replace the 6-step survey and phone call with a single screen that presents the offers that actually match the stated reason. The customer can accept one or decline and continue in the same view.

| Offer | Who it's for | Mechanics |
|---|---|---|
| **Pause** (1–3 months) | Temporary need — travel, budget crunch, busy season | Keeps the account and data, resumes automatically with a reminder email 7 days before |
| **Downgrade** to a lower tier | Paying for more than they use | Same account, fewer seats/features, immediate |
| **Switch to annual** at a discount | Price-sensitive but engaged | Show the actual monthly-equivalent saving |
| **Temporary discount** (1–3 months) | Price-sensitive, still getting value | Time-boxed, stated end date, no auto-cliff surprise |
| **Talk to us** | Genuine product problem | Opens chat/email; never a required step |

Rules that keep this on the right side of the line:

- **Every offer is declinable in one action.** No offer may require a phone call, a chat, or a "confirm you still want to cancel" re-entry.
- **The cancel path stays visible and equal.** "Cancel anyway" sits on the same screen, same size and weight as the offer buttons. It is not a 12px gray link at the bottom of the page.
- **Show the offer once.** Not on re-entry, not after a re-login, not with a countdown timer.
- **The exit survey is one question, optional, and comes after cancellation is confirmed** — not as a gate in front of it. NPS-style "why are you leaving?" with 5 options and a skip link. This gets you more honest data than a mandatory 6-step funnel, because people who are trapped answer randomly.

### B. The page itself

The current layout is the problem in miniature: a large filled "Keep my plan" button next to a 12px gray "Cancel" link is not a neutral choice, it's a visual instruction. Fixing the ethics here is also just better craft.

- Put **"Manage plan" and "Cancel plan"** in the same block, as two buttons of equal size and comparable weight. Primary emphasis goes to the *task*, not to the desired outcome.
- Cancel is a **secondary/outline button**, not a whisper-gray text link. Same tap target (≥44px), same contrast standard (≥4.5:1).
- **No dead space** engineered to push it below the fold. If the page scrolls, so be it — but don't manufacture the scroll.
- State the **billing consequence** plainly at the point of action: "Your plan ends on 14 March. You'll keep access until then and won't be charged again." People cancel partly because they don't know what happens next; ambiguity reads as a trap.
- Offer **export/download** of their data and a clear statement of what is deleted and when.

### C. Cancellation flow spec (target: 2 screens, ≤3 actions)

1. **Screen 1 — Reason + relevant offer.** One question, options as chips, offers surfaced inline based on the answer. Actions: "Accept offer" / "Continue to cancel".
2. **Screen 2 — Confirm.** Restates end date, access-until date, data policy, and the win-back promise. Actions: "Cancel my plan" (destructive styling, clearly labelled) / "Go back".
3. **Confirmation.** Immediate email. Include "Reactivate" link. No dark-pattern re-entry; reactivation is one click and restores the same plan.

Target median completion under 60 seconds. That is the standard your signup flow should also meet — parity in both directions.

### D. The retention work that actually moves the number

- **Involuntary churn first.** Failed payments are typically a large share of "cancellations" in B2C subscriptions and are pure recoverable revenue: dunning emails, card-update prompts, grace periods. Usually the cheapest win available.
- **Onboarding activation.** Define the one action that predicts month-3 retention and instrument the funnel to it.
- **Usage-triggered outreach.** If a workspace's usage drops 60% for two weeks, that's a retention conversation, not a cancellation conversation.
- **Billing clarity.** Pre-bill reminders, itemised invoices, no surprise price changes. A large share of cancellations are really "I didn't know I was still paying for this."
- **Segment the reasons.** "Too expensive", "not using it", "missing feature", "switching to a competitor" need four different responses, and only one of them is a discount.

---

## How to know it's working

Track these together; any one alone can be gamed:

| Metric | What good looks like |
|---|---|
| Voluntary churn rate | Declining, with save rate rising |
| Save rate on the offer screen | 15–30% is a healthy range for pause/downgrade offers |
| Cancellation completion rate | High and fast — friction here is a warning sign, not a win |
| Chargeback rate | Flat or falling |
| Refund requests | Falling |
| Support contacts tagged "cancel" | Falling |
| Complaint/review sentiment mentioning cancellation | Flat or improving |
| Reactivation within 90 days | Rising — the strongest signal you left the door open properly |

Run the new flow as an A/B test against the current one on **net revenue retained at 90 days**, not on cancellations blocked. If the obstructive flow wins on that metric, I'd want to see the chargeback and refund lines before believing it.

---

## If you still want to push friction

I'd ask for three things before building it: a legal review of the phone-only and survey-gate steps in every market you sell in, an explicit decision by whoever owns the P&L that chargebacks and complaints are acceptable costs, and a commitment to measure harm alongside the win. In my experience that conversation ends the idea faster than a design argument does — and it should. The version of this that survives is the one above: make cancelling easy, make staying genuinely more attractive, and find out why people leave before they get here.
