# Checkout Flow Audit

## Executive summary

The reported complaint — "I have to re-enter everything when my card is declined" — is not a payment bug. It is the visible symptom of a checkout that treats navigation and failure as full resets. Every design decision listed in the artifact compounds the same weakness: the flow holds no state, gives no position, gives no feedback, and gives the user no way out except backward into a cart that has also lost data.

The highest-leverage fix is architectural, not cosmetic: make checkout a single stateful experience that survives step changes and payment failures, then layer feedback and recovery on top. Fixing the toast alone would leave the core failure in place.

Severity key: **P0** blocks completion or destroys user work; **P1** causes errors, abandonment, or inaccessible use; **P2** degrades confidence or polish.

---

## What is actually happening

A declined card is a normal, expected outcome — roughly 1 in 10 online payment attempts fails on the first try, and most of those succeed on retry. The flow currently treats this routine event as a fatal reset:

1. The user completes Address and Payment.
2. The issuer declines.
3. The page reloads to Address with every field blank.
4. A toast says "Payment failed" and vanishes in four seconds.

The user has lost their address, their card entry, their sense of where they are, and any explanation of what went wrong. They cannot tell whether the card was declined, the network failed, or the site broke. The only recovery path is to retype everything and hope. Many will not.

This is a **P0** defect. It converts a recoverable payment problem into abandonment.

---

## Findings

### 1. State is destroyed on payment failure (P0)

**Problem.** Reloading to an empty Address step discards all entered data. This is the single largest cause of the complaint and the largest revenue leak.

**Why it happens (likely).** The decline handler almost certainly performs a full page navigation or a hard reload rather than handling the error in place. There may also be no client-side draft persistence, so even a soft re-render loses values held only in component memory.

**Recommendation.**
- Handle declines **in place** on the Payment step. Do not navigate. Keep the user on Payment with the card form intact.
- Preserve Address and any promo code in a checkout draft that survives step changes, soft reloads, and session recovery. Persist the draft (session storage or server-side checkout session) keyed to the cart.
- Never re-ask for data the user has already supplied. On retry, pre-fill everything except the sensitive card fields.
- Re-populate the card number and expiry if the payment provider allows tokenized retry; at minimum keep expiry and cardholder name and re-focus the card number field. Never persist CVC.

**Acceptance criteria.** A declined payment leaves the user on Payment with address data intact, a visible inline error, and a retry path that requires no re-entry beyond card details the provider cannot retain.

---

### 2. The error message is uninformative and disappears (P0)

**Problem.** "Payment failed" in a bottom-right toast, auto-dismissed after four seconds, tells the user nothing actionable and may be missed entirely — especially on mobile, where a bottom-right toast can sit under the keyboard, a sticky CTA, or the browser chrome. It also violates WCAG 2.2.1 (timing adjustable) for anyone who reads slowly or uses a screen reader.

**Recommendation.**
- Replace the toast with a **persistent inline error region** at the top of the Payment step and adjacent to the card fields, announced via `role="alert"` / `aria-live="assertive"`.
- Use the decline reason from the processor, translated into plain language, with a next step. Examples:
  - "Your bank declined this card. Check the number and expiry, or try a different card."
  - "This card was declined for insufficient funds. Try another payment method."
  - "We couldn't reach your bank. Your details are saved — try again."
- Never say only "failed." Distinguish **declined**, **verification required (3-D Secure)**, **network/timeout**, and **system error**, because the correct user action differs for each.
- Keep the message until the user acts or succeeds. If a toast is used at all, it must be supplementary, not the only channel, and must not auto-dismiss when it carries an error.

**Acceptance criteria.** Error text names the cause and the remedy, persists until resolved, is programmatically announced, and is reachable by keyboard and screen reader at the point of failure.

---

### 3. No step indicator — the user cannot see where they are or what remains (P1)

**Problem.** A three-step flow with no progress indicator forces the user to hold the model in their head. Combined with a reset to Address, it makes the flow feel longer and more fragile than it is. Users cannot judge effort before committing, which raises abandonment at the first step.

