# Checkout Flow Audit — Decline Recovery

**Scope:** Three-step checkout (Address → Payment → Review). Focus on the reported complaint: users must re-enter everything when a card is declined.

**Verdict:** This is not a payment-gateway problem. It is a state-persistence and error-recovery problem, and the flow has at least four independent defects that each make declines worse. The reload-to-Address behaviour converts the single most stressful moment in the funnel — a decline — into a full data-loss event. Every additional step taken to recover is a step where a user abandons.

---

## 1. Root cause: the decline destroys the checkout session

The described behaviour — page reloads to Address with all fields empty — indicates the payment result is handled by a **full page POST/redirect**, and the checkout state lives only in DOM form fields, not in anything that survives navigation (server session, encrypted cookie, or client store keyed to a persisted cart).

That single architectural choice produces the complaint. Nothing about card validation, copy, or design polish fixes it. The fix is to keep the checkout state authoritative outside the form:

- Persist the checkout draft (address, contact, shipping selection, promo code) as the user advances, keyed to the cart/session, and rehydrate it on every load.
- Handle the decline as an **in-page result of an async authorization call**, not a page navigation. The card is submitted to the processor via tokenization; the decline comes back as a structured response you render in place. Never round-trip the user's entered data through a redirect.
- Prefill what you can from the account (the flow already requires one — see §6) and from the billing address the user just gave. A returning user should see an address form that is already populated and simply correct, not blank.

Card data is the one thing that legitimately cannot be repopulated — PCI rules mean you should never store PAN/CVC. That is fine: the user re-enters **card fields only**, on a page that still shows their address, their order summary, and their total. That is the difference between "annoying" and "start over."

**Acceptance criterion:** On decline, the user lands on Payment with address intact, promo intact, total visible, and only card fields cleared — with the cursor in the card number field and the decline message adjacent to it.

---

## 2. The toast is the wrong error channel, and 4 seconds is too short

`"Payment failed"` bottom-right, auto-dismissed in 4 seconds, fails on every axis:

- **It is not near the cause.** The user is looking at the card form. An error 800px away in the corner is not perceived as a response to their action.
- **It does not say what failed.** "Payment failed" is indistinguishable from network failure, session timeout, or a system error. Users cannot act on it. The single most useful fact — *why* the card was declined — is absent.
- **It disappears.** 4 seconds is roughly the time it takes to read a card number back to yourself. Users who look away, use a screen reader, or read slowly lose the only signal they got. Auto-dismissing errors is an accessibility failure (WCAG 2.2.1 Timing Adjustable applies to time limits on content the user needs).
- **It is not announced.** Toasts are notoriously unreliable for assistive tech unless explicitly wired to a live region. Assume it is silent to a screen-reader user.
- **It is not a record.** After it fades, there is no state on the page indicating the last attempt failed.

**Replace with a persistent inline error block, placed above the card fields**, that:

- States the decline in plain language and, where the processor provides a reason code, translates it: *"Your bank declined this card. This usually means the card details don't match what's on file, or the bank blocked the charge. Try another card, or contact your bank."*
- Stays until the user changes the card or navigates away — no timer.
- Is marked `role="alert"` / `aria-live="assertive"` and receives focus on render so it is announced and the user's next Tab lands in the card form.
- Preserves the entered card number's last four in the message so the user knows *which* card failed, e.g. *"Card ending 4242 was declined."* (Do not echo the full number.)
- Offers the recovery actions inline: **try a different card**, **edit billing address** (address mismatches are a common decline cause), **use a different payment method** if offered.

Separately: distinguish decline types in the copy. A hard decline (stolen card, closed account) should not invite retry — it should invite a different payment method. A soft decline (insufficient funds, temporary block, address mismatch) should invite retry or correction. Treating them identically wastes the user's time and increases repeat declines.

---

## 3. "Place order" with no loading state and no lockout

This is a correctness bug, not just a polish issue.

- **No loading state** means the user gets zero feedback that the tap registered. On a slow connection — exactly the condition under which declines and timeouts cluster — the rational response is to tap again.
- **Staying clickable** means those repeat taps can submit duplicate authorizations. At best the user sees multiple declines and multiple error toasts; at worst a retried capture results in a double charge or a hold for the full amount that the user then disputes. This is the kind of defect that generates support tickets and chargebacks, not just complaints.
- It also **destroys the error message**: if a second request is in flight when the first decline returns, the inline error and the loading state fight each other and the UI becomes incoherent.

