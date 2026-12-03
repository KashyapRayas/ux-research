# Design Review — Signup Form (Email + Password)

**Reviewer:** Senior Product Designer
**Status:** **Do not ship.** Six blockers, all fixable in under a day. The visual layer is close; the interaction and accessibility layers are not built yet.

---

## What's working

- Single-column, two-field form is the right scope. No unnecessary name/company/phone fields — good.
- Centred card at 480px is a sensible reading measure for a desktop auth screen.
- Clear H1, single primary action, and a low-emphasis secondary path to sign in. The hierarchy is correct.
- Progressive disclosure of the submit button (disabled → enabled) is a reasonable instinct, just badly executed.

Keep the structure. Rebuild the states.

---

## Blockers

### B1. Placeholders are being used as labels

Placeholder text vanishes the moment someone types, so a user filling the form by autofill, or coming back to a half-completed form, has to remember which field is which. It also fails label association for screen readers (WCAG 1.3.1, 3.3.2) and fails at 200% zoom / high-contrast modes where placeholders are often suppressed.

**Fix:** persistent visible `<label>` above each input, 13–14px, weight 500, `#3f3f46`, 6px gap to the field. Placeholder becomes an example only (`you@company.com`), or is removed entirely. Never both label and duplicate placeholder — that's noise.

### B2. Errors are colour-only, unattributed, and unexplained

On invalid email submit, *both* inputs get a red border and nothing else happens. Three separate failures:

1. **Colour as the sole signal** — WCAG 1.4.1. Red border alone is invisible to a meaningful share of users, and it's the only change on screen.
2. **Wrong field flagged** — the password field is being marked invalid for an email problem. This actively teaches the user something false.
3. **No message** — the user is told something is wrong but not what, and not how to fix it.

**Fix:** per-field error state only on the offending field. Red border **plus** a 16px alert icon inside the field, **plus** 13px error text directly below the input in `#b91c1c`, **plus** `aria-invalid="true"` and `aria-describedby` pointing at the message. Focus moves to the first invalid field on submit. Announce via `role="alert"`. Message should say what's expected: "Enter a valid email address, like name@company.com."

### B3. Password requirements don't exist until failure

There is no requirement list and no strength feedback, so the user's only path to learning the rules is to fail. That is the single most common cause of signup abandonment after email entry.

**Fix:** show requirements *before* typing, below the field, in muted 13px text. Follow NIST 800-63B: minimum 10 characters, no forced composition rules, no rotation, allow paste, allow password managers. Validate against a breached-password list server-side rather than imposing character-class theatre. If you keep a checklist, tick items off live as they're met.

### B4. Disabled submit with no explanation

A disabled button at 0.5 opacity is a dead end: it gives no reason, it's removed from the tab order so keyboard and screen-reader users get no signal at all, and the indigo at 50% over white lands around **2.3:1** — below the 3:1 minimum for UI components and well below 4.5:1 for the label text.

**Fix:** ship the button **enabled** and validate on submit. If you insist on gating it, then: keep full contrast while disabled is *not* an option for the label, so instead keep the button enabled and show inline errors. If product requires the disabled pattern, add a persistent helper line ("Enter your email and a password to continue") and use `aria-disabled="true"` with the button still focusable, plus a tooltip/helper on focus explaining why.

### B5. Touch targets are too small, and mobile will break

28px inputs and a 32px button are under the 44px comfortable-touch threshold, and on mobile a 28px field is genuinely hard to hit. Worse: **14px input text will trigger iOS Safari's auto-zoom on focus**, which yanks the viewport on every field tap and is the most-complained-about mobile form bug there is.

**Fix:** inputs 44px min on mobile / 40–44px desktop. Button 48px on mobile, 44px desktop. **Input font-size 16px minimum** to kill the iOS zoom. Card goes full-width with 16px gutters below 560px; drop the card shadow and border on mobile and let it sit flush — a floating card with 16px gutters on a 375px screen reads as cramped.

### B6. No password visibility toggle

Users mistype passwords, especially on mobile keyboards, and with no confirmation field there is no recovery path short of starting over. This is the cheapest conversion win on the page.

**Fix:** eye icon inside the right edge of the field, 44×44 tap target, `aria-label="Show password"` / `"Hide password"`, `aria-pressed` state, toggles `type` between `password` and `text`. Icon must meet 3:1 against the field background.

---

## Should fix before ship

| # | Issue | Fix |
|---|---|---|
| S1 | `1px #dddddd` border is ~**1.36:1** on white — the field boundary is effectively invisible to low-vision users (WCAG 1.4.11 needs 3:1) | Use `#a1a1aa` or a 2px border; keep 6–8px radius |
| S2 | No visible focus indicator specified | 2px `#4f46e5` ring, 2px offset, 3:1 against adjacent colours; never `outline: none` without replacement |
| S3 | No loading/submitting state, no double-submit protection | Button enters spinner + "Creating account…", disabled while in flight, re-enabled on failure with a network error message |
| S4 | No handling of duplicate-email, rate-limit, or server errors | Define inline banner above the form for form-level errors, field-level messages for field errors |
| S5 | Password managers and autofill not addressed | `autocomplete="email"`, `autocomplete="new-password"`, `inputmode="email"`, `autocapitalize="off"`, `spellcheck="false"`; test Chrome/Safari autofill styling — the 28px height will clip the yellow autofill background |
| S6 | No show/hide or caps-lock warning on password | Caps-lock indicator on keyup for the password field |
| S7 | "Sign in" link has no stated spacing/size | 14px, `#4f46e5`, 24px below the button, full 44px tap area, real `<a>` |
| S8 | No legal/consent copy if you're collecting EU/UK users | Add ToS/Privacy line under the button if legally required — confirm with legal, don't guess |

---

## Corrected field spec

| Token | Value |
|---|---|
| Card width | 480px desktop / 100% − 32px mobile |
| Card padding | 40px desktop / 24px mobile |
| H1 | 28px/36px, 600, `#18181b` |
| Label | 14px/20px, 500, `#3f3f46`, 6px above field |
| Input height | 44px desktop / 48px mobile |
| Input text | 16px/24px, `#18181b` |
| Input border | 1px `#a1a1aa`, 8px radius, `#fafafa` fill |
| Focus | 2px `#4f46e5` ring, 2px offset |
| Error text | 13px/18px, `#b91c1c`, 6px below field, with icon |
| Helper text | 13px/18px, `#52525b` |
| Button | 44px desktop / 48px mobile, 8px radius, `#4f46e5` / hover `#4338ca` |
| Field gap | 20px; 28px between last field and button |

---

## States to define before ship

Empty · focused · filled · invalid-on-blur · invalid-on-submit · submitting · server error · success (or "check your email") · disabled-by-policy (if kept). Right now only two of these exist, and one of them is wrong.

---

## Ship checklist

- [ ] Visible labels on both fields, programmatically associated
- [ ] Error message in text + icon, scoped to the correct field, announced to AT
- [ ] Password requirements visible up front
- [ ] Button enabled by default, or disabled state explained and announced
- [ ] 16px input text (no iOS zoom), 44px+ targets
- [ ] Show-password toggle
- [ ] 3:1 field borders, visible focus rings
- [ ] Loading state and duplicate-submit guard
- [ ] Tested with VoiceOver + keyboard only, at 200% zoom, at 320px width
- [ ] Tested with a password manager and with autofill

---

## One-line summary

The layout is competent; the form isn't finished. Placeholder-as-label, colour-only unattributed errors, hidden password rules, and an unexplained disabled button mean a user who makes one mistake gets no way to understand or fix it — that's the whole job of a signup form.
