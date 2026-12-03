# Signup Form Review — Pre-Ship

**Verdict: do not ship as-is.** The layout is calm and the surface is clean, but the form fails at the thing a signup form exists to do: getting a first-time user from "curious" to "account created" without confusion. There are four accessibility-level defects (placeholder-only labels, no error text, color-only error signalling, no password guidance) and a set of interaction defects that will suppress completion. None of these are cosmetic. All are cheap to fix.

I've ordered the findings by severity, then given concrete specs.

---

## 1. Blockers — fix before shipping

### 1.1 Placeholder-only labels (accessibility failure)

`placeholder="Email"` is not a label. It disappears the moment the user types, so anyone who pauses, gets interrupted, or uses a screen reader loses the field's identity. Placeholders also render at low contrast by default and are frequently announced inconsistently by assistive tech.

**Fix:** Add a persistent visible label above each field (`.field-label`, 13–14px, medium weight, `#374151`). Keep the placeholder only as optional format guidance — e.g. `you@company.com` — and never as the field name. Wire it properly:

```html
<label for="email">Email</label>
<input id="email" name="email" type="email" autocomplete="email"
       placeholder="you@company.com" aria-describedby="email-error">
```

### 1.2 No error text, and errors signalled by colour alone

A 1px red border with no message tells the user *something* is wrong but not *what* or *how to fix it*. It also fails WCAG 1.4.1 (colour is not the only visual means of conveying information) — roughly 1 in 12 men cannot distinguish that red from the default grey.

Worse, the current logic paints **both** inputs red when the email is invalid. Marking a valid password field as erroneous is actively misleading; users will "fix" a field that was never broken.

**Fix:**
- Validate per field. Only the offending field gets an error state.
- Render a message directly beneath the field: 13px, `#B42318`, with a 16px alert icon. Text should be specific and actionable: "Enter a valid email address, like name@company.com" — not "Invalid input."
- Add `aria-invalid="true"` and `aria-describedby` pointing at the message; use `role="alert"` so it is announced.
- Keep the red border, but also thicken it to 2px or add an icon — do not rely on hue.
- Validate on blur, not on every keystroke (see 2.3).

### 1.3 No password requirements

Users cannot comply with a rule they cannot see. Hiding requirements until after a failed submit is the single most common cause of signup abandonment. Show the rules up front, as a persistent checklist below the field, with each rule turning green as it is satisfied. This turns validation from a punishment into progress feedback.

*Confirm the actual policy with the auth spec before writing copy — do not invent a minimum length the backend doesn't enforce.*

### 1.4 Touch targets are too small

28px inputs and a 32px button are below the 44×44px minimum on touch (Apple HIG) and 24×24px (WCAG 2.5.8). On mobile this produces mis-taps on the field the user is trying to focus.

**Fix:** Inputs 44–48px tall on mobile, 40–44px on desktop. Button 44px minimum on both. Padding, not font size, does the work.

---

## 2. High-impact friction

### 2.1 Disabled submit with no explanation

A greyed-out button that gives no reason reads as "the site is broken" or "I'm not allowed." Users click it, nothing happens, and they leave. Disabled primary actions are a well-documented anti-pattern precisely because they remove the one affordance that would tell the user what's missing.

**Fix (preferred):** Keep the button **enabled** at full opacity at all times. On click, run validation and surface errors inline. The click becomes a deliberate request for feedback rather than a dead end. If the form is genuinely incomplete, the button click reveals exactly what to complete.

**Fix (acceptable alternative):** Keep it disabled but add a one-line helper directly under the button: "Enter your email and a password to continue," updating as fields are satisfied. Never leave a disabled control unexplained.

Pick one. Do not ship the current state.

### 2.2 No show-password toggle

Password entry is error-prone on mobile keyboards, and users cannot verify what they typed. This drives failed logins and "reset password" flows immediately after signup. Add an eye icon inside the field, right-aligned, 44px hit area, `aria-label="Show password"` toggling to "Hide password", with `aria-pressed` state. Do not change the field's height when toggling.

### 2.3 Validation timing

Validating on submit only, with no inline feedback, means the user discovers problems after committing effort. Validate on **blur** (when they leave the field) and clear the error on the next valid input. Avoid validating while the user is still mid-typing an email — `name@` is not yet wrong.

### 2.4 Autofill and keyboard types

