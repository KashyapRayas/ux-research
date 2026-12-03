# Validation Report — Iteration 2

Two runs covering modes not tested in iteration 1: full generation and proportional quick critique. Both use the revised `SKILL.md` (proportionality + Observed/Derived/Verify discipline).

---

## 1. Settings generation — `settings-generation`

**Prompt:** "Design a settings page for a 40-person B2B team. It needs profile, notifications, members, billing, API keys, and security."

**Output:** 546-line build specification.

| Expected | Present | Notes |
|---|---|---|
| Job & context | Yes | Three roles with counts, six verb-first jobs, stakes/reversibility table, success metrics |
| Structure / IA | Yes | Two-level shell (208px rail + 680px content), six sections, page contracts table |
| Save model | Yes | Explicit for identity/policy, instant for toggles; guarded dirty state |
| Hierarchy & tokens | Yes | Type, space, color (light/dark with measured ratios), radius, elevation, motion |
| States | Yes | Page × state matrix + control state contract + destructive-action matrix |
| Responsive | Yes | 1280 / 1100 / 900 / 600 / 320 + 400% zoom, table→card rules, RTL |
| Accessibility | Yes | Landmarks, headings, focus, labels, table semantics, one-time secrets, re-auth |
| Rationale IDs | Yes | 25+ design decisions mapped to principle IDs |
| Deliberate omissions | Yes | 18 explicit non-goals with reasons |
| Buildable specificity | Yes | 480/560px dialog sizes, 56px rows, 64px save bar, 90-day key expiry, 10s undo |

**Notable quality signals**
- Distinguished **suspend** from **remove** because incident response and offboarding are different jobs.
- Used a **button + confirmation** for workspace-wide 2FA instead of a switch, because a switch hides the lockout consequence.
- Made API keys **least-privilege, 90-day default, one-time reveal, 24h rotation overlap**.
- Rendered security email as **locked text with a reason**, not a disabled switch.
- Added **conflict handling** if another admin edits policy concurrently.
- Included **denied states** (not 404s) for Members on Billing/API keys.
- Named **what it deliberately did not build** — the clearest signal of judgment.

**Minor issue:** the spec says "No 500 weight" but a quick-critique run used 500 for buttons. That is a cross-run inconsistency, not an internal contradiction; both are defensible. No change needed.

**Verdict:** Pass. Generation mode produces a specification an engineer could build from, with trade-offs stated rather than hidden.

---

## 2. Quick critique — `button-quick-critique`

**Prompt:** "Is this button okay?" (one filled Submit + one ghost Cancel, 32px desktop and mobile)

**Output:** 66 lines.

| Expected | Present |
|---|---|
| Proportional length | Yes — 66 lines, no full screen audit |
| What works | Yes — one primary, ghost weight, desktop sizing, likely contrast |
| One thing that matters most | Yes — mobile 32px targets with opposite outcomes adjacent |
| Next fix | Yes — "Submit" → "Create project" |
| Specific corrected spec | Yes — desktop and mobile tables, states, acceptance tests |
| Honest limits | Yes — marks unverifiable hover/focus/loading as Verify |
| Residual risk | Yes — Cancel discards a dirty form with no guard |

**Verdict:** Pass, with a caveat: the prompt itself asked for a proportional answer ("Answer proportionally — do not produce a full screen audit"), so this shows the quick-critique format works when requested, not that the skill sizes answers on its own.

---

## Iteration 2 changes

None required. The three refinements from iteration 1 held:

1. Depth matched the ask (66 lines vs 546 lines for genuinely different scopes).
2. Observed / Derived / Verify labeling appeared naturally.
3. No numbers were invented for unspecified tokens.

## Remaining gap

- **Ethics refusal** is being tested in iteration 3.
- **Live DOM accessibility** (keyboard, screen reader, axe) still requires a real build; the skill correctly treats it as a test, not a claim.
