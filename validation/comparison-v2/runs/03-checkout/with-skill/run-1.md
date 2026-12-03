# UX Audit — Three-step checkout (Address → Payment → Review)

## Context & assumptions

- **Artifact:** written flow spec, not a screenshot or live build. Structure and behavior are auditable; pixels are not.
- **User:** consumer purchaser, likely mobile, one-shot task, moderate-to-high anxiety (money, card data, time).
- **Job:** "Pay for what is in my cart without losing my details, being charged twice, or having to start over."
- **Platform:** responsive web; mobile behavior is stated (15px inputs), desktop unspecified.
- **Stakes:** financial and irreversible. A wrong action here costs money, not a click.
- **Assumption:** "reloads to the Address step" means a full navigation, not a client re-render. If it is a re-render, F1's fix is smaller but the finding stands.
- **Not verifiable:** contrast, label placement, focus rings, heading order, `autocomplete` tokens, card-field formatting, trust row, 320px / 400% reflow, screen-reader announcement, and whether Review shows the total.

## Verdict

The skeleton is right: three named steps, address before payment (cheap data first), and a genuine review before an irreversible commit. But the flow models failure as a **page reset** instead of a **field error**, so its worst moment destroys the most work — the exact definition of a peak–end failure. The single highest-leverage fix is to submit payment **without navigating**: async submit plus a session draft, so a decline lands back on a populated Payment step with one inline, actionable message. The remaining defects (double-submit, hidden total, Back clearing the promo, forced account) all compound the same trust deficit: this checkout does not look after the user's work.

## Scorecard

| Dimension | 0–4 | Evidence |
|---|---|---|
| Hierarchy | 2 | Review has one clear primary; Payment omits the total, so its second-most-important fact is absent. |
| Clarity | 2 | Step names are plain; "Payment failed" names neither cause nor fix. |
| Consistency | 2 | The three steps disagree on what Back does and how errors are handled; no shared progress model. |
| Efficiency | 1 | Forced account plus full re-entry (8 fields) after any decline. |
| Feedback & states | 1 | No processing state; success, 3-D Secure, offline, session-expiry undefined. |
| Error handling | 0 | A decline deletes every value the user entered. |
| Accessibility | 1 | 15px mobile inputs force zoom on focus; error announcement and focus handling unverified. |
| Craft | 2 | Conventional structure, sensible step order, no gratuitous novelty. |

**Overall 1.4 / 4** (accessibility ≤1 caps the total at 2.0).

## Inventory — states present vs. missing

This is the part the spec skips, and most of the defects live here.

| Entity | Present | Missing |
|---|---|---|
| **Address** | default | inline validation, address-lookup failure, unsupported country, autofill mismatch, saved address |
| **Payment** | default, declined (as a page reset) | validating, processing, expired card, insufficient funds, 3-D Secure / SCA, offline, retry after decline |
| **Review** | default | submitting, price-changed-since-cart, out-of-stock, expired promo |
| **Flow** | — | guest path, draft resume, duplicate-submit guard, session expiry with cart preserved, confirmation/success |

## Findings (severity-ordered)

### F1 — A decline erases the entire order and returns the user to step 1 · S1 · frequency 3 · confidence 3

- **Observation:** On card decline the page reloads to Address with every field empty; the only signal is a bottom-right toast reading "Payment failed" for 4 seconds.
- **Evidence:** Spec states reload → Address, "all fields empty," toast 4s. Eight fields (5 address + 3 card) are discarded.
- **Principle:** `FLOW-04` preserve work across error · `FORM-08` · `INP-13` · `FBK-05` error = what/why/fix/preserved input · WCAG 3.3.7 Redundant entry.
- **Impact:** Behavioral — loss aversion is the dominant force in checkout; re-typing a card after a failure is where users abandon. It also violates the "never re-ask provided data" success criterion outright.
- **Root cause:** Interaction + state coverage. Decline is treated as a **navigation event** rather than a **field-level error**, so the DOM — and with it every value — is destroyed by design.
- **Fix:** Submit payment with `fetch`/XHR so the page never navigates. Keep the user on Payment; show an inline error at the card field and a summary banner at the top of the step. Persist address and non-sensitive fields to a session-scoped draft (`sessionStorage`, keyed to the cart). Do **not** persist PAN or CVC (PCI DSS); keep the PSP's hosted field mounted so the token survives, and display only last-4.
- **Acceptance:** Simulate a decline → Address values intact, Payment still on screen, card field focused, error announced, retry possible in one action; zero full-page reloads.

### F2 — "Place order" can be pressed repeatedly with no processing state · S1 · frequency 2 · confidence 3

