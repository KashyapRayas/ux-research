# Component / Entity Worksheet

Use for any bounded thing — an icon, a button, a form group, a panel, a screen, a flow. Answer in order; do not skip to visuals.

**Entity:** ______________________  **Zoom:** Z0 / Z1 / Z2 / Z3 / Z4 / Z5 / Z6

---

## 1. Job
What is the single job this entity exists to do? Write it as a verb phrase from the user's perspective.

> e.g. "Let me see which issues are mine and start the next one."

If you need two sentences, it may be two entities.

## 2. Context
- **User:** role, expertise, frequency (first time / daily / hourly)
- **Device & input:** desktop mouse, keyboard, touch, voice, switch
- **Environment:** office, mobile, on-call, bright sun, noisy
- **Stakes:** reversible / irreversible / financial / safety / public
- **Emotional state on arrival:** focused, anxious, interrupted, exploratory

## 3. Priority
Where does this rank among its siblings? What must the eye hit first, second, third? Does that order match the task order?

> If everything is rank 1, nothing is.

## 4. Anatomy
List the parts. Mark each as **essential**, **supporting**, or **decorative**.

| Part | Role | Keep? |
|---|---|---|
| | | |

## 5. Structure & grouping
- What belongs together? What must be separated?
- In-group gap vs between-group gap (target ratio ≥2:1).
- How many nesting levels? (target ≤2)
- Does it hold at 320px / 768px / 1440px / 1920px?

## 6. Affordance
- How does the user know it is interactive?
- What does hover / focus / press look like?
- Is the target ≥24×24 (44×44 touch)?
- Is there a keyboard path and a visible focus ring?
- Does it look like what it does? (button = act, link = navigate)

## 7. Content
- Label: verb-first, specific, in the user's language.
- Is there an example, unit, format hint, or default?
- What does the empty / zero / long / error copy say?
- Read it without the logo: does it still make sense?

## 8. States
Tick every state that exists; circle every state that is missing.

`default · hover · focus-visible · active · selected · disabled · loading · error · success · empty · read-only · indeterminate`

For each missing state: what does the user see, and what can they do?

## 9. Interaction
- What happens in the first 100ms after action?
- What happens if it takes 1s? 10s?
- Is it reversible? If yes, is there undo? If no, is there confirmation that names the consequence?
- Can it be done twice by accident? Is it idempotent?
- What happens on back / refresh / close / session expiry?

## 10. Edge cases
- 0 items, 1 item, 10, 10,000
- Shortest and longest realistic text
- Huge numbers, negative numbers, decimals, currencies, time zones
- Slow network, offline, partial data, permission denied
- RTL, 30–40% text expansion, 200% zoom

## 11. Accessibility
- Semantic element? Programmatic label?
- Keyboard complete, no trap, logical order?
- Contrast: text 4.5:1, UI 3:1?
- Not color-only? Reduced motion respected?
- Announced when it changes (live region)?

## 12. Seam check
- **Necessity:** does it earn its existence?
- **Containment:** is it scoped by the parent's intent?
- **Dominance:** does its weight match its priority?
- **Continuity:** does the same pattern mean the same thing elsewhere?
- **Resilience:** are states preserved as it composes upward?
- **Accessibility:** are semantics/targets preserved?

---

## Verdict

- **Keep:**
- **Fix (ranked):**
- **Remove:**
- **Test:**
