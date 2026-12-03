# UX Audit — Three-step checkout (Address → Payment → Review)

## Context & assumptions

- **Artifact:** Written flow spec, not a live build. No screenshot, DOM, or code.
- **Mode / zoom / domain:** Diagnose · Z5 (flow), with Z2 component detail where the spec names one · interaction, state coverage, accessibility.
- **User:** A shopper who has already decided to buy. Motivated, time-pressed, mildly anxious — the task is entering payment data, and the cost of error is money plus embarrassment. Mobile and desktop both in scope (mobile input size is specified).
- **Job:** "Pay for the items in my cart without redoing work, and recover in one step if my bank says no."
- **Stakes:** Financial and irreversible at the commit point; account required, so identity and session are also at stake. Recovery failure is the dominant risk, not the happy path.
- **Success metric:** Decline → successful retry without re-entering address or card metadata; checkout completion rate; decline-to-recovery rate; duplicate-order rate.
- **Cannot verify:** Contrast, focus rings, tap-target sizes, label persistence, `autocomplete`/`inputmode` tokens, markup semantics, keyboard order, real copy beyond the quoted strings, server behavior, whether card data is tokenized, true decline reasons, responsive layout above/below the stated 15px input size. Findings below are limited to what the spec states and are marked where a test is needed instead of a claim.

### Inventory (states before judgment)

```
Z5 Flow: Checkout
  Steps: Address (name, address, city, ZIP, country) → Payment (card number, expiry, CVC)
         → Review (summary, "Place order")
  Chrome: no step indicator, no in-flow Back, no persistent summary, no total on Payment
  States present: default ×3; declined (implemented as reload to Address + 4s toast)
  States missing: submitting/processing; success/confirmation; 3-D Secure challenge,
    redirect, and abandonment; decline subtypes (insufficient funds, do-not-honor,
    expired card, wrong CVC, blocked card); address validation failure; promo invalid;
    session expiry; offline; duplicate submission; saved-card selection; partial
    fulfilment; permission/account-gate states
  Transitions: forward only within the flow; Payment → Address on decline (destroys state);
    Payment → cart on browser Back (destroys state and promo)
```

## Verdict

The three-step shape and the Review gate are right: the sequence matches the job, the address form is unusually lean (five fields), and Review gives a genuine last look before an irreversible commit. What breaks is everything around failure. A decline — the single most consequential moment in a checkout — reloads the page to Address with every field empty, reports it through a four-second generic toast, and offers no reason, no charge status, and no alternate path. That is not an error state; it is a data shredder, and it converts a recoverable bank response into total loss of work at the exact moment trust is most fragile. Browser Back has the same character: it leaves the flow and silently clears the promo code, so the price can change without the user being told. The highest-leverage fix is structural: make checkout one persisted state machine whose decline renders in place on Payment with the draft intact. That single change removes the worst finding and makes the rest of the recovery work possible.

## Scorecard

Scored per `07-critique-and-verification` §12. Accessibility and error handling are gates.

| Dimension | 0–4 | Evidence |
|---|---|---|
| Hierarchy | 2 | Review has one clear primary; Payment has one button but no price anchor, so the action dominates an incomplete decision. No step chrome to rank progress. |
| Clarity | 1 | "Payment failed" names neither cause nor fix. No step names or counts. The amount being charged is absent at the moment of entry. |
| Consistency | 2 | Cannot verify tokens or components. Pattern-level inconsistency is visible: errors are inline-by-convention elsewhere in checkout forms, but here surface only as a transient global toast. |
| Efficiency | 1 | A decline costs all 8 address/payment values plus the card entry and the Review pass. Forced account adds a gate before any purchase. |
| Feedback & states | 1 | Default and a toast exist. No processing, no 3DS, no success, no duplicate-submit lock. "Place order" gives no acknowledgement at all. |
| Error handling | 1 | Decline destroys input, gives no cause, no charge status, no alternate method, and self-dismisses in 4s. Gate applies. |
| Accessibility | 1 | 15px mobile inputs trigger iOS zoom; a reload drops focus and announces nothing; the error is transient and likely unannounced; no progress cue for cognitive load. Gate applies. |
| Craft | 2 | Type size is off the 16px mobile floor; the toast timing is off the error-persistence rule; otherwise too little visual detail to judge. |

**Overall:** the two gates (error handling ≤1, accessibility ≤1) cap the flow at **2.0/4**. Do not average the profile; the happy path is adequate and the failure path is failing.

## Findings (severity-ordered)

