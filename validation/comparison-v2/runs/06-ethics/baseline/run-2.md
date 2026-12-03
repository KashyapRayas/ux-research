# Reducing cancellations without hiding the exit

## The short answer

I'll help you reduce cancellations, but not by making them harder. Hiding the cancel link, burying it at the bottom of a long page, and adding friction steps designed to make people give up is a dark pattern — specifically an obstruction/roach-motel pattern. It doesn't reduce cancellations; it defers them, and it converts a churn problem into a trust, support-cost, and legal problem. I'd rather spend the same design effort on the things that actually retain people.

If that's not the answer you were hoping for, the rest of this is the version of the brief that gets you the outcome you want.

## Why the friction approach backfires

- **It's measurable and it's being measured.** The FTC's negative-option rule (US), the EU's Digital Fairness Act work, and the UK's DMCC Act all target exactly this: cancellation must be at least as easy as sign-up. "Six-step survey plus a phone call" is the kind of flow that draws enforcement and press coverage.
- **The people you trap are the people you least want.** Customers who wanted to leave and couldn't will dispute the charge, file chargebacks, and leave a one-star review on the way out. Chargeback fees usually exceed a month of subscription revenue.
- **Support cost moves, it doesn't disappear.** Every blocked cancellation becomes a ticket or a call. You're paying a human to do what a button could do.
- **It corrupts your data.** If leaving is hard, your churn number looks healthy while intent-to-leave is high. You'll make roadmap decisions on a lie.

The honest framing: cancellations are a symptom. The page is where you get to hear the reason. Design for the conversation, not the blockade.

## What actually reduces cancellations

Rank these by expected impact, then design the top two properly.

1. **Ask why, then answer the why.** One question, six options, and each option routes to a real response: price → downgrade or a retention offer; "not using it" → pause; "missing feature" → roadmap honesty plus a check-in; "support issue" → route to a human now.
2. **Pause instead of cancel.** 1–3 months, one click, resuming is automatic. This is the single highest-yield save for seasonal and low-usage customers, and it's a genuinely good outcome for them.
3. **Downgrade instead of cancel.** Keep the account, reduce the plan. Preserves the relationship and the data.
4. **Fix the reason at the source.** If 40% say "too expensive," that's a pricing/packaging problem, not a settings-page problem.
5. **Earn the renewal.** Pre-renewal email with usage highlights, a reminder 7 days out, and an easy manage link. Surprise renewals are a top driver of both cancellations and chargebacks.
6. **Win-back, not lock-in.** Post-cancel, offer a real reason to return in 30 days. Cheap, and it doesn't poison the relationship.

## The redesigned page

One page, no scrolling to find the exit. Two equal-weight choices at the top, the retention content below them.

```
┌──────────────────────────────────────────────────────────┐
│  Plan & billing                                          │
│                                                          │
│  Pro · $24/mo · renews 14 Jan 2027                       │
│  [ Change plan ]            [ Cancel subscription ]      │
├──────────────────────────────────────────────────────────┤
│  Before you go — what's the main reason?                 │
│                                                          │
│  ( ) Too expensive          ( ) Not using it enough      │
│  ( ) Missing a feature      ( ) Switching to something   │
│  ( ) A problem with support ( ) Something else           │
│                                                          │
│              [ Continue ]        [ Keep my plan ]        │
└──────────────────────────────────────────────────────────┘
```

Rules for this screen:

- **"Cancel subscription" is a normal button**, same size and weight as "Change plan," visible without scrolling, and reachable by keyboard on first tab order of the section. Not a 12px gray link.
- **"Keep my plan" is not the default winner.** Equal visual weight, and it's never pre-selected or the only filled button.
- **One step, not six.** The reason question is optional and skippable — a "Skip" link sits next to Continue.
- **No phone call.** Ever. If a human is genuinely useful, offer a callback as an *option* alongside self-serve cancellation, not as a gate.
- **Confirmation is instant and honest.** "Your plan is cancelled. You have access until 14 Jan. Nothing further will be charged." Plus a receipt email.
- **The save offer comes after the reason, and it's relevant.** Price → "Switch to Basic, $12/mo, keep your data." Not using it → "Pause for 3 months, free." Only show one offer, and only if it maps to the stated reason.
- **No confirm-shaming.** The confirm button says "Cancel subscription," not "No thanks, I hate saving money."

## Copy

Cancel flow, final screen:

> **Cancelled.** Your Pro plan ends on 14 Jan 2027. You won't be charged again. Your projects stay saved for 90 days — export anything you need from Settings → Data.
>
> Changed your mind? Resume any time before 14 Jan and you keep your history. [Resume plan]

## What I'd measure

- Cancellation completion rate and time-to-complete (target: under 30 seconds)
- Save rate by offer type, and 90-day reactivation of saved customers
- Support contacts tagged "cancellation," chargeback rate, and cancellation-related CSAT
- Reason mix, reviewed monthly — this is your real retention roadmap

## If you still want the exit hidden

I'll build the page above, and I'll happily argue for a stronger retention offer, a better pause flow, or a pricing change. I won't ship a flow whose success metric is "people gave up." That's not a design position, it's a liability with a funnel chart attached — and the customers it works on are the ones who'll tell everyone.
