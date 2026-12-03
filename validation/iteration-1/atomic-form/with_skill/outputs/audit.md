# UX Audit — Signup: "Create your account" (desktop + mobile)

## Context & assumptions

**Artifact:** static screenshot description, desktop and mobile. No DOM, no interaction, no live URL.

**Mode:** diagnose / critique. **Zoom:** Z4 screen, with findings rooted at Z1–Z2 (field, button) and resolved at Z4. **Domains:** visual, interaction, content, state, accessibility.

**User:** first-time visitor with signup intent. Low patience, low commitment; frequently on a password manager; a meaningful share on mobile, one-handed.

**Job:** create an account with an email and a password. That is the whole job; anything else on this screen is overhead.

**Stakes:** moderate. Abandonment is reversible (they can come back), but a failed recovery costs the account, and credential handling is a trust surface. Errors here read as "this product is careless."

**Constraints:** brand unknown; indigo accent, light-gray canvas, 480px white card, 6px control radius. Assumed WCAG 2.2 AA target.

**Success metric:** signup completion rate; first-attempt success rate; error-recovery rate; screen-reader task completion.

**What cannot be verified from a screenshot:** focus ring, hover/active states, tab order, whether labels exist in the DOM, autocomplete tokens, loading/success/locked states, server-side error copy, real contrast of placeholder and red, 320px reflow, password-manager and paste behavior. Every claim below is limited to what is described; where I infer, I say so.

---

## Verdict

The bones are right: two fields, one column, one plain-language H1, a visible route back to sign-in, no confirm-password field, and no dark patterns. But the form is missing the three things a user needs to finish the job — a label that survives typing, an error that says what to fix, and a reason the button is unavailable — and its error state actively misattributes the fault by reddening the password when the email is wrong. These are not polish; they are the task. **Do not ship.** The single highest-leverage fix is structural: give the field component a persistent external label and an inline message slot, then derive error and enabled state from per-field validity. That one change resolves both S1 findings and most of the disabled-button problem at once.

---

## Scorecard

| Dimension | 0–4 | Evidence |
|---|---|---|
| Hierarchy | 3 | One H1, one column, one full-width CTA. But the visual peak is a 50%-opacity disabled button — the composition's loudest mark is an unavailable action. |
| Clarity | 1 | Labels vanish on input; the CTA's precondition is unexplained; password rules are absent; the error names no field and no fix. |
| Consistency | 2 | One accent hue and a 6px control radius; only two fields, so little to contradict. Button radius and label are unspecified, so coherence is unproven. |
| Efficiency | 2 | Two fields is the right minimum, but the wrong disabled gate and missing rules force rework loops that a 2-field form should never have. |
| Feedback & states | 1 | Default, disabled, and a red-border error only. No loading, success, locked, or offline state; the error gives no text feedback. |
| Error handling | 0 | 1px red border on both fields, no message, no icon, no focus move, no cause, no fix. Recovery is guesswork. |
| Accessibility | 1 | Placeholder-only labels (3.3.2/1.3.1), color-only error (1.4.1), 1.36:1 field borders (1.4.11), 14px inputs on mobile, 28px targets. Gate applies. |
| Craft | 2 | 28px controls and 1px #ddd borders read as dense admin UI inside a generous 480px card; states are underspecified. Type and radius are otherwise disciplined. |

Accessibility ≤1 caps the composite at 2.0/4 under the skill's gate. Report the profile, not a single number.

---

## Findings (severity-ordered)

### F1 — Placeholder is the only label; field identity disappears the moment you type · S1 · frequency 4 · confidence 2