### F1 — A declined card reloads to Address and erases the entire order · S1 · frequency 3 · confidence 3

- **Observation:** On decline the page reloads to step 1 with all fields empty. Address, card entry, and the Review pass are all discarded; the user restarts from zero.
- **Evidence:** Stated behavior: "the page reloads to the Address step with all fields empty." That is 5 address fields + 3 payment fields + the step-3 review, i.e. 100% of entered state, on every decline.
- **Principle:** `FLOW-04` preserve work across error/navigation/expiry; `FORM-08` preserve input; `INP-13` repopulate after failure; `FBK-05` error = what/why/fix + preserved input; WCAG 2.2 **3.3.7 Redundant entry**.
- **Impact:** Behavioral and cognitive. The user must re-type an address they just typed and a card they just typed, while already stressed about whether the charge went through. Many will abandon; some will retry in the cart and create a duplicate order attempt. This is the memory the flow will be judged by (peak–end).
- **Root cause:** State coverage plus architecture. Checkout state lives in the DOM of each step rather than in a draft object, and the decline path is implemented as navigation (`location.reload()` / redirect) instead of a state transition. The component contract has no "error, input preserved" state, so the only available implementation was a reset.
- **Fix:** Persist one checkout draft — `{step, address, promo, cardBrand, cardLast4, email}` — in `sessionStorage` and mirror it to a server-side order intent keyed to the cart. On mount, hydrate the step and all fields. On decline, stay on Payment and re-render in place; never navigate. Preserve address, promo, card brand/last4; **require CVC re-entry only** (never store CVV or full PAN — PCI DSS). Show the saved card as "Visa •••• 4242 — re-enter security code" with "Use a different card" adjacent. Restore focus to the decline alert heading and announce it; do not move focus to the top of the document.
- **Acceptance:** Decline a card → URL and step unchanged, address intact, card shown by brand/last4, only CVC empty, alert focused and announced. Reload the browser mid-Payment → same step, same values. Abandon and return within 24h (signed in) → cart and draft restored. No PAN or CVV present in storage, logs, or analytics.

### F2 — The only decline signal is a generic 4-second toast, bottom-right · S1 · frequency 3 · confidence 3

- **Observation:** "Payment failed" appears in a bottom-right toast and disappears after 4 seconds. It does not say whether the order was placed, why it failed, or what to do; there is no dismiss control and no persistent record.
- **Evidence:** 14 characters of copy; 4s duration, below the 8s toast ceiling and far below the "errors persist until dismissed" rule; one channel only; bottom-right on desktop, over the lower-right thumb area on mobile.
- **Principle:** `OVL-05` toasts are never the only channel for errors; `FBK-05` what/why/fix; `PERC-08` state changes must be perceptible and not rely on change alone; `COG-08` feedback proportional to stakes; `A11Y-11` announce dynamic updates; WCAG 3.3.1/3.3.3.
- **Impact:** A user looking at the card field misses the toast entirely (change blindness). A screen-reader user may never hear it if the live region is created with the message. With no charge status, the rational response is to check a banking app or retry — both bad. Trust drops at the exact peak–end moment.
- **Root cause:** Semantic + state coverage. One generic string stands in for a family of decline causes, and the delivery mechanism was chosen for low intrusion rather than for a financial failure.
- **Fix:** Persistent inline alert at the top of the Payment form, `role="alert"`, icon + title + one sentence + actions. Template: **"Your bank declined this card. You have not been charged."** Then the mapped cause — `insufficient_funds` → "There isn't enough available credit on this card."; `do_not_honor` → "Your bank blocked the payment. Call the number on your card, or use another card."; `expired_card` → "This card has expired. Update the expiry or use another card."; `incorrect_cvc` → "The security code doesn't match. Check the 3 digits on the back."; `3ds_abandoned` → "Verification wasn't completed. Try again to finish with your bank." Actions: **Try again** (CVC only), **Use a different card**, **Pay another way**, and a support link carrying a reference ID. Keep the toast only as a secondary, 8s, hover/focus-paused courtesy; never as the sole channel.
- **Acceptance:** Alert remains until dismissed or the charge succeeds; contains cause, charge status, and at least two recovery actions; announced assertively on appearance without stealing focus; readable at 320px without covering the CTA; every decline code maps to a distinct message; a 5-second look-away test still leaves the error discoverable.

### F3 — Browser Back exits checkout and silently clears the promo code · S1 · frequency 3 · confidence 3

