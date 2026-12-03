# Design Review — Signup Form ("Create your account")

**Reviewer:** Senior Product Designer
**Scope:** Desktop + mobile signup page, as described
**Verdict:** **Do not ship.** The visual layout is clean and the two-field scope is the right call, but the form has four ship-blocking defects: labels that vanish, a password policy the user cannot know, an error state that blames the wrong field, and a disabled button that never says why. Three of these are WCAG failures; all four are conversion leaks.

---

## 1. What's working (keep it)

- **Two fields.** Email + password is the minimum viable signup. Resist the urge to add name, company, phone.
- **480px card on a 1200px canvas.** Comfortable measure, no line-length problems, no visual noise competing with the task.
- **Single primary action, full-width.** Clear focal point.
- **"Already have an account? Sign in" placed below the card.** Correct hierarchy — returning users get a path without competing with the new-user task.
- **Gating submit on empty fields is not wrong in principle** — it's the *silent* version that's wrong (see §3.3).

---

## 2. Ship-blockers (P0)

### 2.1 Placeholder-as-label — the single worst decision on the page

`Email` and `Password` are the only labels, set as placeholder text. This breaks in five distinct ways:

1. **The label disappears the moment the user types.** By the time someone is on field two, field one is an unlabeled box. They must remember what it was.
2. **Autofill destroys it silently.** Password managers and browser autofill populate both fields on load; the user lands on a form with two filled, unlabeled boxes.
3. **Contrast.** Placeholder text is conventionally rendered at reduced opacity. `#999` on white is 2.85:1 — fails WCAG 1.4.3 (4.5:1). Even at full `#767676` it's marginal.
4. **Screen readers.** Placeholder is not a reliable accessible name. Support varies; some AT announce it, some announce it only if no other name exists, some drop it after input. There is no `<label for>`, no `aria-label`, no `aria-labelledby` in this spec.
5. **Error recovery.** When validation fails, there is nothing stable on screen to anchor the message to.

Fails **WCAG 3.3.2 (Labels or Instructions)**, **1.3.1 (Info and Relationships)**, **4.1.2 (Name, Role, Value)**.

**Fix:** visible `<label>` above each input, 13–14px, medium weight, `#3A3A3A`. Placeholder becomes an *example*, not a name — `you@company.com`. Keep it if you like; it's now decorative.

### 2.2 No password requirements

The form will accept any non-empty string, then — presumably — reject it server-side against a policy the user was never shown. That is the definition of a guessing game: the user types a password, submits, both fields flash red, and they have no idea whether the problem is the email, the length, the character classes, or a breach list.

Fails **WCAG 3.3.3 (Error Suggestion)** and **3.3.5 (Help)**.

**Fix:** state the policy *before* the field, not after failure. One line, 12–13px, `#5A5A5A`, directly under the password input:

> At least 10 characters. No composition rules — length is what matters.

Then show live status as they type: a neutral checklist or a single line that flips from "8 more characters" to "✓ Good". Green check + text, never color alone. Do **not** add "1 uppercase, 1 number, 1 symbol" — NIST SP 800-63B and current usability research both say composition rules push users toward `Password1!` and are worse than a length floor plus a breach check.

### 2.3 Error state blames both fields and explains neither

"Both inputs get a 1px red border, no error text."

Three separate failures stacked:

- **Misattribution.** If the email is malformed, the password field is *correct* and is now marked wrong. Users will "fix" the password and be confused when nothing changes.
- **Color as the only channel.** Fails **WCAG 1.4.1 (Use of Color)**. Roughly 8% of men have red-green deficiency; a 1px red border on a `#ddd` border is a subtle hue shift that many will not perceive at all. It is also invisible to anyone using high-contrast mode.
- **No message.** Fails **WCAG 3.3.1 (Error Identification)** — the error must be described in text. "Invalid email" is the minimum. "Enter an email like name@company.com" is the useful version.

Also missing: `aria-invalid="true"`, `aria-describedby` pointing at the message, an `aria-live="polite"` region so AT announces the error, and focus moved to the first invalid field on submit. Right now a screen-reader user submits and hears **nothing**.

**Fix:** per-field error text below the input, 12–13px, `#B42318`, with a 14px inline icon (never icon-only). Border goes `1.5px #B42318` *and* the message appears *and* `aria-invalid` is set. Error clears the moment the field becomes valid, not on next submit.

### 2.4 Disabled submit with no explanation

A 32px indigo button at `opacity: 0.5` that is inert until both fields are non-empty, with no text saying what's needed.