- **Observation:** The button has no loading state and stays clickable after activation.
- **Evidence:** Spec states "no loading state and stays clickable"; no `aria-busy`, no disabled state, no idempotency key mentioned.
- **Principle:** `BTN-06` loading locks width and prevents double submit · `FBK-01` acknowledge within 100ms · `MOTION-03`.
- **Impact:** Financial harm — a double tap on a slow connection can create two orders or two charges, then a support ticket to reverse one. Nothing tells the user the first press registered.
- **Root cause:** Interaction / state coverage. No "submitting" state exists.
- **Fix:** On press: lock width, swap label to "Processing…", disable the whole form (not just the button), set `aria-busy="true"`. Send a client-generated idempotency key. Past 1s, keep the progress cue; never silently re-enable while the request is in flight.
- **Acceptance:** Ten rapid activations produce exactly one order; button geometry does not shift; screen reader hears "Processing."

### F3 — An account is mandatory; there is no guest path · S2 · frequency 3 · confidence 3

- **Observation:** No guest checkout exists; account creation is required before purchase.
- **Evidence:** Spec states "no guest checkout; an account is required." Forced account is a top-three documented abandonment cause (Baymard: ~18%).
- **Principle:** `BEH-08` ask for commitment after value · `COG-06` absorb complexity · checkout structure: guest is the prominent option, not a link.
- **Impact:** Behavioral — a first-time buyer must invent a password before they have received anything. That is a commitment asked before value, and it is a hard stop for the subset who will not register.
- **Root cause:** Strategy / flow — a business rule leaking into the critical path.
- **Fix:** Make guest checkout the default and most prominent path; offer "Save my details for next time" **after** payment succeeds, pre-filled from the order. Keep sign-in for returning users. If accounts are a genuine business requirement, state the tradeoff explicitly rather than hiding it.
- **Acceptance:** A new user completes a purchase in ≤8 fields without creating a password; account creation is offered post-purchase.

*S1 for the guest subset — the task is impossible for them. Classified S2 because it remains possible via registration.*

### F4 — The order total is absent on the Payment step · S2 · frequency 3 · confidence 3

- **Observation:** The total is not shown while card details are entered.
- **Evidence:** Spec: "The order total is not shown on the Payment step." The amount appears only at Review or in the cart.
- **Principle:** Checkout structure — total always visible · loss aversion (40% of non-browsing abandonment is attributed to extra costs appearing late).
- **Impact:** Cognitive + behavioral. The user commits card data without knowing the number; any later difference reads as bait-and-switch even when it is only tax or shipping.
- **Root cause:** Structure / content — summary split from the commitment step.
- **Fix:** Sticky order summary at 40–45% width on desktop; on mobile a collapsible summary whose **total stays pinned**. Show subtotal, shipping, tax, discount, and final total on every step.
- **Acceptance:** Total visible on all three steps without scrolling or interaction, at 320px and 1440px.

### F5 — "Payment failed" is transient, vague, and the only error channel · S2 · frequency 3 · confidence 2

- **Observation:** The sole failure signal is a 4-second bottom-right toast with no cause and no next action.
- **Evidence:** Copy is exactly "Payment failed"; duration 4s; no inline message, no error summary, no field association stated.
- **Principle:** `OVL-05` toasts are never the only channel for errors · `FBK-05` what/why/fix · `INP-04` · `PERC-08` state changes must be perceptible.
- **Impact:** Cognitive — the user cannot distinguish a declined card from an expired one, a bank block, or a 3-D Secure failure, so the only available action is "try the same thing again."
- **Root cause:** Content + state coverage. One generic string for a family of distinct causes.
- **Fix:** Persistent inline banner at the top of Payment plus a field-level message, driven by the PSP decline code: "Your bank declined this card (insufficient funds). Try another card or contact your bank." Add an alternate-payment affordance within two clicks. Use `role="alert"`; let a toast supplement, never replace. (The 4s duration is within default 4–8s — the channel and copy are the defect, not the timing.)
- **Acceptance:** Error persists until resolved, is announced, and names both the cause and the next action; message survives a retry attempt.

### F6 — Browser Back exits checkout and wipes the promo code · S2 · frequency 2 · confidence 3

- **Observation:** Back from Payment leaves checkout for the cart and clears the applied promo.
- **Evidence:** Spec: "Browser Back from Payment exits to the cart and clears the promo code."
- **Principle:** `NAV-04` back matches platform expectation · `FLOW-03` every step has an exit · `COG-13` support resumption.
- **Impact:** Behavioral — Back is the universal "undo my last step" reflex. Here it silently discards a discount, which the user reads as the site losing their money-saving work.
- **Root cause:** Interaction — history does not model the steps; promo state is scoped to the step instead of the cart.
- **Fix:** Give each step its own history entry; Back at Payment returns to a populated Address; Back at Address returns to the cart. Store the promo on the cart, not the step. Reserve leaving checkout for an explicit "Return to cart" link.
- **Acceptance:** Back from Payment → Address with values intact; promo still applied; Forward restores Review.