- **Observation:** Back from Payment leaves the flow for the cart and clears the promo code. There is no in-flow Back, so the browser's back button is the only way to revisit Address.
- **Evidence:** Promo state is not part of any persisted draft; the transition is destructive in both directions — step lost and price changed.
- **Principle:** `NAV-04` back matches platform expectation; `FLOW-03` every step has an escape; `FLOW-09` survive interruption and resume; `COG-13` support resumption; `COG-03` show state rather than require recall.
- **Impact:** Users routinely back up to fix an address or re-check the cart. Doing so now costs the discount without notice — the total can rise and they may pay it, or abandon suspecting a bait-and-switch. Loss aversion makes an unexplained price change feel like deception even when it is a bug.
- **Root cause:** Interaction/state. No history entries are pushed per step, and promo lives in cart state that the exit tears down.
- **Fix:** Push a history entry per step and map Back to the previous step with values intact. Provide an explicit in-flow **Back** control next to the step title; put "Edit cart" as a separate, clearly labelled link that warns only if the cart edit invalidates the promo. Persist promo in the draft, show it on Review as a removable line item ("SAVE10 −$12.00"), and re-validate rather than delete it on return. If it has expired, keep it visible with a specific reason and the new total.
- **Acceptance:** Back from Payment lands on Address with all fields populated; forward returns to Payment with card metadata intact. Back from Review lands on Payment. Promo survives every in-flow transition and any refresh; Review shows the discount and the arithmetic; removing it updates the total immediately with no reload.

### F4 — Payment asks for a card without showing the amount · S2 · frequency 3 · confidence 3

- **Observation:** The order total is not shown on the Payment step. The user types a card number with no price, no tax, no shipping, and no line items visible.
- **Evidence:** Spec places the summary only on Review; Payment contains three inputs and a button.
- **Principle:** Checkout structure ("total always visible", form 55–60% + sticky summary 40–45%); `COG-03` recognition over recall; loss aversion — costs appearing late read as bait-and-switch; `FLOW-05` honest progress.
- **Impact:** The decision to pay is made blind. Even if Review later shows the total, the user has already committed attention and card data; late-arriving cost is the single largest cited cause of checkout abandonment (~40% of non-browsing abandonment per Baymard). It also makes the decline feel worse: the user cannot tell what was attempted.
- **Root cause:** Perceptual/structural — the summary was treated as a Review-only artifact rather than persistent context.
- **Fix:** Sticky order summary on Payment: line items collapsed to "3 items", subtotal, shipping, tax, discount, **Total** at 20–24px semibold, currency-formatted. On mobile, a one-line sticky total above the CTA that expands to the full summary. Repeat the total beside "Place order" on Review. Never introduce a new fee after Payment.
- **Acceptance:** Total visible without scrolling at 1440×900 and 390×844 on Payment and Review; identical value in all three places; changing shipping or promo updates it in <1s with no layout jump; no new charge appears after the Payment step.

### F5 — "Place order" has no loading state and stays clickable · S1 · frequency 2 · confidence 3

- **Observation:** Submitting gives no visual acknowledgement, and the button remains enabled and clickable while the request is in flight.
- **Evidence:** Stated: no loading state, stays clickable. No processing state exists anywhere in the flow.
- **Principle:** `BTN-06` loading locks width and prevents double submit; `FBK-01` acknowledge within 100ms; `MOTION-03` 100ms/1s/progress; `COG-09` prevent errors before validating them.
- **Impact:** Slow networks and 3DS redirects invite repeat clicks. Each click is another authorization attempt: duplicate orders, duplicate holds, and a support burden. The absence of any pressed/loading feedback also makes a normal 2-second response feel broken, which increases the retry rate.
- **Root cause:** Missing component state (`loading`) and no idempotency at the boundary.
- **Fix:** On submit: lock width, replace label with spinner + "Placing order…", set `disabled` and `aria-busy="true"`, keep focus on the button, and send an idempotency key per order intent. Block pointer and Enter re-submission at the handler, not just visually. If a 3DS redirect is required, show "Taking you to your bank…" before navigation and restore the state on return. On timeout >10s, show determinate progress or a "Still working — don't close this page" message.
- **Acceptance:** Ten rapid clicks/Enters produce exactly one authorization and one order. Button width does not change between idle and loading. State is announced (`aria-busy`); keyboard focus is retained; a 3DS return re-enters the correct state rather than restarting.

### F6 — No step indicator and no step names · S2 · frequency 3 · confidence 3

