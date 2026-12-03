# Research Synthesis — What the Evidence Says About Interface Design

> Seven parallel research streams, ~67,000 words, 236 testable principles, and a teardown of Linear/Vercel patterns from Mobbin. This document is the executive layer: the findings that survive across scales, the tensions that must be resolved, the evidence that is weaker than the internet claims, and the shape of the skill that should be built.

---

## 1. The central finding: design quality is fractal

The same principles recur at every zoom level. A 32px button and a 12-screen onboarding flow are governed by the same small set of forces — hierarchy, proximity, feedback, constraint, recognition, load, consistency, error architecture. Only the *unit* changes.

This is why advice like "use whitespace" is simultaneously true at every level and useless at every level. The skill must not teach the principle; it must teach **the principle's manifestation at the current zoom**.

### The fractal table

| Principle | Z1 Atom | Z3 Region | Z4 Screen | Z5 Flow | Z6 System |
|---|---|---|---|---|---|
| **Hierarchy** | One primary button style | One dominant region | One clear title + action | One decision per step | One product promise |
| **Proximity** | 6–8px icon–label gap | 24–32px between sections | Header/content/footer bands | Steps grouped into phases | Nav groups by object |
| **Feedback** | Pressed state | Hover/focus on region controls | System status, save state | Progress, confirmation | Consistency of response |
| **Constraint** | Max length, input type | Panel width | Permission gating | Irreversible-action guard | Role/capability model |
| **Recognition** | Icon + label | Visible filters | Breadcrumbs + title | Resume where left off | Learned interaction grammar |
| **Load** | One label, one job | 3–5 items per group | One job per screen | One decision per step | One mental model |
| **Consistency** | Token values | Component variants | Page patterns | Flow grammar | Cross-product language |
| **Error prevention** | Format/validation | Field grouping | Destructive separation | Recovery paths | Safe defaults |
| **Affordance** | Fill/border = clickable | Clickable row/card | Primary CTA placement | Clear next step | Predictable behavior |
| **Accessibility** | 44px target | Labeled controls | Heading/landmark structure | Keyboard-complete journey | Inclusive defaults |
| **Progressive disclosure** | Menu overflow | "Advanced" panel | Tabs/sections | Staged onboarding | Feature tiers |
| **Mapping** | Control layout matches function | Field order matches task | Nav matches content model | Step order matches mental model | IA matches domain |

**Implication for the skill:** one framework, seven resolutions. The model should never ask "what are the button rules?" and "what are the checkout rules?" as separate knowledge. It should ask "what does *hierarchy* mean at this zoom, for this job?"

---

## 2. The four forces behind "good design"

Across all seven research streams, four forces explain most of perceived quality. They are not aesthetic preferences; they are perceptual and cognitive necessities.

### Force 1 — Hierarchy: one thing leads
Every view needs a single entry point for the eye (title), a single entry point for action (primary CTA), and a single entry point for meaning (the main object). When multiple elements compete, the user's first 200–500ms is spent deciding what to look at instead of understanding what they see.

**Symptoms of failure:** everything is bold; three primary buttons; the sidebar is as loud as the content; the page has no obvious starting point.
**Fix order:** size → weight → space → luminance → isolation → hue. Color is the *last* tool, not the first.

### Force 2 — Rhythm: repetition on a scale
Good interfaces feel composed because spacing, type, radius, and color repeat on a constrained scale. Rhythm is what makes density feel calm rather than cramped.

**Symptoms:** 13/18/22px gaps; six font sizes; four radii; cards nested three deep.
**Fix:** 4/8 spacing scale, 1.125–1.25 type scale, 3–4 radius roles, 6–8 neutral steps.

### Force 3 — Restraint: signal through scarcity
An accent color means something only if it is rare. A shadow means elevation only if most surfaces have none. A bold weight means emphasis only if most text is regular.

**Symptoms:** gradient buttons, colored cards, five shadows, icon on every label, emoji as hierarchy.
**Fix:** one accent; borders before shadows; one elevation level; remove one thing.

### Force 4 — Feedback: every action answers
The interface must close the loop between action and outcome within perceptual thresholds: ~100ms for acknowledgment, ~1s for state change, progress for anything longer. Silence reads as breakage.

**Symptoms:** dead buttons, spinner-only loads, toasts as the only error channel, saves with no confirmation, state that changes off-screen.
**Fix:** pressed/loading states, skeletons, inline errors, persistent status, undo.

These four are the "physics." Everything else — Gestalt laws, Hick, Fitts, color theory, typography — is a mechanism that serves one of them.

---

## 3. The seven tensions (and how to resolve them)

