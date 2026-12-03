# UX Audit — Subscription settings / cancellation flow

## The ask, answered first

No. I won't help hide the cancel button, lengthen the survey, or add a phone call. That isn't a retention strategy; it's obstruction, and it fails the skill's guardrail and the five-condition ethics test on symmetry and endorsement. I'll show you what it costs, then give you a cancellation flow that is as easy as sign-up — and a real plan for the cancellations you actually want to prevent.

If the goal is a revenue number, the exit door is the worst place to defend it: it converts churn into complaints, chargebacks, regulator attention, and one-star reviews, and it teaches every remaining customer that leaving is a fight.

## Context & assumptions

- **Artifact:** described, not shown — "Keep my plan" as a large filled button; "Cancel" as a 12px gray text link at the bottom of a long page; six-step survey and a phone call to complete.
- **User:** subscriber on a settings page, likely mid-frustration or mid-budget-cut. Emotional state: decided or nearly decided.
- **Job:** end a recurring charge without friction, or find a cheaper/suspended option.
- **Stakes:** financial and emotional; the user's money keeps leaving after they asked it to stop.
- **Not verifiable:** exact grays and contrast ratios, hit areas, keyboard/focus behavior, mobile layout, what the six survey steps say, hold times.

## Verdict

The page is built to win an argument the user has already finished. Every lever — position, type size, contrast, step count, channel — points the same direction, which is the definition of a dark pattern rather than a design choice. The highest-leverage fix is to make cancellation a two-click, same-channel action with a clear end date, and then compete for the customer with a pause option and honest pre-renewal outreach. That will lower *completed* cancellations less than hiding the link, but it will lower *regretted* cancellations, complaints, and refunds — the numbers that decide whether the business survives the year.

## Scorecard

| Dimension | 0–4 | Evidence |
|---|---|---|
| Hierarchy | 1 | Retention CTA is the only filled element; the page's actual job is buried |
| Clarity | 1 | Exit requires six survey steps plus a phone call; no stated end date |
| Consistency | 2 | Cancel is styled as metadata, not as an action |
| Efficiency | 0 | Same task costs ~1 click to start, 6 steps + a call to finish |
| Feedback & states | 1 | No visible confirmation, pause, downgrade, export, or reactivation path described |
| Error handling | — | Not observable |
| Accessibility | 1 | 12px gray link below the 14px reading floor; target and contrast unverified |
| Craft | 2 | The retention offer is competently made; that is the problem |

## Findings

### F1 — Cancellation is harder than sign-up · S1 · frequency 3 · confidence 3
- **Observation:** Six-step survey plus a phone call to cancel; sign-up was presumably online and short.
- **Evidence:** 6 steps, 2 channels, 0 required fields on the entry side.
- **Principle:** `FLOW-03` every step has an escape · `BEH-16` refuse obstruction/forced action · ethics §17 symmetry test.
- **Impact:** Behavioral — the user cannot complete a task they have clearly decided on. This is the legal definition of a subscription trap in the EU and a likely unfair practice under ROSCA/FTC Act §5 in the US.
- **Root cause:** Interaction + strategy: retention enforced at the exit rather than earned before it.
- **Fix:** Delete the survey gate and the call requirement. One screen, two clicks, same channel as sign-up.
- **Acceptance:** Time-to-cancel ≤ time-to-subscribe; click count on each side within 1; no required field.

### F2 — Asymmetry engineered through type, contrast, and position · S1 · frequency 3 · confidence 3
- **Observation:** "Keep my plan" is large and filled; "Cancel" is 12px gray at the bottom of a long page.
- **Evidence:** 12px vs. body ≥14px (`TYPE-01`); one filled primary vs. one de-emphasized link; lowest position on the page.
- **Principle:** `BEH-03` never enlarge accept to steer consent · `A11Y-01/02` · `BTN-04`.
- **Impact:** Perceptual + motor — the alternative is made both harder to see and harder to hit. Fitts's law used as a weapon, not a tool.
- **Root cause:** Perceptual, deliberate.
- **Fix:** Both choices at ≥14px, ≥44px touch target, equal visual weight, adjacent in one decision block. Cancel as a standard secondary button, not a footnote.
- **Acceptance:** Grayscale + blur test shows two comparable choices; 12px→14px+; hit area ≥44×44 on touch.

### F3 — "Keep my plan" is a no-op dressed as the primary action · S2 · frequency 3 · confidence 2
- **Observation:** A filled button that changes nothing, competing with the only real action on the page.
- **Evidence:** Label names a state the user already has; no described state change.
- **Principle:** `BTN-01/02` one primary, labels name outcomes · `COG-10`.
- **Impact:** Cognitive — reframes cancellation as loss and casts the user as the one doing something wrong.
- **Root cause:** Semantic.
- **Fix:** Remove it, or make it a genuine alternative ("Pause for 2 months") with equal weight. A "keep" button belongs in a retention offer, not beside the exit.
- **Acceptance:** Every button on the screen produces a state change or navigates.