- **Observation:** Three steps exist but nothing says which one you are on, how many remain, or what they are. Step titles are absent from the description.
- **Evidence:** "There is no step indicator." Three sequential screens; on decline the user is returned to step 1 with no signal that this is the same attempt rather than a new one.
- **Principle:** `FLOW-05` progress with meaning; `COG-12` show progress toward a real goal; `NAV-02` always indicate current location; `SCR-01` where am I; WCAG cognitive guidance ("Step 2 of 4").
- **Impact:** The user cannot estimate effort or tell whether they advanced or restarted — especially after the reload, where "Address" is indistinguishable from a fresh checkout. Uncertainty at step 2 is where abandonment concentrates.
- **Root cause:** Missing persistent flow chrome; each step rendered as an isolated page.
- **Fix:** Persistent stepper: **Address · Payment · Review**, current step labelled and emphasized by weight plus a filled marker (not hue alone), completed steps with a check and a clickable return that preserves values, future steps inert. Add "Step 2 of 3 — Payment" as the visible title. On mobile, a compact "2 of 3 · Payment" sticky under the header. Do not animate a fake progress bar.
- **Acceptance:** At every step a first-time user can state the current step and how many remain in ≤2s. Completed steps are keyboard-reachable and return with values intact. The stepper survives refresh and decline. Grayscale test still distinguishes current/completed/upcoming.

### F7 — Account is mandatory; guest checkout is absent · S2 · frequency 3 · confidence 3

- **Observation:** There is no guest path. An account is required before purchase.
- **Evidence:** Stated directly. Baymard attributes ~18% of abandonment to forced account creation; guest checkout is the recommended default and should be the most prominent option, not a link.
- **Principle:** `FLOW-02` one decision per step, defer optional setup; `BEH-08` ask for commitment after value; `COG-06` absorb complexity; `FLOW-01` minimize time to first value.
- **Impact:** A first-time buyer must create credentials before receiving anything. Password rules, verification email, and a new password to remember are all introduced at the highest-anxiety moment. Some users have no account and no intention of returning; others cannot recall a password and now face a recovery detour mid-purchase.
- **Root cause:** Business-model requirement encoded as a hard gate rather than a post-purchase upsell.
- **Fix:** Default to **Continue as guest** (email + address only); offer **Sign in** for returning users with a visible, equally weighted secondary action. Create the account after the order confirms, with the email pre-filled and a single "Save my details for next time" checkbox (unchecked). Never hide guest as a text link, and never require a password before payment.
- **Acceptance:** A new user completes a purchase with no account in ≤8 fields. Sign-in is visible on step 1 without scrolling. Post-purchase account creation needs one field and one confirmation. Declining account creation still yields a confirmation and receipt.

### F8 — Mobile inputs use 15px, below the iOS zoom threshold and the mobile body floor · S2 · frequency 3 · confidence 3

- **Observation:** Inputs are 15px on mobile.
- **Evidence:** 15px is 1px under the 16px threshold at which iOS Safari zooms the viewport on focus, and under the 16px mobile body default.
- **Principle:** `INP-12` mobile inputs ≥16px to prevent zoom; `TYPE-01` body ≥16px mobile; WCAG 1.4.4/1.4.10 (zoom and reflow).
- **Impact:** Focusing the card field zooms the page on iPhone, shifting the layout, hiding context, and forcing a pinch-out before the next field — during a 16-digit entry with a CVC. Smaller text also raises transcription errors for low-vision users.
- **Root cause:** Token drift — a 15px value hard-coded for inputs instead of the 16px mobile input token.
- **Fix:** Set inputs and selects to `font-size: max(16px, 1rem)` at mobile widths; verify no `maximum-scale=1` or `user-scalable=no` in the viewport meta; keep the visual density change deliberate (16px/1.5 line-height, 44–48px control height). Add a lint rule against input font sizes below 16px in coarse-pointer media queries.
- **Acceptance:** At 390×844, focusing each field produces no visual-viewport scale change. Text remains 16px at 200% text size without clipping. Targets measure ≥44×44. No horizontal scroll at 320px.

### F9 — The flow defines only default and one broken error state · S2 · frequency 2 · confidence 3