**Recommendation.**
- Add a compact, persistent step indicator: **Address → Payment → Review**, with the current step marked by more than colour (weight, label, `aria-current="step"`).
- Show it on every step, including mobile. On narrow screens, use "Step 2 of 3 · Payment" rather than squeezing three labels.
- Make completed steps clickable to revisit and edit, with state preserved. This is where a step indicator earns its keep: it turns linearity into navigation.
- Do not make future steps clickable.

**Acceptance criteria.** At any point the user can state which step they are on and how many remain; completed steps are revisitable without data loss.

---

### 4. "Place order" has no loading state and stays clickable (P0)

**Problem.** With no pending state, users double-submit. That produces duplicate charges, duplicate orders, or a second decline — and it makes the interface feel broken during the one moment that matters most. Leaving the button live also invites repeated taps precisely when the system is slow.

**Recommendation.**
- On submit: disable the button, swap the label to a progress state ("Placing order…"), and show a spinner or inline progress. Preserve button width to avoid layout shift.
- Guard against duplicate submission at the code level with an idempotency key, not just visually. The UI fix prevents most double taps; the server guard prevents the rest.
- Set a timeout with a recoverable state: after ~15–20 seconds, show "This is taking longer than usual" with a retry that does not create a second order.
- Announce state changes to assistive tech (`aria-busy`, live region).

**Acceptance criteria.** One order per intent. The button cannot be triggered twice, the pending state is visible and announced, and slow networks produce guidance rather than a dead button.

---

### 5. Browser Back exits checkout and clears the promo code (P0)

**Problem.** Back is a primary navigation control, and users press it to correct a mistake — exactly the moment they are most likely to abandon. Sending them to the cart and wiping the promo code punishes the behaviour the flow should support. It also breaks the mental model set by the step indicator: Back should move one step, not exit.

**Recommendation.**
- Intercept Back within checkout and map it to **step navigation**: Review → Payment → Address. Only Back from Address should leave to the cart.
- Persist the promo code in the checkout draft and re-apply it on return. Show it on Review with an edit affordance.
- If the user genuinely leaves, keep the draft so returning restores their work, with a clear "Welcome back — your details are saved" state.
- Avoid trapping the user: make "Return to cart" an explicit link, and let Back out of Address work normally.

**Acceptance criteria.** Back moves one step inside checkout; promo code survives all step transitions and returns; exiting is possible and restores the draft.

---

### 6. Account is required — no guest checkout (P1)

**Problem.** Forced account creation is one of the best-documented causes of checkout abandonment. Users who are buying once do not want a relationship; they want the item. The requirement also adds a password decision at the highest-friction moment.

**Recommendation.**
- Offer **guest checkout as the default**, with account creation as an optional, post-purchase step ("Save your details for next time") after the order is confirmed.
- If accounts are a hard business requirement, frame it as "Continue as guest" versus "Sign in," and defer registration until after payment.
- Allow guest order lookup by email plus order number.

**Acceptance criteria.** A first-time user can complete a purchase without creating a password; account creation is offered after success, not gated before it.

---

### 7. Order total is absent from the Payment step (P1)

**Problem.** Asking for card details without showing the amount is a trust failure. Users reasonably suspect hidden charges, and the absence of a total at the moment of commitment increases drop-off and chargebacks.

**Recommendation.**
- Show an order summary on every step, collapsible on mobile: item count, subtotal, shipping, tax, discount, and **total due today**, with the currency explicit.
- Keep it visible on Payment, ideally as a compact sticky summary on desktop and an expandable "Order total: $X" row on mobile.
- Show the same total on Review and on the confirmation so the numbers reconcile.

**Acceptance criteria.** The exact amount charged is visible on Payment and Review, matches the confirmation, and includes all fees and discounts.

---

### 8. Mobile inputs use 15px font (P1)

**Problem.** iOS Safari zooms the viewport when a focused input's font size is below 16px. At 15px, every field tap causes an involuntary zoom, which shifts layout, hides context, and makes the form feel broken. It also sits below comfortable mobile reading size.

