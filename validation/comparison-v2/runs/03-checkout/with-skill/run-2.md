# UX Audit — Three-step checkout (Address → Payment → Review)

## Context & assumptions

- **Artifact:** written flow specification, not a rendered screen. No pixel geometry, color, type, or markup to inspect.
- **User:** consumer buying physical goods on web, mobile and desktop; arrives committed, time-pressured, mildly anxious about card data.
- **Job:** "pay for the thing I decided to buy, without surprises, and get on with my day."
- **Stakes:** financial and irreversible (a charge), plus order fulfilment. High anxiety, low patience.
- **Assumed:** 8 fields (name, address, city, ZIP, country, card, expiry, CVC); account required, no guest path; single currency; no 3-D Secure described.
- **Cannot verify:** focus management on step change, `aria-live` wiring of the toast, contrast, target sizes beyond stated 15px inputs, autocomplete tokens, behavior of the Review step's content, and what "reloads" does to the server session. Those are labelled **Verify**, not asserted.

## Verdict

The flow gets the sequence roughly right — address, then card, then one confirmation — but it treats failure as an event to announce rather than a state to recover from. A declined card destroys the order, returns the user to step 1 with empty fields, and explains itself in four seconds of generic toast. That single combination converts the flow's worst moment (peak–end) into total loss, and it is the highest-leverage fix: **on decline, stay on Payment with every value preserved, an inline persistent error naming the cause and the fix, and the CTA re-armed.** Two further defects are independent and each can cost money or trust: "Place order" accepts repeated clicks with no loading state, and the order total never appears on the Payment step — the one screen where the user commits money.

## Scorecard

| Dimension | 0–4 | Evidence |
|---|---|---|
| Hierarchy | 2 | No step indicator anywhere in a 3-step flow; total absent from Payment. Two of the five orientation questions are unanswerable. |
| Clarity | 2 | "Payment failed" names neither cause nor fix; Review has no stated content. |
| Consistency | 2 | Back exits the flow while forward is stepped; promo code is lost on a navigation reflex. |
| Efficiency | 1 | A decline re-collects 8 fields; an account is mandatory before purchase. |
| Feedback & states | 1 | No processing state; no success state described; toast is the only error channel. |
| Error handling | 1 | Wipes input, generic copy, 4s expiry, no alternative path, no field targeting. |
| Accessibility | 1 | 15px mobile inputs (below the 16px autozoom threshold); error announced only via a 4s toast; no visible labels/field association described. |
| Craft | 2 | Not visually verifiable; scored on stated behavior only. |

## Inventory (before judgment)

```
Z5 Flow: Checkout
  Steps: Address (5 fields) → Payment (3 fields) → Review (summary + CTA)
  Progress: MISSING on all three steps
  Order summary: absent from Address and Payment; present only at Review
  States present: default; declined (as a toast)
  States missing: processing, success/confirmation, 3DS redirect, expired session,
    offline, address-validation error, card-format/expiry error, partial/saved draft,
    retry-after-decline, alternate payment method
  Recovery paths: none from decline; Back exits to cart and drops the promo code
```

## Findings (severity-ordered)

### F1 — A declined card destroys the entire order and restarts at step 1 · S1 · frequency 3 · confidence 3
- **Observation:** "When the card is declined, the page reloads to the Address step with all fields empty."
- **Evidence:** 8 fields cleared; one full step-rewind; no preserved draft mentioned.
- **Principle:** `FLOW-04` preserve work across error; `FORM-08`; `INP-13`; WCAG 2.2 **3.3.7 Redundant Entry**.
- **Impact:** Behavioral — the user must retype an address they already proved correct, to fix a card that was the only thing wrong. Loss aversion makes this read as theft of effort. It is also the last thing they remember (peak–end), so it defines the whole checkout.
- **Root cause:** State coverage. The decline is handled as a page-level failure rather than a field-level validation result, so the error boundary is the whole route.
- **Fix:**
  1. On decline, stay on **Payment**. Re-render the same route; do not reload.
  2. Preserve all address fields server-side against the cart session; preserve card number and expiry (or the processor token), and re-prompt only the CVC if the processor requires it.
  3. Focus the inline error at the card field; keep the entered value visible with the last four digits and brand icon confirmed.
  4. Offer the contestable cause immediately: "Declined by your bank" vs "Check the card number" vs "Expired card" — three different fixes.
- **Acceptance:** Force a decline; the URL stays on Payment, every address field retains its value, the card field retains all but the CVC, and the customer can retry in one action without visiting Address. Reload the tab mid-recovery and the state returns.

### F2 — "Place order" has no loading state and stays clickable · S1 · frequency 2 · confidence 3
- **Observation:** "Place order has no loading state and stays clickable."
- **Evidence:** Zero acknowledgment on a multi-second network call; the control has no disabled or busy state.
- **Principle:** `BTN-06` loading locks width and prevents double submit; `FBK-01` acknowledge within 100ms; `MOTION-03`.
- **Impact:** Behavioral and financial — double clicks can produce duplicate authorizations, duplicate orders, or a confusing "already placed" error, then a support ticket and a refund.
- **Root cause:** State coverage on the primary control. The one action that creates a charge is the only one with no state model.
- **Fix:** On submit: disable the button, keep its width, replace the label with "Placing order…" plus `aria-busy="true"`, and block the form's second submit at the handler level (idempotency key per order attempt). Restore on failure. Do not use a spinner overlay on the whole page.
- **Acceptance:** Click twice within 300ms on a throttled connection; exactly one order is created. Button width does not change; screen readers announce the busy state.

