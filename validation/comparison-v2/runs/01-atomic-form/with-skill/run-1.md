# UX Audit — Signup (desktop + mobile)

## Context & assumptions
- **Artifact:** written spec of a signup screen; no live URL or screenshot. Centered 480px card on a 1200px light-gray page; two fields (Email, Password); disabled submit; one exit link.
- **User & job:** new visitor creating an account, likely once, on desktop or phone. Stakes are moderate: wrong input is recoverable, but a blocked signup loses the user entirely.
- **Success metric:** first-attempt completion rate; time-to-submit; error recovery rate.
- **Not verifiable:** focus/hover/active styling, screen-reader output, autofill, loading, success, 320px reflow, actual button label, and every color except `#dddddd`. Items marked *Verify* are hypotheses, not confirmed defects.

## Verdict
The shell is right: one job, one column, one heading, one action, a familiar centered-card auth pattern. What is missing is the form's contract with the user. Neither field has a persistent label, the error state marks both fields in red and says nothing, and the submit button is disabled with no explanation. Those three defects share one root cause — the design has no slots for label, help, and error text — and one fix resolves them: rebuild the field as label + input + help/error line. Until then, a first-time user is guessing what went wrong and a screen-reader user is guessing which field they are in.

## Scorecard
| Dimension | 0–4 | Evidence |
|---|---|---|
| Hierarchy | 3 | One H1, one filled button, one card; disabled at 0.5 opacity weakens the only action |
| Clarity | 1 | No visible labels; no password rules; no error copy; button purpose unstated |
| Consistency | 2 | One accent, one radius family (6px); 28/32px controls read as a compact scale, not a designed one |
| Efficiency | 3 | Two fields, no confirmation field, no needless steps |
| Feedback & states | 1 | Only default, disabled, and a color-only error are defined |
| Error handling | 1 | Failure signaled but not identified, explained, or recoverable from copy |
| Accessibility | 1 | Placeholder-only labels, 1.36:1 borders, color-only errors, undersized mobile targets |
| Craft | 2 | Clean card and spacing; 28px inputs are cramped for a marketing/auth form |

## Findings (severity-ordered)

### F1 — Placeholders are the only labels · S1 · frequency 3 · confidence 3
- **Observation:** "Email" and "Password" exist only as placeholder text; no external label is specified.
- **Evidence:** Both fields' only label is the placeholder; text is 14px; no label element or position is described.
- **Principle:** `INP-01` / `FORM-12` / `TYPE-09` — labels persist, placeholders are hints. `A11Y-06`, WCAG 3.3.2 and 1.3.1.
- **Impact:** The field's identity vanishes the moment the user types, so a filled form cannot be checked before submit. Without a programmatic label, a screen reader announces "edit text, blank" twice.
- **Root cause:** No label slot in the field component.
- **Fix:** Add a persistent 13px medium label 6–8px above each input ("Email", "Password"), tied with `<label for>`. Keep the placeholder only as an example ("you@company.com") at ≥4.5:1, or drop it.
- **Acceptance:** Label visible with the field filled and at 200% zoom; accessible name is "Email"/"Password"; axe reports no unlabeled input.

### F2 — The error marks both fields and explains nothing · S2 · frequency 3 · confidence 3
- **Observation:** An invalid email on submit turns **both** inputs red, with no message.
- **Evidence:** 1px red border applied to both inputs; no error text, icon, or summary specified.
- **Principle:** `INP-04`, `FBK-05`, `A11Y-10/11`; WCAG 3.3.1 and 3.3.3. Errors say what, why, how to fix, adjacent to the cause.
- **Impact:** The password field is blamed for an email error, and the user is told nothing about what "invalid" means. Color alone excludes CVD users; without `aria-invalid`/live text, a screen-reader user gets no signal at all (*Verify*).
- **Root cause:** Error is a border style, not a state with content.
- **Fix:** Mark only the offending field. Add a 12–13px message 4–6px below it: "Enter a full email address, like name@company.com." Add a 14–16px error icon, `aria-invalid="true"`, and `aria-describedby` pointing at the message. Validate email on blur, presence on submit; clear on input. Preserve values.
- **Acceptance:** Submitting an invalid email names Email only, leaves Password untouched, keeps both values, and the message is announced; grayscale still shows which field failed.

### F3 — Field boundaries are 1.36:1 · S2 · frequency 3 · confidence 3
- **Observation:** The `1px #dddddd` border is the only thing distinguishing the input from the white card.
- **Evidence:** Measured `#dddddd` on `#ffffff` = **1.36:1**; WCAG 1.4.11 requires 3:1 for UI component boundaries.
- **Principle:** `A11Y-01`, `INP-11`, `COLOR-04`.
- **Impact:** Low-vision users cannot locate the fields; the form looks like static text on a bright screen. The placeholder, if light gray, compounds this (color unspecified — *Verify*).
- **Root cause:** Decorative neutral chosen for subtlety, below the legibility floor.
- **Fix:** Use a border token ≥3:1 against white (≈`#767676`); keep 1px and 6px radius. If the system wants a lighter resting border, raise it on hover/focus and guarantee 3:1.
- **Acceptance:** Border token measures ≥3:1; inputs remain visible in forced-colors mode and at 400% zoom.