**Recommendation.**
- Set form input font size to **at least 16px** on mobile.
- Use `inputmode` and `autocomplete` correctly: `cc-number`, `cc-exp`, `cc-csc`, `postal-code`, `address-line1`, `country`. This enables autofill and card scanning, which materially reduce entry errors.
- Give inputs visible labels (not placeholder-only), 44px minimum touch targets, and adequate spacing.
- Keep the CTA above the keyboard or ensure the form scrolls so it is not obscured.

**Acceptance criteria.** Focusing any field does not zoom the page on iOS; autofill populates address and card; every field has a persistent label and a 44px target.

---

## Cross-cutting issues worth fixing in the same pass

- **No inline validation.** Validate on blur, not on every keystroke, and not only on submit. Show field-level messages with clear recovery. Card number formatting and expiry masking should be automatic.
- **No review of what "Review" contains.** Ensure Review shows address, payment method (last four digits only), line items, shipping method, and total — each with an edit link back to the relevant step, state preserved.
- **Accessibility.** Confirm focus management on step change (move focus to the step heading), error association via `aria-describedby`, visible focus rings, and no reliance on colour alone in the step indicator or errors.
- **Trust and clarity.** Show security cues near card entry, accepted card marks, and a clear cancellation/return policy link. Do not overdo badges; one credible signal beats five.
- **Analytics instrumentation.** Track step views, decline reasons, retry success, back-button use, and drop-off by step so the fixes above can be measured.

---

## Recommended redesign

**Flow:** Cart → Checkout (single page with Address, Payment, Review sections, or a stepper that preserves state) → Confirmation.

1. **Entry.** Guest checkout default; sign-in optional; promo code applied and persisted.
2. **Address.** Autocomplete-enabled, 16px inputs, inline validation, persistent summary.
3. **Payment.** Order total visible; card fields with correct autocomplete; submit shows pending state and is idempotent.
4. **Failure.** Stay on Payment. Persistent, specific, announced error. Address intact. Retry requires only what cannot be retained.
5. **Review.** Everything editable, totals reconciled, single clear CTA.
6. **Back.** Moves one step; draft preserved; explicit exit to cart.
7. **Confirmation.** Order number, total, delivery estimate, optional account creation.

The underlying principle: **the user's work is the most valuable thing in the flow.** Navigation, errors, and reloads must never destroy it.

---

## Prioritised plan

| Priority | Fix | Effort | Impact |
|---|---|---|---|
| P0 | Handle declines in place; preserve all non-sensitive data | M | Very high |
| P0 | Persistent, specific, accessible inline error | S | Very high |
| P0 | Loading state + idempotent submit | S | High |
| P0 | Back = step navigation; promo persists | M | High |
| P1 | Guest checkout | M | High |
| P1 | Order total on Payment | S | High |
| P1 | 16px mobile inputs + autocomplete/inputmode | S | Medium-high |
| P1 | Step indicator | S | Medium |
| P1 | Inline validation everywhere | M | Medium |
| P2 | Review/edit links, trust cues, analytics | M | Medium |

**Sequencing.** Ship the four P0 items together — they are one coherent change to state handling and feedback, and shipping them separately leaves users exposed to the same reset. Then guest checkout and the total, then mobile typography and validation, then instrumentation.

---

## How to validate

- **Usability test:** force a decline in a prototype and observe whether users recover without re-entering address data, and whether they can explain why the payment failed.
- **Metrics:** decline-to-retry rate, retry success rate, step drop-off, back-button exits, duplicate-order rate, guest vs account conversion.
- **Accessibility:** screen-reader pass on error announcement and step changes; iOS field-focus zoom check at 15px vs 16px.
- **Edge cases:** 3-D Secure challenge, timeout, expired card, promo code invalidated mid-flow, session expiry, and returning to a saved draft.

The fix is not a better toast. It is a checkout that remembers the user, tells them the truth when something fails, and lets them continue from where they were.