- **Dead end.** The user sees a button that won't respond and has to reverse-engineer the precondition.
- **Contrast collapse.** White label on indigo at 50% opacity lands around 2:1 against white — fails **WCAG 1.4.3**. The one element you want them to find is the least legible thing on the page.
- **Keyboard/AT.** Disabled buttons are skipped by Tab and often announced as "dimmed" with no reason. Keyboard users can get stuck with no idea the form is incomplete.
- **It's unnecessary.** The "both non-empty" precondition is trivially satisfiable and adds nothing. Native `required` + validation on submit does the same job with better feedback.

**Fix:** button enabled at all times. On submit, validate; if a field is empty, mark it and focus it. If you insist on a disabled state, add a visible line above the button — "Enter your email and password to continue" — and drop the opacity trick in favor of a genuinely disabled color pair that still passes 4.5:1.

---

## 3. High priority (P1)

### 3.1 Touch targets and type size are too small

- **Inputs at 28px tall.** WCAG 2.5.8 sets 24×24 as the floor, so this technically passes — but Apple HIG wants 44pt and Material wants 48dp. At 28px the field is a thin strip that's easy to miss with a thumb, and the tap target is the *text*, not the box.
- **Button at 32px tall.** Same problem, worse: it's the primary action.
- **14px input text.** This is a real iOS bug, not a style preference. Safari zooms the viewport on focus for any input under 16px, and never zooms back. The user's page is left scaled up after the first field.

**Fix:** inputs **48px** tall on mobile, 44px on desktop; **16px** text in inputs on all sizes (14px is fine for static copy); button **48px** tall everywhere. Padding `12px 14px`.

### 3.2 Border contrast fails

`1px #dddddd` on white is roughly **1.35:1**. WCAG **1.4.11 (Non-text Contrast)** requires 3:1 for the visual boundary of a control. The field edges are effectively invisible to low-vision users and in bright ambient light.

**Fix:** `#8A8A8A` (≈3.5:1) or `#767676` (4.5:1) at 1px, or keep `#ddd` and add a subtle `0 1px 2px rgba(0,0,0,.06)` inset so the edge reads. On focus: `#4F46E5` border **plus** a `3px` `rgba(79,70,229,.18)` ring with `2px` offset. Never remove the focus ring, and use `:focus-visible` so mouse users don't see it on click.

### 3.3 No show-password toggle

A masked, unverifiable string on a mobile keyboard is the #1 cause of "wrong password" on first signup — the user mistypes, can't check, submits, and either bounces or resets. A toggle also unlocks password-manager UX and reduces support tickets.

**Fix:** eye icon inside the field, right-aligned, 44×44 hit area, `aria-label` that swaps between "Show password" and "Hide password", `aria-pressed`. 20px icon, `#6B6B6B`.

### 3.4 Missing autofill and keyboard semantics

Not listed in the spec, which usually means not implemented:

```
autocomplete="email"                inputmode="email"
autocapitalize="none"  autocorrect="off"  spellcheck="false"
autocomplete="new-password"         (password)
type="email"  required  name="email"
```

Without `autocomplete="new-password"`, browsers and managers offer the *saved* password instead of generating a new one. That's a direct conversion cost. Also add a **caps-lock warning** on the password field when `getModifierState('CapsLock')` is true — quiet, one line, saves a submit cycle.

### 3.5 No submit/loading/success states

Undefined behavior after click is how you get double-submits and duplicate accounts. Specify: button shows a spinner and "Creating account…", width locked to prevent layout shift, button disabled *during* the request only, fields non-editable, and a distinct success state. On a network failure, show a banner with retry — do not silently re-enable the form.

### 3.6 No legal text

If you're collecting an email and setting a password, you need consent language. One line under the button, 12px, `#6B6B6B`:

> By continuing, you agree to our [Terms] and [Privacy Policy].

Links must be keyboard-reachable and not open in a way that destroys the form state. Confirm with legal — but shipping without it is a compliance risk in most jurisdictions.

---

## 4. Should-have (P2) — conversion and polish