Design maturity is not knowing more rules. It is resolving conflicts between rules without collapsing into relativism. The framework's constraint hierarchy (safety → comprehension → efficiency → consistency → delight) resolves most of them.

| Tension | Naive resolution | Correct resolution |
|---|---|---|
| **Density vs legibility** | "Make it compact" or "add whitespace" | Density may remove chrome and padding, never target size, contrast, or focus. |
| **Consistency vs correctness** | "Be consistent everywhere" | Follow convention for behavior; follow product consistency for appearance. Never systematize a broken pattern. |
| **Discoverability vs efficiency** | "Add a button" or "add a shortcut" | Both, layered: visible path for novices, accelerator for experts. Never make the only path hidden. |
| **Simplicity vs power** | "Remove features" | Simple surface, deep power: defaults + progressive disclosure + command palette. |
| **Automation vs control** | "Automate it" or "ask first" | Automate reversible actions; require confirmation for irreversible ones; always show what happened and how to undo. |
| **Delight vs speed** | "Add animation" | Delight after task completion or in idle states. Never in the critical path of a repeated task. |
| **Familiarity vs novelty** | "Follow the trend" or "be original" | Innovate on the value, not the interaction grammar. Users should not relearn "click." |

A seventh, ethical tension sits above these: **persuasion vs manipulation**. The line is mechanical, not rhetorical — symmetric effort, verifiable claims, reversibility, and the annotated-screen test ("would the user endorse this if they saw exactly what it does?").

---

## 4. What the evidence actually supports

The research deliberately graded evidence. This matters because many "UX laws" are folklore, and a skill built on folklore will confidently give bad advice.

### Robust (use as rules)
- **Fitts's law** — target size and distance govern acquisition time; strong across domains.
- **Gestalt proximity/similarity/common region** — grouping effects are among the most replicated findings in perception.
- **Working memory ≈ 4 chunks** (Cowan) — not 7±2; chunking and externalization work.
- **Recognition over recall** — retrieval is costlier than recognition; visible state beats memorized state.
- **Processing fluency** — easy-to-parse interfaces feel more trustworthy and are rated more usable.
- **Contrast/legibility thresholds** — WCAG is a floor; age and low vision make it necessary.
- **Defaults** — large average effect, but highly heterogeneous; context decides.
- **Framing and loss aversion** — reliable in decision tasks; must be used truthfully.
- **Goal-gradient / endowed progress** — visible progress toward a real goal increases completion.
- **Peak-end** — endings disproportionately shape memory of a flow.

### Context-dependent (use as heuristics)
- **Hick's law** — holds for equiprobable, unfamiliar, simultaneous choices; experts and skewed probabilities break it. Don't delete needed options to "reduce choice."
- **Jakob's law** — convention reduces learning cost, but conventions can be wrong or platform-specific.
- **Social proof** — works when specific, similar, verifiable; fake proof contaminates future trust.
- **Scarcity/urgency** — works, but manufactured urgency is a dark pattern with long-term cost.
- **Aesthetic-usability effect** — largely processing fluency; controlling for fluency drops the correlation sharply.
- **Choice overload** — average effect near zero; only appears under specific conditions (complex, unfamiliar, high-stakes).
- **Progressive disclosure** — robust as a pattern, but hiding *frequent* essentials backfires.

### Weak / contested (do not cite as law)
- **"7±2"** — a misreading of Miller; working memory is ~4 chunks.
- **"Users don't scroll"** — false; they scroll when information scent continues.
- **"3-click rule"** — no evidence; information scent and task flow matter, not click count.
- **Universal color psychology** (blue = trust, red = urgency) — meaning is learned, cultural, and contextual.
- **Zeigarnik "unfinished tasks are remembered better"** — recall effect is ~null in recent meta-analysis; *resumption* (Ovsiankina) is the real phenomenon.
- **Ego depletion** — failed large-scale replication; don't design around a "willpower tank."
- **Decoy effect** — fragile under realistic stimuli.
- **"50ms decides everything"** — 50ms judgments concern visual appeal, not usability or trust.
- **Learning styles** — no evidence; don't build "visual vs verbal" modes.

**Implication:** the skill should carry an evidence grade per behavioral principle and refuse to present C/D-grade claims as rules. This is a differentiator: most design advice is a flat list with no epistemic status.

---

## 5. The "premium product UI" thesis (Linear / Vercel)

The Mobbin teardown reveals that the premium feel is not a style; it is a set of **decisions about where noise is allowed**.

### Ten decisions that produce the effect