### F4 — Submit is disabled until both fields are non-empty, with no reason · S2 · frequency 3 · confidence 3
- **Observation:** The primary action sits at 50% opacity and is unfocusable until both fields contain something, with no helper text explaining the condition.
- **Evidence:** Full-width 32px indigo button, `opacity: 0.5`, enabled only when both fields are non-empty.
- **Principle:** `BTN-05`, `FBK-12`, `COLOR-09` — disabled is not validation; explain why unavailable.
- **Impact:** The user cannot tell whether the form is broken or what unlocks the button, and keyboard/screen-reader users tab straight past the only action. It also suppresses submit-time validation, pushing all feedback into the broken error state.
- **Root cause:** Validation implemented as a gate instead of a message.
- **Fix:** Keep the button enabled; validate on submit and focus the first invalid field. If a gate must stay, add helper text ("Enter your email and a password to continue") and keep the disabled label ≥3:1.
- **Acceptance:** Button is reachable by Tab in its default state; submitting empty fields produces named, adjacent errors; no state is unreachable without an explanation.

### F5 — The password field withholds requirements and visibility · S2 · frequency 3 · confidence 3
- **Observation:** No password rules are shown before typing, and there is no show-password toggle.
- **Evidence:** No helper text; no reveal control in the spec.
- **Principle:** `INP-02` (show constraints before typing), `COG-09` (prevent errors), `A11Y-14`.
- **Impact:** Users discover the rule only by failing, then get a red border with no explanation (F2). Without a reveal control, phone users type blind and mistype, adding a second failure cycle. Password-manager users cannot visually confirm a generated password.
- **Root cause:** Password policy treated as server-side trivia rather than pre-typing guidance.
- **Fix:** Show the rule as persistent help text before the field ("At least 8 characters"); optionally add live checkmarks as each rule is met. Add a 24×24 eye toggle inside the field with an accessible name ("Show password"), hit area ≥44×44 on touch.
- **Acceptance:** Rules are readable before first keystroke; the toggle works by keyboard and announces state; the field never depends on the toggle to meet the rules.

### F6 — 28px inputs and a 32px button on mobile · S2 · frequency 3 · confidence 2
- **Observation:** Control heights are desktop-dense and are not specified to change on mobile.
- **Evidence:** Inputs 28px, button 32px, input text 14px. WCAG 2.5.8 minimum (24px) is met; the 44px touch convention is not, and 14px inputs trigger iOS focus zoom.
- **Principle:** `INP-12`, `BTN-04`, `A11Y-02`.
- **Impact:** Cramped tap targets and an unrequested page zoom on focus make the mobile form feel broken and increase mistaps between two adjacent fields.
- **Root cause:** One size scale reused across input modalities.
- **Fix:** Desktop form controls 36–40px; mobile inputs 44–48px tall with 16px text; button 44–48px on touch. Keep 28px only for dense in-app UI.
- **Acceptance:** At 375px, both inputs and the button are ≥44px tall, input text is 16px, and focusing a field does not zoom the page.

### F7 — Only three states exist · S2 · frequency 3 · confidence 2
- **Observation:** Default, disabled, and a red-border error are defined; hover, focus-visible, active, loading, success, and autofill are not.
- **Evidence:** Spec enumerates no focus ring, no pressed state, no `aria-busy` submit, no success transition.
- **Principle:** `CRAFT-07`, `BTN-10`, `A11Y-03`.
- **Impact:** If focus follows the browser default on a white card it may be invisible; without a loading state a slow submit invites double submission and duplicate accounts.
- **Root cause:** State inventory stops at the happy path plus one error.
- **Fix:** Specify a 2px focus ring at 2px offset, ≥3:1, on both fields, the toggle, the button, and the sign-in link. Add a loading state that locks width and prevents double submit, and a success redirect/confirmation.
- **Acceptance:** Tab through the form and every stop is visibly focused; double-clicking submit creates one account; the button shows progress within 100ms.

### F8 — The submit label is unspecified · S3 · frequency 3 · confidence 3
- **Observation:** The artifact calls it "the submit button" but gives no text.
- **Evidence:** No label string in the spec; the H1 is "Create your account".
- **Principle:** `BTN-02` — labels are verbs that name the outcome.
- **Fix:** Label it "Create account", not "Submit" or "Continue".
- **Acceptance:** The label states the result and matches the H1's promise.

## Recompose check
- **Squint:** One title and one card read clearly; the only action is the faintest element because it is disabled at 50% — hierarchy currently peaks on the heading, not the next step.
- **Grayscale:** Disabled vs enabled survives (opacity is luminance), but the error state disappears entirely, confirming F2 is color-only.
- **Five questions:** Where am I and what can I do are clear. "What happens if I act?" is not, while the button is disabled. "How do I leave?" is answered by the sign-in link.
- **Walk the path:** Enter a plausible-but-invalid email → both fields red, no words → user edits the password, which was never wrong → retry. The worst recovery path is the common one.

## What to keep
Single column; one H1 naming the job; 480px card centered on a plain canvas (auth is a focused destination, not a dashboard); exactly one filled primary; 6px radius on controls; one indigo accent; no "confirm password" field; the sign-in escape hatch. These are correct and should survive the repair.

## Residual risk
- Programmatic labeling, focus, live-region announcement, and autofill are unverified from a spec — test with VoiceOver/NVDA and a password manager.
- Button label, actual indigo hex, placeholder color, and mobile breakpoint behavior are unknown; contrast of white-on-indigo at 50% opacity could not be computed.
- Check 320px reflow and 400% zoom; the 480px card must become fluid, not clipped.
- Legal content (terms/privacy) and a "Forgot password?" path are absent from the description; confirm whether they live on the sign-in screen instead of adding them here.
- No user testing was performed; severity is expert judgment, not measured prevalence.