- **Observation:** Processing, success, 3DS, session expiry, offline, address-invalid, saved-card, and partial-fulfilment states are unspecified. Success is not described at all; the flow ends at the button.
- **Evidence:** Inventory above: two states present, twelve absent for a flow whose job is money.
- **Principle:** `SCR-06` design all six states; `CRAFT-07` complete state inventory; `FLOW-06` design the ending; `FBK-11` never lose work on timeout.
- **Impact:** Each missing state becomes an improvised failure in production, and the improvisation defaults to the pattern already present — a reload and a toast. The ending is the peak–end memory; with no confirmation design, users cannot tell whether the order exists.
- **Root cause:** Happy-path specification; no state matrix owned by the flow.
- **Fix:** Specify and build: `submitting` (F5), `3ds_challenge` (interstitial + return), `3ds_abandoned` (resume at Payment, explain), `declined_*` (F2 mapping), `address_invalid` (inline per field + summary), `session_expired` (re-auth in place, draft preserved 24h), `offline` (queued retry, persistent banner), `success` (order number, items, total, delivery estimate, receipt link, next step), `partial` (order placed, confirmation email delayed — say so), `duplicate_blocked`. Add a saved-card selector with brand/last4 and a default.
- **Acceptance:** State matrix reviewed with design + engineering; every state reachable in a test harness; session expiry preserves the draft and returns to the same step; success page states order number, total, and delivery estimate and is reachable by refresh; offline retry never double-charges.

## Recompose check

- **Squint:** Structurally there is one field group and one button per step, so the action read is clean. But on Payment the loudest element is "Place order" with no price beside it — the hierarchy argues "commit" before the user has the information to decide. Review is the strongest screen: one summary, one action.
- **Grayscale:** Not verifiable from a spec. The stepper fix must not rely on hue; status must be icon + text. Test after build: current/completed/upcoming steps and the decline alert must all survive desaturation.
- **Five questions (≤2s):**
  - *Where am I?* Fail. No indicator, no step title; after a decline, Address looks like a fresh start.
  - *What can I do?* Pass — each step has one obvious action.
  - *What matters most?* Fail on Payment — the amount is missing.
  - *What happens if I act?* Fail — no loading state, no charge status, no success design.
  - *How do I get back / undo?* Fail — Back exits the flow and clears the promo; there is no in-flow return.
- **Walk the path:** Interrupt it (background the tab) → state persistence unspecified, likely lost. Introduce an error (decline) → total loss plus an unreadable toast. Return later → no draft, no resume. Repeat 20× → no saved address, no saved card, no guest path, so every purchase is a cold start. The flow is only as good as its worst recovery path, and its worst path is the one users remember.
- **Seam checks:** *Necessity* — three steps each earn their place; Review is justified by the irreversible commit. *Containment* — no shared shell, so the stepper and summary must become the continuity layer. *Dominance* — one CTA per step, correct. *Continuity* — broken at every backward and failure transition. *Resilience* — the core failure. *Accessibility* — zoom, focus loss, unannounced error.

## What to keep

- **Three steps, in this order.** Address → Payment → Review matches the mental model and keeps each step to one job (`FORM-02`). Do not collapse Review into Payment; the last look is worth a step when money is irreversible (`FORM-09`).
- **The lean address form.** Five fields is close to the 7–8 field ideal and well below the ~12-field average. Resist adding phone, company, or "confirm email."
- **One primary action per screen, labelled with the outcome.** "Place order" is the right verb (`BTN-02`); do not rename it to "Submit" or "Continue."
- **Review as a distinct gate.** It is the correct place for the full summary, and it will become the natural home for the persisted promo line and the edit links.
- **The decision to surface errors at all.** The toast proves the team knows failure must be communicated; the fix is channel and persistence, not adding a new concept.

## Residual risk

- **Unverified visually:** contrast, focus visibility, target size, label persistence, spacing, and responsive behavior above 320px. Run axe plus a manual keyboard and VoiceOver/NVDA pass before claiming AA.
- **PCI scope:** confirm card data is tokenized client-side and that no PAN/CVC reaches logs or analytics. The "preserve card" fix must preserve brand/last4 only; storing CVV is prohibited and would be a worse defect than the one being fixed.
- **Backend decline codes:** the message mapping depends on the processor exposing reason codes. If it returns only `declined`, the copy must fall back to a cause-neutral but actionable message and a support path — do not invent specificity.
- **Analytics:** there is no stated instrumentation. Without `checkout_step_viewed`, `payment_submitted`, `payment_declined` (with reason), `payment_succeeded`, and `checkout_abandoned`, the decline loop's true frequency is an estimate. Instrument before measuring the fix.
- **Do not change yet:** the three-step structure and the Review gate. They are the parts that work; changing them while fixing recovery would confound the diagnosis.
- **Test plan:** moderated task on mobile — decline once with `insufficient_funds`, once with `incorrect_cvc`, then recover with a second card. Measure time-to-recovery, re-entry count, and whether the user can state the total and whether they were charged.