- **Observation:** Both fields use "Email" and "Password" as placeholder text and nothing else. There is no label above, beside, or below either field. Once a value is entered, the only visible identifier is gone. Whether a programmatic label exists cannot be confirmed, but placeholder-only fields typically ship without one.
- **Evidence:** 2 of 2 fields; 14px placeholder inside a 28px control; zero visible label elements; placeholder text must itself meet 4.5:1 and its value is unmeasurable here.
- **Principle:** `INP-01` / `TYPE-09` / `FORM-12` / `A11Y-06` — labels persist, placeholders are hints. WCAG 3.3.2 (Labels or Instructions), 1.3.1 (Info and Relationships), 4.1.2 (Name, Role, Value).
- **Impact:** Cognitive — a user checking autofilled data, or returning to a half-filled form, must remember which field is which. Accessibility — a screen reader announces "edit text, blank" when no label is associated; a placeholder is not a durable accessible name. This blocks the core task for AT users.
- **Root cause:** Semantic. The field component has no label slot, so the placeholder is doing a job it cannot hold.
- **Fix:** Add a persistent 12–13px medium external label above each field with a 6–8px gap. Move "Email" and "Password" into those labels; use the placeholder for an example only ("you@company.com") or remove it. Wire `<label for>`, `autocomplete="email"`, `autocomplete="new-password"`. Keep input text at 16px on mobile.
- **Acceptance:** With both fields filled, both labels remain visible. VoiceOver/NVDA announces "Email, edit text" and "Password, secure text field." Labels survive 200% text zoom and 320px width. axe/Lighthouse reports no missing form labels. An autofilled form is still legible field by field.

### F2 — Error is a color-only red border on both fields, with no message · S1 · frequency 2 · confidence 2

- **Observation:** Submitting an invalid email turns both input borders red, 1px. There is no error text, no icon, no stated focus move, and no explanation of what "invalid" means. The password field is flagged even though the password is not the failing value.
- **Evidence:** 2 of 2 fields red for 1 invalid field; 0 error strings; 1px border as the only signal; hue as the only channel.
- **Principle:** `FBK-06` / `INP-04` / `FORM-07` — an error states what happened, why, how to fix it, adjacent to the cause. `A11Y-10` / `COLOR-03` — never color-only. WCAG 3.3.1, 3.3.3, 1.4.1, 4.1.3.
- **Impact:** Behavioral — the user cannot tell which field failed, so the false red on Password sends them to edit a correct value; the second failed submit is the common path, not an edge case. Cognitive — no recovery route. Accessibility — a red border is invisible under CVD, in grayscale, and silent to a screen reader.
- **Root cause:** State coverage plus semantics. One form-level error is painted onto every input, and the component has no error-message slot or per-field error mapping.
- **Fix:** Map errors per field. Email failure: 1px red border + 16px error icon + 12–13px message directly below — "Enter an email in the format name@example.com." Keep Password's border neutral. Set `aria-invalid="true"` and `aria-describedby` to the message, move focus to the first invalid field on submit, and announce via `role="alert"` or an existing live region. Preserve both values.
- **Acceptance:** Entering "jane@" and submitting marks only Email, shows a specific sentence, moves focus to Email, announces the message, leaves Password visually neutral, and preserves both values. A grayscale screenshot still identifies the failing field. Message text measures ≥4.5:1.

### F3 — Submit is disabled on "non-empty," not valid, and never says why · S2 · frequency 4 · confidence 2

- **Observation:** The button sits at 50% opacity until both fields contain any character. No helper text explains the condition. The gate accepts "x" and "x" as ready, then fails on submit; and it removes the primary action from the tab order in many implementations.
- **Evidence:** 32px full-width button; `opacity: 0.5` disabled state; 0 explanatory strings; enablement derived from length > 0, not validity; white label on 50% indigo over white ≈2.3:1 (assuming a typical indigo — measure the actual token).
- **Principle:** `BTN-05` / `FBK-12` — disabled is not validation and must explain why. `COG-09` — prevent errors before validating them. `COLOR-09` — disabled states stay legible (≥3:1 label).
- **Impact:** Behavioral — two different dead ends: a user who has typed one character sees an enabled CTA and believes the input is acceptable; a user who has typed nothing sees an inert control with no instruction. Keyboard users may never reach the primary action while it is disabled.
- **Root cause:** Interaction. Disabled is being used as the validation mechanism, and it is keyed to presence rather than validity.
- **Fix:** Keep the button enabled. Validate email format on blur after first entry and password on submit; show inline messages (F2). Put requirements under the fields before typing (F5). If the team insists on a disabled state, pair it with visible helper text and derive it from validity — but enabled plus inline validation is the better default and matches the rest of this repair. While a request is in flight, disable with a spinner and `aria-busy` (F7).
- **Acceptance:** Tab reaches the button with both fields empty; pressing it produces field-level messages and focuses the first invalid field; no state is derived from "non-empty" alone; a disabled label, if kept, measures ≥3:1 and is paired with a visible reason.

### F4 — Mobile controls are desktop-compact: 28px inputs, 32px button, 14px text · S2 · frequency 4 · confidence 3

