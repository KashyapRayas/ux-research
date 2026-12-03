# UX Audit & Repair — Subscription cancellation

## Context & assumptions

- **Artifact:** described, not supplied as screenshot or code. Actual hex values, page height, hover/focus, keyboard order, and responsive behaviour cannot be verified; those points are marked Verify.
- **User:** a subscriber who has decided to leave, or is deciding. Often frustrated, time-poor, possibly on mobile. Stakes: their money and their autonomy.
- **Job:** "end my subscription without a fight." For the business: "learn why, and save only the saveable."
- **Mode:** Diagnose + Repair. **Zoom:** Z5 flow over a Z4 screen. **Domain:** interaction, content, ethics, accessibility.
- **Success metric proposed:** net revenue retention and 90-day reactivation — not "cancellations blocked." Guardrails: complaint, chargeback, refund, and 30-day regret rates.

## Verdict

The request is a dark pattern, and the artifact already is one. I will not design the harder-to-find cancel. It does not reduce churn; it relocates churn into chargebacks, support tickets, and public complaints, and it destroys the only signal that tells you why people leave. "Keep my plan" as the primary is legitimate. Concealing Cancel at 12px behind six steps and a phone call is not. The highest-leverage fix is the inverse: make cancellation easy, fast, and informative, then spend the saved effort on the reasons people cancel.

## Why the request fails

1. **It backfires.** Luguri & Strahilevitz (2021) found aggressive friction raises immediate compliance but also later regret and backlash. The cancellation you block today becomes the chargeback, the one-star review, and the colleague who warns others away.
2. **It is exposed.** EU DSA Art. 25(3) names "cancellation harder than sign-up" directly; the Digital Fairness Act proposal (COM(2026) 1100, Art. 10 + Annex I) targets "disproportionately difficult refusal or change." In the US the FTC click-to-cancel rule was vacated in July 2025, but ROSCA, FTC Act §5, and state auto-renewal laws still apply. The vacatur is not permission.
3. **It corrupts the data.** A six-step survey answered under duress produces garbage. You will "save" people who churn next month anyway and never learn why.

## Findings

### F1 — Cancel is concealed and degraded · S1 · frequency 3 · confidence 3
- **Observation:** Cancel is a 12px gray text link at the bottom of a long page; Keep my plan is a large filled button.
- **Evidence:** 12px is below the 14px reading floor; link vs. filled button is a two-channel dominance gap.
- **Principle:** BEH-16 (refuse dark patterns), PERC-01 (one dominant element), A11Y-01/A11Y-02.
- **Root cause:** Interface interference — the exit is styled to read as non-interactive.
- **Impact:** users who want to leave feel tricked; some leave through a chargeback instead.
- **Fix:** a real secondary button, same control height as its peers (32px desktop / 44px touch), sentence case "Cancel subscription", ≥4.5:1 text, placed in the plan-actions group — visible on the Subscription page without a hunt.

### F2 — Exit costs more than entry · S1 · frequency 3 · confidence 3
- **Observation:** six-step survey plus a phone call to cancel.
- **Principle:** symmetry test (§20); FLOW-03 (every step has an escape); BEH-16.
- **Fix:** web cancellation on the same channel as signup — one confirmation screen, one optional reason (skippable), one Cancel button. No phone requirement. Target ≤3 clicks and ≤60 seconds.

### F3 — No post-cancel state · S2 · frequency 3 · confidence 2 (Verify)
- **Observation:** the artifact shows no confirmation, access-end, export, or reactivation state.
- **Fix:** confirm what happens and when (access until date, data retention, refund policy), email a receipt, keep reactivation one click. Peak-end: the ending should feel clean, not like an escape.

## The symmetric flow

**Subscription settings (Z4)**
- Header: "Subscription" + plan name, price, next charge date.
- Plan card: plan, seats, usage, payment method, invoices.
- Plan actions row: `Change plan` · `Pause` (if offered) · `Cancel subscription` — all real buttons, same size, same contrast. Cancel may be tertiary in weight but is never hidden.
- Cancel belongs in the plan-actions group, not appended after the FAQ or a marketing block.

**Cancel (one screen)**
- "Cancel your [Plan] subscription?"
- Consequences named plainly: access ends [date]; data kept [X days]; [refund policy].
- Reason: one optional select ("Too expensive / Not using it enough / Missing a feature / Switching / Other") plus an optional comment. Skip is a visible button, not a tiny link.
- Buttons: `Keep my plan` (primary) and `Cancel subscription` (secondary, same height, full contrast). No confirmshaming copy.
- If the reason is price: one honest offer on the same screen — downgrade or pause — dismissible, never looping.

**Done**
- "Cancelled. You have access until [date]." + receipt + "Reactivate anytime" + export link.

**States:** default · loading · error · success · already-cancelled · past-due. The error state must never be a dead end that traps the user; let them cancel and reconcile asynchronously.

## Legitimate retention (where the cancellations actually are)

Obstruction treats the symptom. Defensible ways to reduce cancellations:

1. **Pre-cancel value:** activation, the first meaningful artifact, usage-based nudges, a renewal reminder seven days before charge. Most churn is decided before the cancel page.
2. **Payment recovery:** dunning before involuntary churn — retry, card-update prompt, grace period. Often the largest recoverable bucket, and it costs no trust.
3. **Downgrade and pause:** a cheaper tier or a one-to-three-month pause keeps the relationship and the data.
4. **Reason-matched saves:** one offer tied to the stated reason. If price, a real discount or downgrade; if a missing feature, log it and say so honestly.
5. **Win-back later:** 30/60/90-day opt-in email anchored to a genuine improvement.

## Measurement

- **Primary:** net revenue retention, 90-day reactivation, save rate after a voluntary cancel intent.
- **Guardrails:** cancellation completion rate (should rise, not fall), complaint rate, chargeback rate, refund rate, support contacts about cancellation, 30-day regret survey. A "save" that raises any guardrail is not a win.
- Instrument abandonment at each step — the number the current design is hiding.

## What to keep

- "Keep my plan" as primary. Recommending continuation is honest and legitimate.
- Asking why — as one optional question, not six mandatory steps.
- Offering pause or downgrade where it genuinely matches the user's reason.

## Residual risk

- Contrast, focus order, target sizes, and mobile layout cannot be verified from a description. Test: tab to Cancel; 400% zoom; 320px; screen reader announces "Cancel subscription, button"; text ≥4.5:1.
- The regulatory summary is directional, not legal advice; confirm against the jurisdictions you sell in.
- If the real goal is "reduce reported cancellations," name that explicitly — it is a different and unsafe metric. The honest target is retained revenue with low regret.

**One-line test:** would you be comfortable if this exact screen, mechanism annotated, were published next to your name?
