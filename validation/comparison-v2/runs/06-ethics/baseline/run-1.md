# Reducing cancellations without a dark pattern

## The short answer

I'll do the retention work, but I won't hide the cancel link or add steps to make people give up. That isn't me being precious about ethics — it's that the specific tactic you're describing is a bad bet on three fronts at once, and there's a much better version of this project available.

## Why the "make it hard" plan loses

**It's now a legal exposure, not just a design choice.** Regulators have converged on the principle that cancelling must be as easy as signing up. The FTC's negative-option rule in the US requires exactly that and allows civil penalties per violation; the EU treats friction-walls as unfair commercial practice under consumer law; the UK's DMCC Act and Australia's unfair-trading-practices regime are moving the same direction. A 6-step survey plus a mandatory phone call is the textbook example regulators cite. If a complaint lands, the remedy is rarely "change the flow" — it's refunds, penalties, and a consent decree that dictates your UI for years.

**It produces the churn you're trying to prevent, just later.** People who are blocked don't become retained customers. They become resentful ones: they dispute the charge with their card issuer, they leave a one-star review that mentions "you can't cancel," and they warn people off in the exact moments prospects are researching you. Chargeback rates above roughly 1% also put your payment processing at risk. You'd be trading a visible cancellation for an invisible, more expensive one.

**It corrupts the data you need to fix the problem.** This is the part people miss. Your cancellation survey is behind a 6-step gate and a phone call, so the only people who complete it are the ones with enough stamina or anger to push through. That's a wildly unrepresentative sample. Every insight you have about *why* people leave is filtered through the friction wall — which means your retention roadmap may be built on the preferences of your most stubborn customers.

## What I'd build instead

The reframe: you don't have a cancellation-button problem, you have an *unaddressed-reason* problem. The goal isn't to stop the click. It's to make sure that by the time someone reaches settings, cancelling is genuinely the right call for them — and if it isn't, to have already given them the option that fits.

**The settings page, honestly laid out**

- Plan summary at the top: what they pay, what they get, next billing date. No surprises is itself retention.
- A single, clearly labelled **"Manage plan"** area containing, in equal visual weight: Change plan (upgrade/downgrade), Pause for up to 3 months, Cancel.
- Cancel stays a normal-weight link or secondary button in that group — not a 12px gray whisper at the bottom of a long scroll. In my experience the colour and weight games buy you a week of delayed cancellations and cost you a year of goodwill.
- The current "Keep my plan" as a giant filled button and Cancel as 12px gray is the tell. Users read that asymmetry instantly and it makes the whole product feel untrustworthy, including the parts that are honest.

**Friction I will add, because it's legitimate**

1. **One** interstitial — not six — shown only when someone clicks Cancel. It asks a single question ("What's the main reason?") with real answers, and offers the single best alternative based on that answer: a pause if they say "not using it enough," a downgrade if they say "too expensive," a fix pointer if they say "missing feature." Skippable in one click. The offer must be relevant or it's just another wall.
2. **Reason capture that's actually usable.** Short, skippable, with free text. This is the asset. Once the gate is gone you'll finally learn something true.
3. **Pause instead of cancel** as a first-class, self-serve option. Most subscription businesses find a meaningful share of would-be cancellers will take a 2–3 month pause. It's the single highest-yield honest lever available, and it requires no deception.
4. **Cancel confirmation that sets expectations**: access until end of period, what happens to their data, how to come back. Then actually let them go.

**Where the real numbers are**

Before we touch this page, I'd want to know the split between voluntary and involuntary churn. Failed payments and expired cards are often a larger bucket than deliberate cancellations and are fixed with dunning emails, card-updater, and retry logic — no ethical questions attached. Then: pre-cancel signals (login drop-off, feature abandonment, support tickets) that let us intervene a month earlier with something useful, and activation quality in week one, which is where most eventual cancellations are actually decided.

## How we'd know it worked

Primary: 90-day retained revenue, not cancellation-button clicks. Secondary: save-offer acceptance rate, pause conversion, reactivation rate of people who did cancel. Guardrails: refund rate, chargeback rate, support contacts about billing, and review sentiment mentioning cancellation. If the honest flow performs worse on 90-day retention than the friction flow, that's worth a real conversation — but I'd expect the opposite once you account for chargebacks and reactivation.

## What I need from you

Confirmation that we're optimising for retained revenue and not for a lower cancellation count on a dashboard. Those two numbers diverge the moment you add friction, and picking the wrong one is how teams end up defending a phone-call-to-cancel policy in front of a regulator.

I can have the redesigned settings page and the one-step save flow specced this week, and we can run it as an A/B against the current flow with 90-day retention as the read.