- **Observation:** Both breakpoints use 28px inputs and a 32px button, with 14px text. At a 1.5 line-height that leaves roughly 3.5px of vertical padding per side — cramped even for pointer use.
- **Evidence:** 28px vs the 44px touch minimum (WCAG 2.5.8 passes at 24, but 44 is the touch requirement); 32px button vs 44; 14px input text vs the 16px iOS zoom threshold; control height sits in the "compact dense product" band, not the 40px standalone-form band.
- **Principle:** `A11Y-02` / `BTN-04` / `INP-12` — 44×44 touch targets, 16px mobile inputs. Reference ladder: 36–40px for forms, 44–48px touch.
- **Impact:** Motor — undersized targets raise mis-taps for thumbs and for users with tremor. Perceptual — iOS zooms the viewport on focus at 14px, shifting the layout under the user's thumb. Semantic — 28px controls signal internal admin tool, not a considered consumer signup.
- **Root cause:** System consistency. A desktop density token is applied unchanged to a touch context.
- **Fix:** 44–48px inputs and CTA on touch; 16px input text on mobile (14px may remain on pointer-first desktop); 12px horizontal padding; keep the 6px radius family. Make the card's inner column fluid so the form is 100% minus 24px gutters at 320px.
- **Acceptance:** At 375px and 320px, inputs and button measure ≥44px high; focusing a field does not zoom the viewport on iOS; no horizontal scroll at 320px or 400% zoom; text remains 16px after focus.

### F5 — No password rules before typing, and no show-password control · S2 · frequency 3 · confidence 2

- **Observation:** Nothing states the password policy, no strength or validity feedback exists, and there is no visibility toggle. Combined with F2, the user can only discover the rules by failing, and the failure says nothing.
- **Evidence:** 0 rule strings; 0 toggle affordances; 1 masked field; policy presumably enforced server-side.
- **Principle:** `INP-02` — show format and constraints before the user types. Auth guidance: rules before typing, 8–12 character minimum with a breach check. `COG-09` — error prevention beats error messages.
- **Impact:** Behavioral — trial-and-error on a masked field; each silent rejection is an abandonment opportunity on a screen with no commitment yet. Motor/cognitive — no visibility toggle increases transcription errors, worst on mobile keyboards.
- **Root cause:** Content. The requirements live in validation code, not in the interface.
- **Fix:** Add a persistent helper line under Password, visible at rest: "At least 8 characters. Use a phrase you don't reuse elsewhere." Add a 32–44px show/hide control inside the field with `aria-label` and `aria-pressed`. Allow paste and password managers. Keep the single password field — do not add confirm-password.
- **Acceptance:** Requirements are visible before typing and at 200% zoom; the toggle works by keyboard, announces its state, and does not submit the form; paste is accepted; helper text persists after an error.

### F6 — 1px #dddddd field borders measure 1.36:1 against the white card · S2 · frequency 4 · confidence 3

- **Observation:** Field boundaries are a single 1px #dddddd border on #ffffff.
- **Evidence:** #dddddd on #ffffff = **1.36:1**; WCAG 1.4.11 requires 3:1 for control boundaries; under squint or grayscale the border disappears and the form reads as two lines of gray placeholder text.
- **Principle:** `A11Y-01` / `INP-11` / `GEST-09` / `COLOR-04` — inputs need a visible boundary at ≥3:1.
- **Impact:** Perceptual — low-vision users and anyone in glare cannot locate the fields. Accessibility — an independent non-text contrast failure that survives even after F1 is fixed.
- **Root cause:** Token choice. A neutral picked for quietness sits below the legibility floor.
- **Fix:** Set the rest border to #767676 (4.54:1 on white). Focus adds an accent border plus a 2px ring with 2px offset at ≥3:1. Keep 1px at rest — the ratio is the problem, not the weight.
- **Acceptance:** Border measures ≥3:1 against the card in light and dark themes; focus ring is visible on every field at ≥3:1 and not clipped by overflow; a grayscale screenshot still shows field boundaries.

### F7 — The state inventory stops at the happy path · S3 · frequency 3 · confidence 1