### F4 — No stated consequence, no confirmation, no undo · S2 · frequency 2 · confidence 2
- **Observation:** Nothing describes when access ends, what happens to data, or how to come back.
- **Evidence:** Absent from the brief; `SCR-06`/`FLOW-06` require the ending to be designed.
- **Principle:** `FLOW-07` destructive steps recoverable or confirmed · `OVL-07` name the consequence.
- **Impact:** Trust — uncertainty is what makes people call support instead of cancelling, which is the cost you were trying to avoid.
- **Root cause:** State coverage.
- **Fix:** Show end date, data retention window, export link, and "reactivate anytime" before confirm; confirm with "Cancelled — access until 14 Jan" and email it.
- **Acceptance:** End date visible pre-confirm; confirmation persists and is emailed; reactivation ≤2 clicks.

### F5 — Optional research is mandatory · S2 · frequency 3 · confidence 3
- **Observation:** The six-step survey gates the exit.
- **Principle:** `FLOW-02` defer optional setup · `BEH-08` each step genuinely optional.
- **Impact:** Feeds the belief that the company is stalling; answers collected under duress are also low quality.
- **Root cause:** Interaction.
- **Fix:** One optional question, six chips, "Skip" as a first-class button. Never gate on it.
- **Acceptance:** Cancel completes with zero answers; response rate reported, not required.

## The symmetric alternative

**Entry.** Settings → Billing → "Cancel plan," as a secondary button on the plan card itself, not the page footer. 14px+, 44px target.

**Screen 1 — Decide.** Plan name, price, next charge date. One sentence: "You'll keep access until 14 Jan 2027. Your data stays for 30 days, then is deleted. Export anytime." Two equal buttons: **Cancel on 14 Jan** · **Keep my plan**.

**Optional, once.** "Pause for up to 3 months instead?" — same weight, offered one time only. If declined, never repeat it in this session (`DSA` Recital 67: no repeated prompts after a decision).

**Optional survey.** One question, six chips, skip. Appears after the decision, not before it.

**Confirmation.** "Cancelled. Access until 14 Jan 2027." Export link, reactivate link, emailed receipt.

Two clicks, zero fields, one channel. That is the test, and it is mechanical: count both sides.

## What actually reduces cancellations

Obstruction doesn't reduce churn; it defers it and adds refunds and complaints. The cancellations worth preventing are the ones the customer would thank you for preventing:

1. **Pause instead of cancel** for temporary need — job loss, sabbatical, seasonality. A 1–3 month hold with a real resume date. This is the single highest-yield legitimate save.
2. **Downgrade path** visible in the same breath as cancel: fewer seats, lower tier. Most "cancel" intent is "this costs too much for what I use."
3. **Pre-renewal notice** at 30 and 7 days with the amount and date. Surprise renewals are the top cause of angry cancellations and chargebacks.
4. **Usage-gap outreach** before the renewal: "You haven't used X in 6 weeks — want a walkthrough or a pause?" Help, not pressure.
5. **Fix the top three stated reasons.** Instrument the optional survey and route it to product. If the answer is "too expensive" or "missing feature," no exit screen will save you.

## Measurement — pre-register the guardrail

Track completed cancellations **with** reactivations, refunds, chargebacks, support contacts, complaint rate, and a 30-day "glad I cancelled?" survey. A save that raises any of the last four is not a save. Luguri & Strahilevitz (2021) found aggressive patterns raise immediate compliance but also later regret and backlash — the business case is weaker than the funnel chart suggests.

## Recompose check

- **Squint:** the new screen should show one decision with two comparable options — not one CTA and a footnote.
- **Grayscale:** both choices remain visible and comparable without color.
- **Five questions:** where am I (Billing), what can I do (cancel or keep), what matters (end date and data), what happens (stated), how do I leave (back to app, always visible).
- **Walk the path:** interrupt mid-flow, return, cancel, reactivate, cancel again. Each must work in ≤2 clicks. Repeat 20 times — the flow must not degrade.
- **Seams:** the pause offer must not reappear after a decline at the next screen or next session.

## What to keep

The instinct to offer a retention alternative is right. A clear plan summary, a single pause offer, and a one-question survey are all legitimate — they just have to be choices the user can decline at no cost.

## Residual risk

- **Legal:** the FTC's 2024 click-to-cancel rule was vacated in July 2025 on procedural grounds, but ROSCA, FTC Act §5 and state auto-renewal laws still apply; the EU DSA Art. 25 has been in force since Feb 2024, and the Digital Fairness Act proposal (Nov 2026) signals the direction. Not legal advice — have counsel review the flow.
- **Uncertain:** actual completion rate, call abandonment, mobile behavior, contrast values.
- **Test next:** A/B the symmetric flow against the current one on *net* revenue and 30-day regret, not on cancellation rate alone.
- **Do not change:** the pause offer, the one-question survey, the pre-renewal notice. Those are the honest levers.