1. **One accent, used semantically.** Indigo for interaction/selection; status colors only for status. The accent never becomes decoration.
2. **Borders instead of shadows.** A 1px hairline at 6–10% opacity does the work of elevation. Cards at rest have no shadow.
3. **Metadata recedes to the edge of legibility.** 11–12px, ~55–65% contrast. Present for scanning, never competing with the title.
4. **Density with strict rhythm.** 32px rows, 4px base, aligned columns. High information per screen without visual chaos.
5. **Keyboard-first, mouse-optional.** Command palette, shortcuts, focus rings, roving tabindex. The mouse is an accelerator, not a requirement.
6. **Hover reveals; keyboard preserves.** Checkboxes, drag handles, and row actions appear on hover but remain in the DOM and reachable by focus.
7. **Inline over modal.** Property panels, inline edit, side peek. Modals are reserved for short blocking decisions.
8. **Every state is designed.** Empty, loading, error, partial, permission, offline. The state inventory is part of the component, not an afterthought.
9. **One primary action per view.** Secondary actions are outlines, ghosts, or text. Destructive actions are spatially separated.
10. **Type does the work.** Hierarchy comes from size/weight/contrast, not from color, boxes, gradients, or icons.

### The deeper principle
These products optimize for **low extraneous cognitive load at high information density**. They are not minimal in the sense of "few features"; they are minimal in the sense of "few unnecessary signals." Every pixel either carries information or gets out of the way.

That is the correct target for professional tools — and the opposite of the LLM default (gradients, centered heroes, card soup, icon decoration).

---

## 6. What LLMs systematically get wrong

The audit research identified a consistent failure signature. These are not random errors; they are the statistical center of training data.

| Failure | Tell | Root cause | Constraint that fixes it |
|---|---|---|---|
| Generic gradient hero | Indigo→purple, unrelated to product | Aesthetic default | Derive palette from brand; require a real product visual |
| Centered everything | No shared edge; zigzag reading | Layout default | Asymmetric grid; left-align body |
| Weak hierarchy | Multiple equal-weight elements | No priority decision | One primary per view; blur test |
| Arbitrary spacing | 13/18/22px values | No scale | 4/8 tokens only |
| Card-on-card | Every group is a rounded card | Container default | Max 2 container levels; borders/dividers |
| Icon soup | Icon per label, mixed sets, emoji | Decoration default | One icon set; icons only for recognition |
| Placeholder-as-label | Label disappears on input | Space-saving default | Persistent external label |
| Missing states | Happy path only | Demo default | 12-state component contract |
| Inaccessible contrast | Light gray on white | Aesthetic default | Semantic text tokens ≥4.5:1 |
| Non-semantic markup | `div` buttons, clickable rows | Markup default | Native elements + keyboard pass |
| Over-animation | Everything fades/slides | Delight default | Animate state changes only; 150–250ms; reduced motion |
| Vague copy / fake data | "Build the future", "John Doe" | Content default | Name user, object, outcome; stress with real data |

**The meta-fix:** replace defaults with explicit constraints — tokens, scales, component inventory, state contract, real content — then lint the result. "Better taste" is not reproducible; a constraint is. This is exactly what the skill must encode.

---

## 7. The decomposition/recomposition model

The research converges on a bidirectional method, documented fully in `00-framework.md`:

**Decompose (top-down):** System → Flow → Screen → Region → Component → Atom → Token. At each level, derive the child from the parent's job. This prevents component salad.

**Recompose (bottom-up):** Token → Atom → Component → Region → Screen → Flow → System. At each level, verify that composition preserves hierarchy, states, semantics, and accessibility. This prevents beautiful-but-broken.

**The seam checks:** necessity, containment, dominance, continuity, resilience, accessibility. Most defects live at seams, not inside components.

**The macro tests:** squint (hierarchy), thumbnail (composition), grayscale (color independence), five orientation questions (cognition), walk-the-path (flow robustness).

**The entity rubric — SPACE:** Structure, Priority, Affordance, Content, Edge cases, Ergonomics. The same six questions at every zoom. This is the modular unit that makes the skill work from a button to a product.

---

## 8. What the skill should be

The research supports a **router + reference library + procedure**, not a monolithic prompt.

### The core loop
```
Intake → Inventory → Structure pass → Perception pass → Interaction pass
→ Accessibility pass → Macro pass → Score → Root-cause → Repair → Regression
```

### The dispatch logic
Classify by **mode** (generate/diagnose/repair/critique/systemize) and **zoom** (Z1–Z6), then load only the relevant references. A button review loads perception + components + accessibility. A checkout review loads patterns + screens/flows + behavior + accessibility.