### F3 — The only failure signal is a generic 4-second toast · S1 · frequency 3 · confidence 3
- **Observation:** "a toast appears bottom-right saying 'Payment failed' and disappears after 4 seconds."
- **Evidence:** No cause, no fix, no field association, no persistence, no alternative method; 4s is the floor of the 4–8s toast band and it is the sole channel.
- **Principle:** `FBK-05` error = what, why, fix, preserved input; `OVL-05` toasts are never the only error channel; `A11Y-11` announce errors; `COG-08` feedback proportional to stakes.
- **Impact:** Cognitive — "Payment failed" is unactionable. The user cannot tell a typo from a bank block from an outage, so the only rational response is to abandon or call support. Bottom-right is also the worst mobile position: under the thumb, frequently behind the keyboard.
- **Root cause:** Content and state coverage. A generic string stands in for a diagnostic.
- **Fix:** Persistent inline error block at the top of the Payment form, `role="alert"`, linked to the card field with `aria-describedby`, in the pattern: **what happened → what is safe → what to do**. E.g. *"Your bank declined this card. You have not been charged. Check the number and expiry, or try a different card."* Keep the toast as an optional secondary cue, 6–8s, never the only one.
- **Acceptance:** With a screen reader running, a decline is spoken without focus moving; the message remains on screen until the user acts; it names the card field and offers "Try another card".

### F4 — Browser Back exits checkout and clears the promo code · S2 · frequency 3 · confidence 3
- **Observation:** "Browser Back from Payment exits to the cart and clears the promo code."
- **Evidence:** One press of the platform's most reflexive control = loss of step plus loss of a discount the user hunted for.
- **Principle:** `NAV-04` back matches platform expectation; `FLOW-04`; `COG-13` support resumption.
- **Impact:** Behavioral — on mobile, back is the primary navigation control; users press it to fix a typo. It also silently changes the price, which then looks like bait-and-switch.
- **Root cause:** Navigation model. Each step is a page load rather than a history entry with state, so Back leaves the flow instead of stepping back.
- **Fix:** Make each step a history entry (`pushState`) with the step's data persisted. Back from Payment returns to Address **with values intact**. Back from Address returns to cart **with the promo code still applied**, or shows an "order in progress" state. Never silently drop a discount.
- **Acceptance:** Back from Payment lands on a populated Address step; Back from Address returns to a cart showing the same promo code and the same total. Forward restores the Payment step.

### F5 — The order total is not on the Payment step · S2 · frequency 3 · confidence 3
- **Observation:** "The order total is not shown on the Payment step."
- **Evidence:** The one screen where money is committed carries no amount; the total appears only at Review.
- **Principle:** `FLOW-06`; loss aversion — costs appearing late feel like bait-and-switch; checkout structure: summary 320–380px sticky desktop, collapsible mobile, **total always visible**.
- **Impact:** Behavioral — Baymard attributes ~40% of non-browsing abandonment to extra costs; a total that arrives after the card number is entered reads as a late reveal even when the number is correct.
- **Root cause:** Layout/state — the summary is bound to the Review screen instead of the checkout shell.
- **Fix:** Persistent order summary on every step: line items, shipping, tax, discount, **total in the largest numeral in the summary**, updating live when shipping country changes. Desktop: sticky right column 320–380px. Mobile: collapsed bar above the CTA showing "Total $84.20 · 3 items", expandable to full breakdown; never scrolls away.
- **Acceptance:** At 320px and 1440px, the total is visible without scrolling on every step, before and during card entry. Changing country updates it within one interaction and the change is announced.

### F6 — No step indicator in a three-step flow · S2 · frequency 3 · confidence 3
- **Observation:** "There is no step indicator."
- **Evidence:** Three named steps, zero progress affordance. The user learns there are two more screens only by discovering them.
- **Principle:** `FLOW-05` progress with meaning; `NAV-02` show current location; `COG-12` goal-gradient; WCAG "Step 2 of 4" as a memory aid.
- **Impact:** Cognitive — the user cannot answer "how much longer?" before committing an address, and cannot tell on Payment whether Review is the last step. Unbounded effort suppresses completion.
- **Root cause:** System consistency / state — progress is modeled in routing but never surfaced.
- **Fix:** Three labeled steps, current one marked by weight + fill, completed ones with a check, remaining with number; plus the text "Step 2 of 3" for screen readers. Place it above the form, not in a separate header band. Labels: Address · Payment · Review.
- **Acceptance:** On every step a first-time user can state how many steps remain in under two seconds; the current step is distinguishable in grayscale; "Step 2 of 3" is in the accessible name.

