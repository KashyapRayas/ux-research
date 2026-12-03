# The Method

A short, standalone explanation of how the skill reasons. For the full version, see [`research/00-framework.md`](../research/00-framework.md).

---

## The premise

An interface compresses intent into perception and action. Every pixel either reduces the distance between what the user wants and what the system understands, or adds noise.

That gives three questions every design decision must answer:

1. **What is the user trying to do?** (job, frequency, stakes)
2. **What is the system's best guess at their next action?** (hierarchy, default, primary)
3. **What is the cost if we are wrong?** (confirmation, undo, reversibility)

Principles are downstream of those questions. When two principles conflict, the one that better serves them wins — and the constraint hierarchy decides:

> **Safety & accessibility → comprehension → efficiency → consistency → delight.**

A lower tier never overrides a higher one. Beautiful motion that hides a focus ring is wrong. A dense table that fails contrast is wrong. Consistency with a broken pattern is wrong.

---

## The unit: SPACE

Every entity — an icon, a button, a panel, a screen, a flow — answers six questions:

| | Question |
|---|---|
| **S**tructure | What is it made of, and how are the parts grouped? |
| **P**riority | What does the eye hit first, second, third — and does that match the task? |
| **A**ffordance | What can be done, how is that signaled, what happens on interaction? |
| **C**ontent | Are the words, numbers, defaults, and examples in the user's language? |
| **E**dge cases | Zero, one, 10,000, long text, error, slow network, no permission, offline? |
| **E**rgonomics | Can a thumb, keyboard, screen reader, and low-vision user operate it? |

The same rubric at every scale. That is what makes the skill modular.

---

## The scale: Z0–Z6

| Zoom | Unit | Core question |
|---|---|---|
| **Z0** | Tokens | Is the raw material consistent and legible? |
| **Z1** | Atoms | Does it afford its function and cover every state? |
| **Z2** | Components | Do the atoms compose into one clear job? |
| **Z3** | Regions | Is priority obvious and the boundary clean? |
| **Z4** | Screens | Can the user answer the five orientation questions? |
| **Z5** | Flows | Does intent survive interruption, error, and return? |
| **Z6** | System | Is the whole coherent, learnable, trustworthy? |

**Top-down** (Z6 → Z0) prevents component salad: derive each level from the job above.

**Bottom-up** (Z0 → Z6) prevents beautiful-but-broken: verify that composition preserves hierarchy, states, and accessibility.

Design is done when both directions agree.

---

## The seams

Most defects live *between* levels, not inside them. Six checks:

| Check | Question |
|---|---|
| **Necessity** | Does the child earn its existence? |
| **Containment** | Is it scoped by the parent's intent? |
| **Dominance** | Does its visual weight match its priority? |
| **Continuity** | Does the same pattern mean the same thing? |
| **Resilience** | Are states and edge cases preserved upward? |
| **Accessibility** | Are semantics, targets, contrast, and keyboard preserved? |

When you fix a defect, fix at the lowest level that resolves the root cause, then verify one level up and one level down.

---

## The context modulators

"It depends" becomes answerable when you name the variables:

- **Frequency** — once vs hourly
- **Expertise** — novice, expert, mixed
- **Risk** — reversible vs irreversible
- **Stakes** — casual vs financial/legal/safety
- **Device & input** — desktop, mobile, touch, keyboard, voice, switch
- **Environment** — office, mobile, on-call, glare
- **Content** — short/long, structured/unstructured
- **Data volume** — 0, 1, 10, 1k, 1M
- **User state** — focused, interrupted, anxious, exploratory
- **Domain convention** — regulated, creative, technical, consumer

The more frequent and reversible the action, the more you optimize for speed and density. The rarer and more consequential, the more you optimize for clarity and confirmation.

---

## The audit loop

```
INTAKE      artifact, user, job, stakes, constraints, what cannot be verified
INVENTORY   list entities and their states before judging
PASS 1      structure — does the layout follow the job?
PASS 2      perception — hierarchy, grouping, contrast, type, rhythm
PASS 3      interaction — affordances, feedback, states, recovery
PASS 4      accessibility — keyboard, semantics, targets, contrast, motion
PASS 5      macro — squint, thumbnail, grayscale, five questions, walk the path
SCORE       severity band, then frequency × confidence; root-cause taxonomy
REPAIR      lowest level that resolves the cause; verify up and down
REGRESSION  re-run the seams and macro tests
```

### Macro tests

- **Squint** — one dominant region, one title, one action.
- **Thumbnail** — composition and rhythm survive at 25%.
- **Grayscale** — hierarchy and status survive without hue.
- **Five questions** — where/what/matters/happens/leave, each in ≤2s.
- **Walk the path** — interrupt, error, return, repeat ×20.

---

## Worked example: the mobile pane

The familiar top / middle / bottom layout is correct, but not because it is common.

**Top-down derivation**
- Mobile, one-handed, short sessions → a destination screen, not a workspace.
- Three jobs: identity, content, action → three regions.
- Top: identity + secondary actions. Middle: content, largest area. Bottom: primary action, thumb-reachable.

**Why it works**
- The eye enters top-left; identity belongs there (primacy + wayfinding).
- Content is the reason for the screen; area maps to priority.
- The bottom third is the easiest reach; primary action belongs there (Fitts + ergonomics).
- Top corners are hardest; infrequent actions live there.
- Only the middle scrolls; the frame stays stable.

**Bottom-up verification**
- Tokens consistent → targets ≥44px → header fixed, content not hidden → safe area respected → five questions answerable → back path and outcome clear → same type/spacing/color as the rest of the app.

**Macro**
- Squint: title, content, one button.
- Thumb: primary action reachable without regripping.
- Grayscale: button still primary by fill, not hue.
- Walk: leave, return, recover.

The convention is the compressed memory of those constraints. Reproduce the reasoning, not the convention.

---

## What "good" means

A design is good when:

1. The user can act without thinking about the interface.
2. Its priorities match the user's priorities.
3. Every state is designed, including the unhappy ones.
4. Nothing is only discoverable by accident.
5. The cost of a mistake is proportional to its likelihood.
6. It works for the slowest, least precise, least sighted user.
7. It feels like one thing, not a collection of parts.
8. It gets out of the way when the user is fluent.
9. It explains itself when the user is lost.
10. It survives real content, real data, and real interruption.

Only #7 and part of #1 are aesthetic. The rest are structural. Design quality is mostly decisions, not decoration.
