# Checkout Flow Audit

**Scope:** Address → Payment → Review, with emphasis on the declined-card recovery path.

## Executive summary

The checkout is structurally sound — three steps, a review before commitment — but it treats a payment failure as a *restart* rather than a *retry*. That single decision converts the highest-intent moment in the funnel into total loss of work: the user's address, card entry, and review context vanish, and the only explanation is a four-second toast in the corner. Everything else in the audit is secondary to fixing this.

Two other issues materially damage conversion and trust: **account is mandatory** (no guest checkout), and **the order total is absent from the Payment step**, so users type card details without knowing what they'll be charged. The remaining findings — no step indicator, Back exiting to the cart and clearing the promo code, no loading state on Place order, 15px mobile inputs — are each individually fixable and collectively explain a flow that feels improvised rather than designed.

---

## Findings, ranked

### 1. Card decline wipes the entire checkout — severity: critical

**What happens:** On decline, the page reloads to Address with every field blank. A toast reads "Payment failed" and disappears in four seconds.

**Why it's the worst possible failure mode:**
- It destroys *all* work, not just the failed input. The address was valid; the card may have been valid but declined for a reason unrelated to the data (insufficient funds, bank block, expired card, 3-D Secure step-up). None of that justifies clearing the name and ZIP.
- The page reload means the user loses scroll position, any applied promo code, shipping selection, and their mental model of where they were. It reads as a crash, not a validation error.
- "Payment failed" is a dead end. It gives no reason, no next action, and no reassurance that the details were received. Users cannot distinguish "my card is bad" from "your site is broken."
- Four seconds is far too short for an error that costs the user several minutes of re-entry, and bottom-right is outside the natural reading path on the Review step. It may be missed entirely on mobile or by screen-reader users (toasts are rarely announced unless explicitly wired to a live region).
- Because "Place order" has no loading state and remains clickable, a user who doesn't see the toast will click again — and the flow's state is now ambiguous enough that duplicate attempts are likely.

**Root cause:** The decline handler appears to treat any non-success response as a full navigation reset rather than a field-level error on the Payment step. Checkout state is evidently not persisted outside the page, so a reload is the only way the implementation knows how to "reset."

**Fix — the decline must be a retry, not a restart:**
1. **Stay on Review**, or return to **Payment** if the failure is card-specific. Never to Address.
2. **Preserve everything**: name, address, city, ZIP, country, promo code, shipping method. Card number may be masked and kept (last four) with a "Use a different card" affordance; never require the user to retype the address.
3. **Show a persistent, inline error block** at the point of failure, not a transient toast. Include: what happened ("Your bank declined this card"), a plain-language likely cause, and the next step ("Try another card" / "Contact your bank" / "Pay another way"). Keep it visible until resolved.
4. **Keep the CTA live but guarded**: disable it during the request, show a spinner/label change ("Placing order…"), and re-enable only after a definitive response. Guard against double submission server-side with an idempotency key.
5. **Map decline codes to copy.** Generic "Payment failed" is unacceptable; distinguish at minimum: declined, expired card, incorrect CVC, insufficient funds, authentication required, and processing error. Each has a different remedy.
6. **Announce the error** to assistive tech via `role="alert"` / `aria-live="assertive"` and move focus to the error heading.

**Acceptance criteria:** A declined card leaves the user on Payment/Review with all non-card data intact, a visible reason, and a single obvious recovery action; no full page reload; no field is cleared except where the user chooses to replace it.

---

### 2. No guest checkout — severity: critical

**What happens:** An account is required before purchase.

**Why it hurts:** Forcing registration at the point of payment is a well-documented conversion killer — it adds a password decision, an email-verification loop, and a trust ask at the exact moment the user is trying to give you money. It also creates a second failure surface (password rules, duplicate email) inside checkout. Users who abandon here rarely come back; the intent is perishable.

**Fix:** Offer guest checkout as the default path, with an optional "Create an account to track this order" checkbox on Review or the confirmation page — *after* the purchase, when the value is concrete. If accounts are a hard business requirement, defer the ask to post-purchase, not pre-payment.

---

### 3. Order total missing on Payment — severity: high

**What happens:** The Payment step collects card details without showing the amount, shipping cost, tax, or what's being bought.

**Why it hurts:** Users are asked to commit card details blind. This is both a trust problem and a legal/expectation problem in many jurisdictions; it also invites abandonment at Review when the total finally appears and differs from expectation ("shipping was how much?"). Cost surprises at the last step are a leading cause of cart abandonment.

**Fix:** Show a compact, always-visible order summary on Payment — line items or count, subtotal, shipping, tax, discount, and **total due today**. On mobile, collapse to a tappable total row that expands. Keep the same summary on Review so the number doesn't move.

---

### 4. Back from Payment exits to cart and clears the promo code — severity: high

**What happens:** Browser Back leaves checkout entirely and discards the promo code.

**Why it hurts:** Back is the universal "I want to change something" gesture. Users hit it to fix an address, switch shipping, or re-check the cart — and are punished with a lost discount code, which they may not remember or be able to re-find. This is a data-loss bug masquerading as navigation.