- **No SSO.** Google/Apple buttons above the email form typically lift signup completion 15–30% for consumer products. If you have the backend, this is the highest-leverage addition on the page. Style them as secondary (white fill, `#ddd` border, 44px), with a "or" divider between.
- **No "this email already has an account" path.** If signup fails because the email exists, the right move is a link straight to sign-in with the email pre-filled — not an error the user must solve.
- **No confirmation field.** Correct call — don't add one. It doubles typo surface and modern guidance pairs the show toggle with no-confirm instead.
- **No reassurance copy.** Under the H1, one line of 14px `#5A5A5A` value prop ("Free to start. No card required.") is worth more than it costs in height, if it's true.
- **No page-level context.** `<title>`, `lang`, logo `alt`, and a single `<h1>` — the H1 is there, the rest is assumed.
- **Mobile card treatment.** At 480px wide the card has no room to breathe under ~520px. Below that breakpoint, drop the card chrome (shadow, radius, border) and let the form sit on the page background with 20px gutters. Edge-to-edge cards look broken; full-bleed forms look intentional.
- **Radius proportion.** 6px on a 48px control reads slightly under-rounded. 8px is a safer match for the indigo button; keep the two consistent.
- **Loading font.** If the H1 is a webfont, set `font-display: swap` and a fallback with matched metrics — a 480px card with a headline that reflows on load is a visible jank.

---

## 5. Revised spec (hand this to engineering)

**Layout**
- Card: `max-width: 480px; width: 100%; padding: 40px; border-radius: 12px; background: #fff; box-shadow: 0 1px 3px rgba(0,0,0,.08), 0 8px 24px rgba(0,0,0,.06)`
- Mobile (<520px): no card chrome, `padding: 24px 20px`, full-bleed on `#F7F7F8`
- Vertical rhythm: 8px base. Logo → 24px → H1 → 8px → subline → 32px → field 1 → 20px → field 2 → 24px → button → 16px → legal → 24px → sign-in link

**Type**
- H1: 28px/1.25, 600, `#111`
- Label: 13px, 500, `#3A3A3A`, 6px above input
- Input text: 16px, `#111`
- Helper/error: 12.5px, `#5A5A5A` / `#B42318`

**Fields**
- Height 48px, `padding: 12px 14px`, `border: 1px solid #8A8A8A`, `radius: 8px`
- Focus: `border-color: #4F46E5; box-shadow: 0 0 0 3px rgba(79,70,229,.18)`
- Invalid: `border-color: #B42318; border-width: 1.5px` + message + `aria-invalid`

**Button**
- Full width, 48px, `radius: 8px`, `#4F46E5`, white 15px/600 text, `"Create account"`
- Hover `#4338CA`, active `#3730A3`, focus ring as above
- **Always enabled.** Validation on submit.
- Loading: spinner + "Creating account…", `aria-busy`

**Error behavior**
1. Validate on submit; then re-validate that field on `input` once it has errored (never before first submit).
2. One message per field, directly beneath it, tied via `aria-describedby`.
3. Move focus to the first invalid field.
4. Announce via a visually hidden `aria-live="polite"` region: "1 error. Email is not valid."
5. Email error copy: "Enter a valid email address, like name@company.com."
6. Password error copy: "Password must be at least 10 characters." (mirrors the visible helper)

**Password**
- Visible helper line before failure; live length status after typing starts
- Show/hide toggle, 44px hit area, `aria-pressed`
- Caps-lock hint
- Autofill allowed; paste allowed

**Also**
- `autocomplete="email"` / `new-password`; correct `inputmode` and capitalization flags
- Terms + Privacy line under button
- SSO block above the divider, if backend permits
- Sign-in link: 44px target, `#4F46E5`, underlined on hover/focus

---

## 6. How to verify before ship

| Check | Method | Pass |
|---|---|---|
| Labels persist after typing + autofill | Manual, fill via password manager | Visible label remains |
| Screen-reader flow | VoiceOver + Safari, NVDA + Chrome | Both fields announced; errors announced on submit |
| Color-blind error state | Simulate deuteranopia | Error still legible via text + icon |
| iOS zoom | iPhone, focus email | No viewport zoom |
| Touch targets | Manual thumb test | All controls ≥44px |
| Contrast | Stark / axe DevTools | Text 4.5:1, borders 3:1, disabled state 4.5:1 |
| Password policy | Submit 6-char password | Helper predicted the failure |
| Double submit | Throttle network, double-tap | One account, button locked |

---

## 7. Bottom line

The composition is fine. The *communication* is not. Every problem here comes from the same instinct — minimize the interface by removing text. Placeholders replaced labels, the disabled button replaced an instruction, red borders replaced error messages, and silence replaced the password policy.

For a signup form, text is not clutter. It's the product. Every word you remove gets paid for later, in bounces, support tickets, and password resets.

**Fix 2.1–2.4 and 3.1–3.2 before ship.** Those five are small, well-understood changes — roughly a day of engineering — and they take the form from "hostile" to "competent." The P2 items are the difference between competent and converting; schedule them next.