### F7 — Mobile inputs at 15px trigger zoom on every focus · S2 · frequency 3 · confidence 3

- **Observation:** Inputs are 15px on mobile.
- **Evidence:** Spec states 15px. iOS Safari zooms the viewport when a focused field's computed font-size is below 16px; the rule is derived, not estimated.
- **Principle:** `INP-12` mobile inputs ≥16px to prevent zoom · `TYPE-01` 16px mobile reading text.
- **Impact:** Ergonomic — every field tap shifts the layout, can push the CTA off-screen, and forces a pinch-out before the next field. On a five-field address step that is five disruptions.
- **Root cause:** Token — a desktop type step reused on mobile.
- **Fix:** 16px minimum on all inputs at mobile breakpoints (1rem with a 16px root). Confirm correct `type`, `inputmode`, and `autocomplete` (`cc-number`, `cc-exp`, `cc-csc`, `postal-code`, `address-line1`) so the numeric keyboard and autofill engage.
- **Acceptance:** Focusing any field on iOS does not change viewport scale; the right keyboard appears per field.

### F8 — There is no step indicator · S3 · frequency 3 · confidence 3

- **Observation:** None of the three steps shows position or remaining work.
- **Evidence:** Spec: "There is no step indicator."
- **Principle:** `FLOW-05` show progress with meaning · `COG-12` · `NAV-02` show current location.
- **Impact:** Cognitive — "how much is left?" is unanswerable, and Review arrives as a surprise rather than a planned checkpoint. Small at three steps; it becomes material precisely when F1 and F6 fire, because the user cannot tell whether they moved forward or backward.
- **Root cause:** Structure — the steps are named in the spec but never surfaced in the UI.
- **Fix:** "Step 2 of 3 · Payment" with the three step names, current one marked, completed ones checked. Keep it one line; no wizard chrome.
- **Acceptance:** A first-time user answers "where am I and how much is left?" within two seconds.

### F9 — The ending is undefined, and 3-D Secure has no state · S2 · frequency 2 · confidence 2

- **Observation:** The spec stops at "Place order." No confirmation screen, order number, receipt, or delivery estimate is described; there is also no SCA/3-D Secure redirect state, which is mandatory for many card transactions.
- **Evidence:** Absence in the flow description. Confidence 2 — the spec may simply omit it.
- **Principle:** `FLOW-06` design the ending (peak–end) · checkout states: 3-D Secure, success · `FLOW-10` no dead ends.
- **Impact:** Behavioral — the last thing the user remembers is the ambiguity of whether the payment went through. A 3DS redirect with no interstitial looks like a crash.
- **Root cause:** State coverage.
- **Fix:** Add an SCA interstitial ("Confirming with your bank…") that returns to a preserved Review on success and to Payment with an inline message on failure. Confirmation shows order number, total paid, delivery estimate, receipt email, and one next step ("Track order" / "Continue shopping").
- **Acceptance:** 3DS cancel returns to Payment with state intact; success screen shows a retrievable order number and does not re-submit on refresh.

## Recompose check

- **Squint:** Each step has one title and one action — good. Payment has no total, so the screen's second fixation is missing.
- **Grayscale:** Cannot verify; no colors are specified.
- **Five questions:** "Where am I?" fails (no indicator). "What happens if I act?" fails at Payment (no processing state, vague error). "How do I get back?" fails (Back exits rather than steps back).
- **Walk the path:** Decline — the worst moment is also the most destructive; peak–end inverted. Interrupt/return — no draft, so the user restarts. Repeat ×20 — every decline costs a full re-entry.
- **Seams:** Fixing F1 at the interaction level forces review of Z4 (does Payment still show the total after retry?) and Z5 (does Back still work?). Both are currently broken, so they must be fixed together or the decline fix will expose them.

## What to keep

- The **separate Review step** before an irreversible payment (`FORM-09`). Do not collapse it into Payment to "save a step."
- **Address before Payment** — cheap data first, sensitive data last.
- **One primary action**, "Place order," at the end of the form (`SCR-05`, `BTN-01`).
- **Three named steps.** Three is the right count; the problem is that they are invisible, not that there are too many.
- **Staying inside checkout after a decline.** The intent — recover in place — is correct; only the execution destroys the work.

## Residual risk

- **Uncertain:** whether "reload" is a full navigation or a re-render; whether Review shows the total; whether the toast is announced; whether labels persist; whether fields carry `autocomplete`. All are Verify items, not confirmed defects.
- **Test next:** decline with each major decline code; double-submit on throttled 3G; Back/Forward through all three steps; iOS focus on every field; 320px and 400% zoom; VoiceOver through a decline.
- **Do not change:** the three-step order, the dedicated Review step, or the single primary CTA. Fixing the state model should not become a redesign.