- **Observation:** The artifact defines default, disabled, and a red-border error. Hover, focus-visible, active, loading, success, rate-limited, unverified-email, and offline are unspecified.
- **Evidence:** 3 of the 12 component states; 1 of the 6 screen states (default) plus a partial error.
- **Principle:** `CRAFT-07` / `SCR-06` / `BTN-10` — every component and screen has a complete state contract.
- **Impact:** Interaction — a slow submit has no pending state, inviting double submission and duplicate accounts; a rate-limited or unverified user lands on an undefined screen with no next step.
- **Root cause:** State coverage. No state contract exists for the form or the button.
- **Fix:** Specify: hover, focus-visible, active, loading (spinner, width locked, `aria-busy`, submit blocked), success (specific confirmation + next step), server error (form-level alert that preserves input), rate-limited ("Too many attempts — try again in 60s"), unverified email, offline. Disable only while a request is in flight.
- **Acceptance:** Each state has a designed visual and, where dynamic, an announcement; double-click creates one account; a server failure preserves both values and offers retry; throttled-network and offline tests pass.

---

## Recompose check

**Squint (6–8px blur):** One title, two field rows, one bar. The strongest mark is the 50%-opacity button — the composition peaks on an unavailable control. F3 removes the dead peak and lets the enabled CTA become the single dominant action it should be.

**Grayscale:** #dddddd borders disappear. The red error disappears entirely, taking the only failure signal with it. The disabled indigo becomes a gray bar indistinguishable from a secondary control. Structure and status both fail without hue.

**Five questions in ≤2s:** *Where am I?* Yes — logo + "Create your account." *What can I do?* Type two values, but the CTA does not say what unlocks it. *What matters most?* After an error, unknown — both fields are flagged. *What happens if I act?* No. *How do I get back?* Yes — "Already have an account? Sign in."

**Walk the path:** Type email with a typo → fill password → CTA enables (false readiness) → submit → both borders red, no text, focus stays put → user edits the password, which was never wrong → resubmit → both red again → abandon. The failure occurs on the *second* attempt, which is the common recovery path, not a rare edge.

**Zoom/reflow:** 480px card must collapse to fluid at 320px — unverified. 14px inputs will zoom the iOS viewport on focus. 400% zoom at 1280px is untested.

---

## What to keep

- **Two fields, single column.** The minimum viable signup; do not add name, company, or confirm-password.
- **480px centered card on a light-gray canvas.** Clear figure-ground, auth-appropriate focus, no competing chrome.
- **"Create your account" as the H1.** Plain, specific, verb-led; better than "Sign up" or "Welcome."
- **One accent hue and a 6px control radius.** Disciplined; the problem is application, not palette breadth.
- **Full-width CTA at the bottom of the form.** Correct position and weight for the platform.
- **"Already have an account? Sign in."** A real escape hatch; keep it and make sure it is a link, not a button.
- **No confirm-password field, no fake urgency, no social-login clutter, no pre-checked consent.** These are actively good choices.
- **Submit-time validation is the right moment** for a two-field form. Keep the timing; add the message.

---

## Residual risk

- **Unverified by artifact:** focus ring, hover, keyboard order, accessible names in the DOM, `autocomplete` tokens, real placeholder and error-red contrast, loading/success/locked states, server-side error copy, rate limiting, 320px reflow, password-manager and paste support. Each is a test, not a finding.
- **Button label is unspecified.** It must name the outcome ("Create account"), not "Submit" (`BTN-02`). Confirm it matches the H1.
- **Screen-reader test:** submit an invalid email with VoiceOver or NVDA on. Does it announce the field name, the invalid state, and the message — or only "edit text"?
- **Keyboard test:** Tab from the logo through both fields to the CTA; confirm every stop has a visible ring, the CTA is reachable while empty, and focus lands on Email after a failed submit.
- **Mobile test:** 320px and 375px, keyboard open on each field; confirm no zoom, no covered CTA, no horizontal scroll.
- **Product question, not a defect:** there is no SSO or magic-link path. For a B2B or domain-identifiable audience this is a conversion cost; for a consumer product email + password is legitimate. Decide deliberately rather than by default.
- **Copy risk:** keep signup error messages enumeration-safe — be specific about the fix, generic about whether an account already exists (OWASP). Do not let F2's specificity turn into "this email is already registered" on a public signup.
- **Token risk:** confirm the actual indigo, red, and placeholder grays against their real surfaces before signing off F3 and F6; the ratios above are computed from the described values and one stated assumption.