### F7 — Account is mandatory; no guest checkout · S2 · frequency 2 · confidence 2
- **Observation:** "There is no guest checkout; an account is required."
- **Evidence:** No guest path in the flow at all.
- **Principle:** Guest checkout the most prominent option (Baymard); forced account is cited by ~18% of abandoners; `BEH-08` commitment after value.
- **Impact:** Behavioral — a first-time buyer must invent and remember a credential at the moment they are trying to spend money. Frequency depends on repeat-purchase share (assumption: mixed catalog, so 2).
- **Root cause:** Strategy/flow — account creation is placed before the transaction rather than offered after it.
- **Fix:** Guest as the default path with email for receipt ("Continue as guest"), account creation offered on the confirmation screen with the order prefilled ("Save this address for next time — set a password"). Keep sign-in visible for returning customers above the form.
- **Acceptance:** A new user can complete a purchase with name, address, email, and card only; no password field appears before payment; the confirmation screen offers one-click account creation.

### F8 — 15px mobile inputs trigger iOS focus zoom · S3 · frequency 3 · confidence 3
- **Observation:** "On mobile, inputs use 15px font."
- **Evidence:** 15px is below the 16px iOS autozoom threshold — derived from the stated value, not measured in a browser.
- **Principle:** `INP-12` mobile inputs ≥16px; `TYPE-01` 16px mobile body; WCAG 1.4.4 text resize.
- **Impact:** Perceptual/motor — focusing any field zooms the viewport, shifting the layout and hiding the CTA; the user must pinch back out between fields, on the step where the keyboard is already covering half the screen.
- **Root cause:** Token — one type size reused from desktop controls.
- **Fix:** 16px minimum for input text on coarse pointers; keep labels at 13–14px. Verify with `font-size: 16px` on the Input component and `font-size: max(16px, 1rem)` so user zoom is not defeated.
- **Acceptance:** On iOS Safari, focusing each field leaves the viewport scale unchanged; the focused field and the CTA remain visible above the keyboard.

### F9 — Two-step commitment order puts the card before the decision · S3 · frequency 2 · confidence 2
- **Observation:** Review comes **after** Payment; the summary the user is meant to check is shown only once card details are already entered.
- **Evidence:** Step order Address → Payment → Review; total absent until Review (see F5).
- **Principle:** `FORM-09` review before commit; `COG-09` prevent errors before validating; peak–end — the last screen before the charge should be the confirmation of what is being bought.
- **Impact:** Cognitive — the sequence asks for the most sensitive input before the user has confirmed the amount, address, and delivery. Any correction at Review means walking backwards through a payment form.
- **Root cause:** Flow ordering. "Review" is treated as a receipt preview rather than a decision point.
- **Fix:** Collapse to two steps: **Address & delivery → Payment (summary + total + Place order)**. The final screen then carries the decision and the action together, which also removes the duplicate-summary cost and matches the <3-step / ~11-field benchmark. If three steps are kept, move Review before Payment.
- **Acceptance:** The amount, address, and delivery estimate are all confirmed before the card number is requested; the last action before the charge is a single "Place order" on a screen showing the total.

## Recompose check

- **Squint (on spec):** The review screen has one clear action; every other screen's primary action is implied but unaccompanied — no progress, no total, no persistent status. Hierarchy exists locally, not across the flow.
- **Grayscale:** Step distinction is absent by construction, so it cannot survive desaturation. Any error state that relied on the toast's color would fail `A11Y-10`.
- **Five questions in ≤2s:** *Where am I?* No (F6). *What can I do?* Yes. *What matters most?* No on Payment — the amount is missing (F5). *What happens if I act?* Partially — the CTA is unambiguous, but with no loading state the user cannot tell whether it registered (F2). *How do I get back?* No — Back exits the flow and drops the discount (F4). Two of five answerable.
- **Walk the path:** Interrupt at Payment → return: state is lost. Decline → recover: state is lost and the cause is unknown. Repeat 20 times: the forced-account and re-entry costs compound. The worst recovery path is the flow's defining memory, and it is the weakest part.
- **Not verifiable:** whether focus moves to the step heading on transition, whether the toast has an `aria-live` container that pre-exists the message, and whether fields carry `autocomplete` tokens. Treat as open tests, not defects.

## What to keep

- Three-step chunking itself: address and payment are genuinely separate decisions, and `FORM-02` supports one job per step.
- The Review summary as a concept — a final look before an irreversible charge is correct (`FORM-09`); only its position and content need work.
- A named "Place order" CTA — a verb naming the outcome (`BTN-02`), not "Submit".
- The toast as a *secondary* cue is fine once a persistent inline error exists.

## Residual risk

- **Frequency estimates** for F7 and F9 assume a mixed new/returning audience; a pure repeat-purchase store would lower F7.
- **CVC re-entry after decline** may be mandated by the processor; confirm before promising full card retention. Retaining the tokenized PAN is preferable to retaining raw digits.
- **Not tested:** real decline codes, whether the reload also empties the server-side cart, and whether the promo code is stored on the cart or only in client state. All three change the size of F1 and F4.
- **Do not change** the step count to one long form without measuring: 8 fields over 2 steps is within benchmark, and a single long form is a legitimate variant only when the fields are order-independent.