**Fix:**
- On submit: disable the button, swap label to *"Placing order…"* with an inline spinner, set `aria-busy="true"` on the form region, and lock all inputs against edits.
- Use an idempotency key generated when the Payment step loads (or on first submit) so a retried request cannot create a second order. Server-side, reject any second authorization for the same key.
- Enforce a client-side guard so the handler cannot fire twice, and make the button's disabled state visible (reduced contrast plus the label change — not disabled-and-still-looks-enabled).
- On decline, re-enable the button, restore focus to the error, keep the idempotency key only if retrying the *same* card details is meaningful — otherwise regenerate it on new card input.
- Add a timeout with an explicit *"This is taking longer than expected"* state rather than an indefinite spinner, plus a way to check order status so the user isn't left guessing whether the order went through.

---

## 4. Browser Back exits to the cart and silently wipes the promo code

Back is not an edge case; it is how a large share of users move between steps, and it is the *first* thing many users do after a decline (to check what they're buying, or to change the address the bank rejected).

Current behaviour: Back from Payment → cart, and the promo code is cleared. That is two failures stacked:

- **Back should move one step back, to Address — not out of checkout entirely.** Implement each step as a real route (`/checkout/address`, `/checkout/payment`, `/checkout/review`) so the browser's history matches the user's mental model. Today the flow appears to be a single page swapping content, so Back falls through to whatever preceded checkout.
- **Promo code must survive navigation.** Promo code (and the discount it produced) belongs to the checkout draft alongside the address. Losing it is a silent price increase — the user returns to a higher total with no explanation, which reads as a bait-and-switch. Preserve it in the draft, and if it must be revalidated, revalidate on return and say so if it no longer applies.
- **Do not trap the user, but warn on real exit.** Back from Address to cart is fine and should keep everything. Leaving checkout entirely should not destroy the draft; restore it if the user returns within a reasonable window.

---

## 5. Step indicator and step model

There is **no step indicator**, in a flow with three named steps. The user cannot see where they are, how many steps remain, or what is still to come — which makes an error that throws them backwards feel like the flow restarted rather than paused at a known point.

- **Add a persistent three-step indicator**: Address → Payment → Review, with completed / current / upcoming states. Keep it in the same position on every step. Make it a `<nav>` with an ordered list and mark the current step with `aria-current="step"`; do not rely on colour alone — use a label plus weight or an icon.
- **Make completed steps re-enterable** from the indicator (edit address without losing card entry). Users routinely want to fix a billing address after a decline; let them, and return them to where they were.
- **Name the steps in the user's terms.** "Review" is fine; "Address" and "Payment" are fine, but consider "Contact & delivery" and "Payment" if contact details are collected — the label should predict the fields.
- **Review should be a read-back, not a gate.** It should show address, payment method (last four only), items, shipping, tax, promo, and the **total**, each with a clear edit affordance back to the relevant step. It should not be the only place a user can see the total.
- **Reconsider whether Review is needed.** Three steps for a five-field address, a card, and a summary is generous. If you are optimizing for completion, collapsing Payment and Review into one page (card fields + summary + Place order, all visible) removes a step, removes a second navigation failure point, and puts the total next to the button. Keep three steps only if the catalogue demands it. If you keep Review, the decline must return the user to **Payment**, not Address, and must not reset Review's contents.

---

## 6. Order total missing on the Payment step

Showing the total on Review but not on Payment is backwards. Payment is where the user decides whether to commit money; Review is where they confirm. Hiding the number at the moment of commitment forces users to either remember it or backtrack — and backtracking currently wipes their promo code (§4).

- Show a **persistent order summary** on every step: at minimum item count, shipping, tax, discount, and **total**, with the payment step showing the exact amount that will be charged and in the correct currency and formatting.
- Show it on mobile too, in a collapsed summary that expands, but the **total stays visible when collapsed**.
- State clearly what the charge is and when: *"You'll be charged $84.20 today"* rather than a bare number, especially for subscriptions or split payments.
- If the total can change with address (shipping, tax), updating it on the Payment step after an address edit is a trust requirement — a total that changes at Review after the user already entered card data is a classic abandonment trigger.

---

## 7. Account required, no guest checkout

Requiring an account before purchase is a direct, measurable drag on conversion, and it compounds every problem above: a declined user who is forced to re-authenticate before retrying is being asked to solve a password problem *and* a payment problem at the same time.

- **Offer guest checkout.** Collect an email for the receipt and order lookup, and offer account creation *after* the order is placed, prefilled. This is standard and it is the single highest-leverage change on this list after the state-persistence fix.
- If the business genuinely requires accounts, at minimum **persist the session through the decline** so the user is not bounced to login, and **do not re-prompt for a password** mid-checkout.
- If the user is signed in, **prefill address and offer saved cards** — with the caveat that saved-card declines need the same inline, persistent treatment and a clear path to a new card.

---

## 8. Mobile: 15px inputs

15px body text in inputs triggers **automatic zoom on focus in iOS Safari** (inputs below 16px zoom the viewport). The page then sits zoomed in, the user must pinch out, the keyboard covers the field, and the error message they need to read may be off-screen. On a decline, that is where recovery collapses.

- Set input font-size to **16px minimum** on mobile. This also improves legibility and tap accuracy.
- Use the correct input types and `autocomplete` tokens: `cc-number`, `cc-exp`, `cc-csc`, `name`, `address-line1`, `address-level2`, `postal-code`, `country`. These drive card scanners, autofill, and correct keyboards — which is most of the reason users mistype card data in the first place.
- Format card number in groups, auto-advance expiry/CVC, and validate inline on blur — not on every keystroke.
- Ensure the inline decline error is **scrolled into view** above the keyboard when it renders, and that focus moves there. A correct error that the user cannot see is not an error message.
- Check tap targets on "Place order" and the step indicator; 44px minimum height, and keep the primary action reachable above the keyboard.

---

## 9. Field-level and validation issues to fix while you're in here

Not the reported complaint, but they interact with decline recovery:

- **Address:** ZIP/city validation is country-dependent. Do not hard-require a 5-digit ZIP for non-US countries; do not present US state assumptions in a global form. Validate country first and adapt labels and formats.
- **Payment:** validate expiry as a real future date, not just `MM/YY` shape; validate CVC length by brand (3 vs 4); detect card brand from the number and show it. Do not reject a correctly-typed number because of spaces the user didn't enter.
- **Error placement:** every field error should sit adjacent to its field with an icon and text, tie to the input via `aria-describedby`, and set `aria-invalid`. Clearing the error when the user corrects the field is table stakes.
- **Review:** make the "edit" links real, focus-managed links back to the parent step, and return the user to Review on save. Today the flow likely loses position.
- **Decline → address mismatch path:** since a declined charge is often a billing-address mismatch, Review and Payment should make it trivially easy to correct the billing address and retry without losing the card *number* (i.e., without forcing re-entry of more than the fields that must change).

---

## Prioritised recommendations

| # | Change | Why it matters | Effort |
|---|--------|----------------|--------|
| 1 | Persist checkout draft; handle decline in-page instead of full reload | Eliminates the reported complaint at its root | Medium |
| 2 | Return declines to Payment with address/promo/total intact; clear only card fields | Restores only what PCI requires | Low (given #1) |
| 3 | Replace toast with persistent, inline, announced, reason-specific error | Makes the failure actionable and accessible | Low |
| 4 | Disable "Place order" on submit, add loading state, add idempotency key | Prevents duplicate auths and double charges | Low–Medium |
| 5 | Real routes per step; Back goes one step; preserve promo code | Stops silent price increases and checkout exits | Medium |
| 6 | Show total and order summary on every step, including Payment | Supports the decision at the moment of commitment | Low |
| 7 | Add a three-step indicator with completed/current/upcoming and edit paths | Orients the user; makes the flow's state legible | Low |
| 8 | Guest checkout, or at least session persistence through decline | Removes a known conversion drag and a second failure mode | Medium–High |
| 9 | 16px mobile inputs, correct `autocomplete`/input types, formatted card entry | Stops iOS zoom, reduces card-entry errors | Low |
| 10 | Country-aware address validation, brand-aware card validation, accessible field errors | Reduces declines caused by bad input | Medium |

---

## What "fixed" looks like

A user's card is declined. They stay on the Payment step. Their address, promo code, and the total are all still there. A message next to the card fields says the card ending 4242 was declined, gives the likely reason, and tells them what to do next. The card number field is focused and empty, ready for a different card. "Place order" is live again and cannot be double-fired. If they hit Back to change their billing address, they go to Address — not the cart — and their promo code and card choice are still there when they come back. If they succeed, the total is on screen the whole time, so nothing about the amount is a surprise.

That is the whole brief: **never destroy state the user has already paid for with their time, and never fail silently.**
