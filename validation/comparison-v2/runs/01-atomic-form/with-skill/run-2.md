# UX Audit — Signup screen (desktop and mobile)

## Context & assumptions

- **Artifact:** written spec, not a build. No DOM, screenshot, or live URL; focus, hover, loading, screen-reader output, autofill, and responsive behavior are unverified.
- **User/job:** first-time visitor creating an account with an email and password; low patience, often mobile. Failure means abandonment, not data loss.
- **Assumed:** white `#FFFFFF` card on a light-gray page; indigo is the only accent; "Sign in" is a link; inputs are native elements.
- **Success metric:** completion rate, time to complete, and error-recovery rate.

**Inventory (Z4).** Regions: logo | heading | form (email, password) | submit | sign-in link. States present: default, disabled submit, invalid-email (red borders on both). Missing: focus-visible, hover, submitting, success, server error, per-field error, password-rule error, show-password.

## Verdict

The frame is right: one job, one column, one filled primary action, a familiar centered card, a visible route to sign in. What is missing is the layer that says what to type and what went wrong. As specified, a user who mistypes an email sees two red rectangles and no words; a filled or autofilled form no longer says which field is which. Fix the label and error layer before anything visual; contrast, disabled logic, and control heights come after.

## Scorecard

| Dimension | 0–4 | Evidence |
|---|---|---|
| Hierarchy | 3 | One H1, one filled CTA, one column. |
| Clarity | 1 | Placeholders are the only labels; password rules absent. |
| Consistency | 2 | 6px radius, but 28px inputs against a 32px button. |
| Efficiency | 3 | Two fields, one submit, no redundant steps. |
| Feedback & states | 1 | Default, disabled, invalid only; no focus, loading, success. |
| Error handling | 0 | Red border only, both fields, no text. |
| Accessibility | 1 | 1.36:1 boundaries, placeholder labels, color-only error. |
| Craft | 2 | Coherent radius; controls sized like dense product UI. |

## Findings (severity-ordered)

### F1 — Placeholders are the only labels · S1 · freq 3 · conf 3
**Observation:** Each field's sole label sits inside the control as "Email" and "Password".
**Evidence:** 14px placeholder; no external label in the spec; nothing remains after typing; no programmatic `<label>` specified.
**Principle:** INP-01, FORM-12, TYPE-09, A11Y-06; WCAG 3.3.2.
**Impact:** Recognition becomes recall. A filled or autofilled form no longer identifies its fields, and voice control has no stable visible label to speak. This is the root semantic defect and recurs in every state.
**Root cause:** The placeholder is doing the label's job.
**Fix:** Persistent 13px/500 label above each field, 6–8px gap, `for`/`id` association; placeholder becomes an example ("you@company.com") or goes; add `autocomplete="email"` and `"new-password"`.
**Acceptance:** Labels stay visible with both fields filled; VoiceOver says "Email, edit text" before the value; clicking the label focuses the input.

### F2 — The error state says nothing and blames both fields · S1 · freq 3 · conf 3
**Observation:** An invalid email on submit paints both inputs with a 1px red border. No message appears anywhere.
**Evidence:** Two red borders; password is not invalid but is marked; no text, icon, `aria-invalid`, `aria-describedby`, or live region.
**Principle:** FBK-05, INP-04, FORM-07, A11Y-10/11; WCAG 3.3.1, 3.3.3.
**Impact:** The user knows something failed but not what, where, or how to fix it. Color-blind and screen-reader users get no signal; sighted users are sent to the wrong field.
**Root cause:** Error encoded as color, at form level, with no content.
**Fix:** Mark only the invalid field: red border + 14px icon + 13px message ("Enter a valid email address, e.g. name@example.com"), `aria-invalid="true"`, `aria-describedby`, `role="alert"`. Validate on blur, clear on input, focus the first invalid field on submit.
**Acceptance:** Greyscale still identifies the failing field; the message is announced within 1s without focus moving; password stays unmarked for an email error.

### F3 — The field boundary is 1.36:1 against the card · S2 · freq 3 · conf 3
**Observation:** Inputs are defined only by a 1px `#dddddd` border on a white card.
**Evidence:** `#dddddd` on `#ffffff` = **1.36:1** (calculated); WCAG 1.4.11 requires 3:1 for UI boundaries.
**Principle:** A11Y-01, INP-11, COLOR-04, GEST-09.
**Impact:** For low-vision users, in glare, or on a dim screen the fields read as blank card. The hairline is the only affordance saying "type here".
**Root cause:** A decorative gray used for a functional boundary.
**Fix:** Resting border ≥3:1 (`#767676` = 4.54:1 on white) or a mid-gray border plus a `#f7f7f7` fill; keep it in error and focus states.
**Acceptance:** Contrast ≥3:1; field visible at 200% zoom and in forced-colors mode.