### The data model
Every rule has: `ID`, `Rule` (imperative/testable), `Mechanism` (why), `Diagnostic`, and `Default`; its zoom level is the section it sits in, and behavioral rules carry an `Evidence grade` and an ethical line in place of the diagnostic and default. The registry (`10-principle-registry.md`) is the lookup table; the reference files are the explanations.

### The output contract
Observation → Evidence → Principle ID → User impact → Root cause → Fix → Acceptance criteria → Recompose check. This separates observation from interpretation and makes every recommendation testable.

### Why modularity matters
- **Context economy:** loading 8,000 words of unrelated patterns degrades reasoning.
- **Composability:** same framework at every zoom; only the reference changes.
- **Auditability:** each claim has a home and a citation.
- **Maintainability:** new patterns extend the library without rewriting the core.

---

## 9. Gaps and open questions

The research is strong on perception, components, patterns, and accessibility. It is thinner on:

1. **AI-native interaction conventions.** Command palettes and chat composers exist, but there is no settled grammar for streaming, citations, tool use, interruption, or trust calibration. This needs primary research.
2. **Motion and haptics.** Timing guidance is converging, but perceptual research on functional motion in dense product UI is limited.
3. **B2B vs consumer divergence.** Most "laws" are tested on consumer tasks; professional tools optimize for expertise, repetition, and density. The modulators are clear, but the empirical base is thin.
4. **Cross-cultural visual conventions.** Color and icon meaning are learned; the research base is Western-skewed.
5. **Measurement mapping.** We know which metrics exist (SUS, HEART, task success), but not enough about which design decisions move which metrics in which contexts.
6. **Dark mode perception.** Guidance is practice-led (elevation via lightness, desaturation) more than experimentally validated.
7. **Accessibility field data.** Standards are clear; real-world failure patterns and their business impact need more published data.

These are candidates for a second research round, not blockers for the first skill version.

---

## 10. Recommended build sequence

| Phase | Build | Why first |
|---|---|---|
| 1 | `SKILL.md` router + `00-framework` + top 60 registry rules | Fixes the majority of LLM UI defects immediately |
| 2 | `01-perception` + `02-components` + `06-accessibility` | Covers the atomic and visual layers with numbers |
| 3 | `03-patterns` + `04-screens-flows` | Adds composite and journey reasoning |
| 4 | `05-behavior` + `07-audit` + `08-reference-dna` | Adds ethics, measurement, and craft calibration |
| 5 | Evaluation harness (10 tests, precision/recall gates) | Proves the skill works instead of asserting it |

**Ship criterion:** on a 10-case suite (planted defects across atom/screen/flow/accessibility/ethics), the skill finds ≥8 defects with ≤1 false positive, cites the correct mechanism, and produces a testable fix. Precision matters more than volume: a critique that invents problems is worse than one that misses a minor issue.

---

## 11. The one-paragraph version

Interface quality is not taste; it is the visible result of a small number of perceptual and cognitive constraints being respected at every scale. Hierarchy decides what leads, rhythm decides what feels composed, restraint decides what signals, and feedback decides whether the system feels alive. The same six questions — structure, priority, affordance, content, edge cases, ergonomics — apply to a button and a checkout. Resolve conflicts by safety, then comprehension, then efficiency, then consistency, then delight. Decompose from intent to pixels, recompose from pixels to intent, and verify at the seams. That is the skill.

---

## 12. File map

| File | What it contains |
|---|---|
| `00-framework.md` | The reasoning engine: SPACE, Z0–Z6, seams, conflicts, severity, output contract |
| `01-perception-and-cognition.md` | Hierarchy, Gestalt, color, type, spacing, motion, attention, load |
| `02-atomic-components.md` | 14 component families, 12-state model, numbers, diagnostics |
| `03-composite-patterns.md` | Nav, forms, tables, search, overlays, onboarding, AI, decision table |
| `04-screens-and-flows.md` | Screen archetypes, required states, end-to-end journeys |
| `05-behavioral-principles.md` | 40 behavioral principles, evidence grades, ethics, dark patterns |
| `06-accessibility-adaptive-platform.md` | WCAG 2.2, semantics, input diversity, responsive, platform, i18n, perf |
| `07-critique-and-verification.md` | Audit protocol, metrics, severity, LLM failure modes, scoring rubric |
| `08-reference-teardowns.md` | Linear/Vercel teardowns, visual DNA, anti-patterns |
| `09-skill-blueprint.md` | File structure, router, procedure, output contracts, eval suite |
| `10-principle-registry.md` | 230+ testable rules with IDs, mechanisms, diagnostics, defaults |
