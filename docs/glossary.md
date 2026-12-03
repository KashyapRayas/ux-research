# Glossary

Terms used across the research library and the skill.

---

## The method

**SPACE** — the six questions asked of every entity at every scale: **S**tructure, **P**riority, **A**ffordance, **C**ontent, **E**dge cases, **E**rgonomics.

**Zoom / Z0–Z6** — the decomposition ladder:
- **Z0** properties/tokens
- **Z1** atoms
- **Z2** components (molecules)
- **Z3** regions (organisms)
- **Z4** screens (templates)
- **Z5** flows
- **Z6** system/product

**Seam** — the boundary between two zoom levels. Most defects live there, not inside a component.

**Seam checks** — necessity, containment, dominance, continuity, resilience, accessibility.

**Constraint hierarchy** — the order used to resolve conflicting principles: safety & accessibility → comprehension → efficiency → consistency → delight.

**Macro tests** — squint (hierarchy), thumbnail (composition), grayscale (color independence), five orientation questions, walk-the-path (interrupt, error, return, repeat ×20).

**Five orientation questions** — Where am I? What can I do? What matters most? What happens if I act? How do I get back / undo?

**Finding discipline** — every finding is **Observed** (visible), **Derived** (computed from a stated value), or **Verify** (depends on behavior the artifact cannot show).

---

## Severity

- **S1 — Blocker:** task impossible, harm, data loss, inaccessible, or a misleading destructive action. Fix before ship.
- **S2 — Major:** task possible but slow, confusing, or error-prone. Fix this cycle.
- **S3 — Minor:** friction or inconsistency users work around. Fix when nearby.
- **S4 — Polish:** craft issue with no measurable task impact.

Priority: severity band first (every S1 before any S2), then Frequency × Confidence (each 1–3) within a band.

---

## Evidence grades

- **A** — robust, replicated experimental evidence.
- **B** — good evidence, context-dependent or field-dominated.
- **C** — plausible, mixed, or largely correlational.
- **D** — weak/contested; hypothesis, not rule.

---

## State contracts

**Component state contract (12):** default · hover · focus-visible · active/pressed · selected · disabled · loading · error · success · empty · read-only · indeterminate.

**Screen state contract (8):** default · empty · loading · partial · error · success · permission-denied · offline.

---

## Principle IDs

| Prefix | Domain |
|---|---|
| `PERC` | hierarchy, attention, saliency |
| `GEST` | Gestalt grouping |
| `COLOR` | color systems, contrast, dark mode |
| `TYPE` | typography, measure, scales |
| `SPACE` | spacing, grid, density |
| `MOTION` | timing, easing, reduced motion |
| `COG` | cognitive load, memory, choice, feedback |
| `BTN` | buttons and actions |
| `INP` | inputs and form atoms |
| `SEL` | selection controls |
| `NAV` | navigation and wayfinding |
| `FORM` | form composition |
| `TBL` | tables, lists, data display |
| `SRCH` | search and filtering |
| `OVL` | modals, drawers, popovers, toasts |
| `FBK` | progress, empty, error, success |
| `SCR` | screen archetypes |
| `FLOW` | journeys and recovery |
| `A11Y` | accessibility constraints |
| `BEH` | behavioral principles |
| `CRAFT` | system coherence and polish |

---

## UX terms

**Affordance** — what an object allows you to do. **Signifier** — the perceptible cue that an affordance exists.

**Progressive disclosure** — showing the common path first, revealing advanced capability on demand.

**Information scent** — the cues (labels, previews, metadata) that let a user predict whether a path leads to their goal.

**Recognition over recall** — showing options and state rather than requiring memory.

**Optimistic UI** — applying a change immediately and rolling back if the server rejects it.

**Skeleton** — a placeholder that mirrors the shape of incoming content, preserving layout and reducing perceived latency.

**Peak–end rule** — experiences are remembered by their emotional peak and their ending, not their average.

**Goal gradient** — motivation rises as perceived progress toward a goal increases.

**Dark pattern** — an interface designed to steer users against their own interests: obstruction, forced action, sneaking, false urgency, confirmshaming, roach motel.

**Curb-cut effect** — an accessibility improvement that benefits everyone.

---

## Reference products

**Linear dialect** — dense, low-noise, keyboard-first product UI: one accent, borders over shadows, receding metadata, 32px rows, strict 4/8 rhythm, inline editing, every state designed.

**Information density** — the amount of useful information per unit of screen area. Not the same as clutter; clutter is information without hierarchy.