### F4 — Disabled submit with no reason and a false completion signal · S2 · freq 3 · conf 3
**Observation:** The button is disabled at 50% opacity until both fields are non-empty; nothing says why, and a single space satisfies the gate.
**Evidence:** 32px indigo button, `opacity: 0.5`, no helper text; disabled controls leave the tab order.
**Principle:** BTN-05, FBK-12, COLOR-09, COG-09.
**Impact:** Keyboard users tab past the button with no explanation. "Non-empty" says ready while the email may be invalid, so the first feedback is a failure. Whole-button opacity also composites the label toward the page — with white text on indigo, the disabled label can fall far below 3:1 (measure; the indigo hex is unstated).
**Root cause:** Disabled used as validation instead of an enabled submit with real validation.
**Fix:** Keep submit enabled and validate on submit, or keep it disabled with persistent helper text plus `aria-disabled` and a reason; gate on validity, never `length > 0`; keep the disabled label ≥3:1; add a loading state that locks width and sets `aria-busy`.
**Acceptance:** A keyboard user reaches submit with both fields empty and gets specific errors; no state looks ready but is not; the disabled label measures ≥3:1.

### F5 — Controls are sized for dense UI and break on mobile · S2 · freq 3 · conf 3
**Observation:** Inputs 28px, button 32px, text 14px, on desktop and mobile.
**Evidence:** 28px is the compact desktop tier; form defaults are 40px, mobile input text 16px. 14px mobile input triggers iOS zoom; a 32px button is below 44px touch.
**Principle:** TYPE-01, INP-12, BTN-04, A11Y-02, SPACE-03.
**Impact:** On a phone the page zooms on focus, the keyboard crowds the field, and the primary action is a small target.
**Root cause:** One density token applied to every context.
**Fix:** 40px inputs and a 44–48px button on desktop; 48px controls and 16px text on mobile; 12px padding; 16–24px between fields. If 480px is fixed, make the card fluid below 480px with 16–24px gutters.
**Acceptance:** iOS does not zoom on focus; controls ≥44px on coarse pointers; no horizontal scroll at 320px.

### F6 — Password rules are invisible until failure · S2 · freq 2 · conf 2
**Observation:** No requirements, strength hint, or confirmation field is shown; it is unspecified whether the password is validated.
**Evidence:** Only "Password" is listed; email is the only field described as validated.
**Principle:** INP-02, COG-09, FORM-06; WCAG 3.3.2/3.3.3.
**Impact:** Users submit and — with no error text — cannot tell whether password or email failed.
**Root cause:** Constraints live in code, not in the interface.
**Fix:** Show the rule before typing ("At least 8 characters"); validate on blur; if a confirm field is added, validate the match inline.
**Acceptance:** Validity is predictable before submit; a rejection names the unmet rule.

### F7 — No show-password control · S3 · freq 2 · conf 3
**Observation:** The password is masked with no reveal toggle and no confirm field.
**Evidence:** Both omitted from the spec.
**Principle:** COG-03, INP-06; accessible-authentication guidance (allow verification without retyping).
**Impact:** Typo risk rises on mobile; users cannot verify before committing.
**Root cause:** Missing affordance.
**Fix:** 24px eye button at the trailing edge, `aria-label="Show password"` / `"Hide password"`, `aria-pressed`, 44px hit area; preserve focus and caret.
**Acceptance:** Works by keyboard and touch; announces state; does not move the caret.

## Recompose check

- **Squint:** One title, two fields, one action — until the button drops to 50% and the page reads as "nothing to do."
- **Grayscale:** The error disappears, the disabled label may vanish, and the field boundaries are already faint. All three fail without color.
- **Five questions:** Signup is clear; the action is dim; what happens on submit is unstated (no loading or success); the sign-in escape works.
- **Walk the path:** Mistype, submit, get two red borders and no words. Correct it, submit, get no loading or success. The worst recovery path decides whether the user returns.

## What to keep

Single column, one screen, one primary action (SCR-09). Logo + H1 establishes identity; the sign-in link is the right escape below the card. 480px sits inside the form cap and near auth norms; 6px radius is coherent. A full-width submit is the right shape — it needs height and states, not a redesign. Email + password is the right minimal field set; deferring name and company is correct.

## Residual risk

- **Verify (conf 1):** focus rings, hover, loading, success, autofill, announcement. Tests: Tab through every control; submit invalid with VoiceOver; simulate deuteranopia; 320px and 400% zoom.
- **Unstated colors:** page gray, indigo, and placeholder gray prevent computing page/card separation, button label contrast, and placeholder contrast. Measure all three.
- **Product scope:** SSO is absent; if Google/Apple sign-in exists, it belongs above email. Product decision, not a spec defect.
- **Do not change:** the card, H1, sign-in escape, or two-field scope. The problem is the feedback layer, not the frame.