**Fix:** Intercept Back within checkout: Payment → Address, Review → Payment, with state preserved. Persist promo code and cart in durable storage (session or server-side draft keyed to the session) so any exit and return restores it. Only Back from Address should leave to cart, and even then the promo code should survive.

---

### 5. No step indicator — severity: medium

**What happens:** Three steps exist but the user is never told where they are, how many remain, or what's coming.

**Why it hurts:** Checkout is a high-anxiety, low-attention context. Without a progress model, each screen feels open-ended; users can't judge whether "Review" is the end, and they can't predict that a decline will send them backward (which makes finding #1 feel like a system reset rather than a correction). It also makes the flow harder to resume after any interruption.

**Fix:** A simple three-step indicator (Address · Payment · Review) with current/completed/upcoming states, visible on all steps, plus a step heading that matches the indicator label. Keep it non-interactive for completed steps unless you support safe editing (which you should — allow jumping back to a completed step with state intact). On mobile, a compact "Step 2 of 3 · Payment" label is sufficient.

---

### 6. No loading state; CTA stays clickable — severity: high

**What happens:** Tapping "Place order" produces no feedback and the button remains active.

**Why it hurts:** Users cannot tell whether the tap registered, so they tap again — duplicate charges and duplicate orders are the predictable result. On slow networks this is near-certain. It also makes the decline feel even more like a crash: nothing happened, then everything vanished.

**Fix:** On submit, immediately disable the button, change the label to "Placing order…", show an inline spinner, and block further submits. Keep the user on Review with the summary intact. On success, go to confirmation. On failure, restore the button and show the inline decline error (see #1). Pair with server-side idempotency so a retry can't double-charge.

---

### 7. 15px mobile inputs — severity: medium

**What happens:** Input font size is 15px on mobile.

**Why it hurts:** iOS Safari auto-zooms when a focused input's font size is below 16px. The viewport jumps, the layout shifts, and the user must pinch back out — on every field, in a five-field address form. It feels broken and increases abandonment and mistyping.

**Fix:** Set input font size to at least 16px on mobile (or use a media query to bump to 16px on small screens). Add `autocomplete` tokens (`name`, `street-address`, `address-level2`, `postal-code`, `country`, `cc-number`, `cc-exp`, `cc-csc`) and correct `inputmode`/`type` so autofill and card scanning work. Also ensure labels are programmatically associated and errors are linked via `aria-describedby`.

---

## Smaller issues worth fixing in the same pass

- **Country field:** unclear whether it's a select, and whether it drives address format, tax, and shipping. Make it a searchable select and re-render ZIP/postal labeling and validation per country.
- **No field-level validation timing:** validate on blur, not on every keystroke; never clear a value to signal an error.
- **Decline toast placement/duration:** if a toast is retained for non-blocking messages, place it near the action, persist it until dismissed, and never use it as the sole channel for a blocking error.
- **Promo code entry point:** if promo codes exist, they should be visible and editable on Review and preserved through all steps.
- **Missing order summary on Address:** optional, but a persistent mini-summary reduces "what am I buying" anxiety throughout.
- **Confirmation page:** not described. It should restate the order, total, delivery estimate, and next steps — and be the natural home for the optional account creation.

---

## Target flow

**Address** → **Payment** → **Review** → **Confirmation**, with a persistent step indicator and a persistent order summary from Payment onward.

- Back moves one step back with state intact; only Back from Address exits to cart (promo code preserved).
- Payment shows the total due.
- Review shows the full summary and a guarded "Place order" CTA.
- Any payment failure returns the user to Payment (card-specific) or keeps them on Review (order-level), preserving all data, with an inline, persistent, specific error and a clear retry path.
- Guest checkout is available by default; account creation is offered after purchase.

## State model

Persist a single checkout draft — contact, address, shipping, promo, card token/last-four, and step — keyed to the session and mirrored server-side. Treat it as the source of truth so reloads, Back, and decline recovery restore rather than reset. Never store raw PAN/CVC; tokenize at the payment provider and keep only what's needed to display "Visa •••• 4242."

## Measurement

Instrument: step-level drop-off, time per step, decline rate by code, decline-to-retry rate, retry success rate, duplicate-submit attempts, Back-button usage, guest vs. account conversion, promo-code loss events, and mobile zoom/field-error rates. Success for this work = decline recovery rate up, address re-entry eliminated, duplicate order attempts to near zero, and Payment-step abandonment down.

## Roadmap

1. **Now (critical):** decline recovery without data loss, inline specific errors, loading/idempotent submit.
2. **Next (high):** guest checkout, total on Payment, Back interception with promo persistence.
3. **Then (medium):** step indicator, 16px mobile inputs plus autocomplete/inputmode, field validation polish.
4. **Later:** confirmation-page account creation, address-format localization, summary refinement.

## Open questions for the team

- Why is account creation mandatory — fraud, fulfillment, or legacy? That determines whether guest checkout needs a lighter verification step.
- What decline codes does the processor return, and which are actionable by the user vs. terminal?
- Is the promo code stored server-side or only in client state? (This explains the Back-button loss.)
- Is there a 3-D Secure / step-up flow, and where does it return the user?