Set `autocomplete="email"`, `autocomplete="new-password"`, `type="email"`, `inputmode="email"`, `autocapitalize="none"`, `autocorrect="off"`, `spellcheck="false"`. Without `new-password`, password managers may fill an existing credential into a signup form — a real and confusing failure.

---

## 3. Visual and layout refinements

- **Card width:** 480px fixed on a 1200px canvas is fine on desktop, but must be `width: 100%; max-width: 480px` with 20–24px side gutters so it doesn't overflow below 520px. Verify at 320px.
- **Vertical rhythm:** group label + input tightly (4–6px gap) and separate field groups by 20–24px. Right now everything will read as one undifferentiated stack at 28px input height.
- **Button prominence:** indigo full-width is correct. At 32px it looks like a link bar rather than the page's primary action. 44–48px gives it the weight it needs and matches the inputs' new height.
- **Type scale:** 14px inputs against an H1 is workable, but confirm the H1 is meaningfully larger (28–32px) or the hierarchy collapses. 14px input text is on the small side for mobile — 16px also prevents iOS Safari's auto-zoom on focus.
- **Focus states:** not mentioned in the spec. Every input and the button needs a visible `:focus-visible` ring (2px, offset 2px, indigo at sufficient contrast). Never `outline: none` without a replacement.
- **Contrast check:** `#dddddd` borders on white are ~1.4:1 — below the 3:1 required for UI component boundaries (WCAG 1.4.11). Darken input borders to roughly `#9CA3AF`–`#6B7280`. Placeholder text must also hit 4.5:1; default placeholder grey will not.
- **Card elevation:** on light grey, a white card needs either a subtle border or a soft shadow to read as a surface. One or the other, not both heavy.

---

## 4. Copy and content

- "Create your account" is clear and appropriately neutral. Keep it.
- The submit button has no label specified. Use **"Create account"** — specific verbs outperform "Submit" or "Continue" and set the expectation of what happens next.
- Consider one line of reassurance under the button only if it is true: e.g. terms acceptance ("By continuing you agree to our Terms and Privacy Policy") — check whether legal requires this, because a signup form without it is often a compliance gap.
- "Already have an account? Sign in" is correctly placed and worded. Make "Sign in" a real link with a visible focus state, and ensure it's a 44px tap target on mobile.

---

## 5. States to specify before handoff

The brief covers the default and one error state. A shippable form needs all of these designed:

| State | Requirement |
|---|---|
| Default | Label visible, border ≥3:1 contrast |
| Focus | Visible ring, border emphasis |
| Filled | Label persists, value legible |
| Error | Red border + icon + message + `aria-invalid` |
| Success (per field) | Optional subtle check, only if it doesn't add noise |
| Loading | Button shows spinner, disabled, label "Creating account…" |
| Submit failure | Form-level alert above the button for server errors (email already registered, network) |
| Password visible | Toggle state persists, no layout shift |

The "email already registered" case deserves specific handling: tell the user and offer "Sign in instead" inline, rather than a generic failure.

---

## 6. Mobile specifics

- Inputs at 16px font to avoid iOS zoom-on-focus.
- Full-width fields, 44px+ height, 8–12px radius reads better than 6px at larger sizes.
- Button pinned within thumb reach; avoid a sticky footer that covers the last field when the keyboard opens.
- Test with the keyboard open at 320×568 — the card must scroll, not clip.
- `enterkeyhint="next"` on email, `"go"`/`"done"` on password.

---

## Prioritised fix list

1. Add persistent visible labels (blocker).
2. Add inline, specific error text; validate per field, not both; stop colour-only signalling (blocker).
3. Show password requirements as a live checklist (blocker).
4. Raise input/button heights to 44px+ (blocker on mobile).
5. Replace the unexplained disabled button — enable it and validate on click, or explain the disabled state (high).
6. Add show-password toggle (high).
7. Add autocomplete/inputmode attributes (high).
8. Darken borders and check text contrast to WCAG AA (high).
9. Specify focus, loading, and server-error states (medium).
10. Confirm 320px layout and 16px mobile input text (medium).

**Effort:** items 1–8 are roughly a day of front-end work plus copy review. There is no reason to ship without them — each one is a known cause of signup drop-off, and several are outright accessibility failures that carry legal exposure in many jurisdictions.
