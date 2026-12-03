# The UX Reasoning Framework — From a Single Pixel to a Whole Product

> This is the engine. The other files are fuel: perception, components, patterns, screens, behavior, accessibility, audit.
>
> The goal is not a list of rules. It is a **decision procedure** that produces the same answer whether you are looking at a 16px icon or a 12-screen onboarding flow — and that can explain *why* the answer is right in both cases.

---

## 1. The problem this framework solves

Most UX guidance fails in one of three ways:

1. **It is a list of tips, not a model.** "Use whitespace." "Be consistent." "Reduce cognitive load." These are true and useless: they don't tell you *how much*, *where*, or *what to sacrifice when they conflict*.
2. **It only works at one scale.** Heuristics about buttons don't tell you how to structure a dashboard; journey maps don't tell you whether the focus ring is visible.
3. **It is aesthetic disguised as principle.** "Make it clean" is taste with a lab coat. It cannot be audited, taught, or reproduced by an LLM.

A usable framework needs three things:

- **A unit of analysis** that exists at every scale (the *UX entity*).
- **A decomposition ladder** that connects intent to pixels and back.
- **A conflict-resolution order** that decides what wins when principles collide.

---

## 2. First principles: what an interface actually is

An interface is a **compression of intent into perception and action**.

The user has a goal state in mind. The system has a model of the world. The interface is the narrow channel between them. Every pixel either:

- **reduces the distance** between the user's intent and the system's model (good design), or
- **adds noise** to that channel (bad design).

This yields the three questions every design decision must answer:

| Question | What it determines | Failure if unanswered |
|---|---|---|
| **What is the user trying to do?** | The job, the frequency, the stakes | You optimize the wrong thing |
| **What is the system's best guess at their next action?** | Hierarchy, defaults, primary CTA | Everything looks equally important |
| **What is the cost if we are wrong?** | Confirmation, undo, reversibility, guardrails | Either recklessness or friction |

Every principle in this library is downstream of those three. When two principles conflict, the one that better serves these three questions wins.

### The constraint hierarchy

Not all principles are equal. When they collide, resolve in this order:

1. **Safety & accessibility** — can the user perceive and operate it at all? (contrast, target size, keyboard, semantics, destructive-action protection)
2. **Comprehension** — can the user understand what this is and what will happen? (hierarchy, labeling, affordance, mental model)
3. **Efficiency** — can the user do it with minimal time and attention? (density, shortcuts, defaults, fewer steps)
4. **Consistency** — does it match what they already know? (convention, design system, repetition)
5. **Delight** — does it feel good? (motion, microcopy, craft, brand)

A lower tier **never** overrides a higher tier. Beautiful motion that hides a focus ring is wrong. A dense table that fails contrast is wrong. Consistency with a bad pattern is wrong. Delight that slows a repeated task is wrong.

This ordering is the single most important rule in the framework. It converts "it depends" into a decision.

---

## 3. The UX entity: one model at every scale

A **UX entity** is any bounded thing a user perceives or acts on. A button is an entity. A settings page is an entity. A checkout flow is an entity. The same eight questions apply to all of them.

### The SPACE rubric

| Letter | Dimension | Question |
|---|---|---|
| **S** | **Structure** | What is it made of, and how are the parts grouped and arranged? |
| **P** | **Priority** | What does the eye hit first, second, third — and does that order match the task? |
| **A** | **Affordance** | What can be done here, how is that signaled, and what happens on interaction? |
| **C** | **Content** | Are the words, numbers, defaults, and examples in the user's language and context? |
| **E** | **Edge cases** | What happens with zero data, one item, 10,000 items, long text, errors, slow networks, no permission, offline? |
| **E** | **Ergonomics** | Can a thumb, keyboard, screen reader, and low-vision user operate it comfortably? |

Run SPACE on a button and you get: anatomy (label, icon, container), priority (is it primary on this screen?), affordance (does it look clickable, what states exist?), content (verb-first label), edge cases (loading, disabled, destructive), ergonomics (44px target, 4.5:1 contrast, focus ring).

Run SPACE on a checkout flow and you get: structure (cart → address → payment → review → confirmation), priority (what must the user decide at each step?), affordance (progress, back, save), content (trust copy, price breakdown), edge cases (declined card, expired session, out-of-stock), ergonomics (mobile keyboard, autofill, screen reader).

**Same rubric. Different resolution.** That is the modularity the skill needs.

### The entity contract

Every entity also has an implicit **contract** with its parent:

- It exists to serve one job.
- It declares its priority relative to siblings.
- It exposes all states it can be in.
- It preserves the invariants of the level above (semantics, accessibility, hierarchy).

Most UX defects are **contract violations**, not aesthetic mistakes. A missing empty state is an edge-case contract violation. A ghost button that is the only path forward is a priority contract violation. A div that acts like a button is an accessibility contract violation.

---

## 4. The decomposition ladder (Z0–Z6)

Design can be sliced at seven zoom levels. Each level has a different unit, a different question, and a different failure mode.

| Zoom | Level | Unit | Core question | Typical defect |
|---|---|---|---|---|
| **Z0** | Properties | Tokens: color, space, type, radius, shadow, duration | Is the raw material consistent and legible? | Off-grid spacing, 12 shades of gray, 3 blues |
| **Z1** | Atoms | Button, input, icon, label, badge, checkbox | Does it afford its function and cover every state? | Placeholder-as-label, no focus state, 28px target |
| **Z2** | Components | Search field, form group, menu, card, table row, toast | Do the atoms compose into one clear job? | Label detached from input, menu with 20 flat items |
| **Z3** | Regions | Header, sidebar, content column, property panel, footer, empty state | Is the region's priority obvious and its boundary clean? | Sidebar and content at equal weight; no primary action |
| **Z4** | Screens | List, detail, settings, dashboard, auth, checkout, onboarding | Can the user answer the five orientation questions? | No empty state; three competing CTAs; hidden filters |
| **Z5** | Flows | Create, search, invite, upgrade, recover, onboard | Does intent survive interruption, error, and return? | No save-and-resume; error loses work; dead end |
| **Z6** | System | Product + user + context + brand + platform | Is the whole coherent, learnable, and trustworthy? | Inconsistent mental models; dark patterns; drift |

**Two directions of travel**

- **Analytic (top-down): Z6 → Z0.** Start from the user's job and the product's promise. Derive what screens must exist, what regions each screen needs, what components each region needs, and what properties each component needs. This prevents "component salad" — pretty parts with no job.
- **Synthetic (bottom-up): Z0 → Z6.** Start from tokens and atoms. Verify that each composition preserves legibility, hierarchy, states, and accessibility. This prevents "beautiful mockup, broken product."

**The design is done when the two directions agree.** If the top-down intent says "this screen is for fast triage" but the bottom-up pixels produce 56px rows and three accent colors, the design is not done — regardless of how good it looks.

### The compression test

At every level, ask: **does this entity earn its complexity?**

- Can it be explained in one sentence?
- Does every element serve the job, or is something decorative/legacy?
- If you removed it, would the user notice? (If no, remove it.)
- If you removed it, would the job still be possible? (If no, it is essential.)

This is Tesler's law in practice: complexity is conserved. The question is only *where* it lives — in the interface, in the system, or in the user's head. Good design pushes it into the system.

---

## 5. The seam checks (how levels connect)

Every defect lives at a seam between two levels. Run these six checks at each boundary.

| Seam check | Question | Example failure |
|---|---|---|
| **Necessity** | Does the child earn its existence, or is it inherited habit? | A modal for a one-field edit |
| **Containment** | Is the child scoped by the parent's intent, or does it exceed it? | A settings page that also does onboarding |
| **Dominance** | Does the child's visual weight match the parent's priority? | Secondary action styled as primary |
| **Continuity** | Does the same pattern mean the same thing across siblings? | "Cancel" clears in one modal, closes in another |
| **Resilience** | Are states and edge cases preserved as you compose upward? | Empty state designed, loading state forgotten |
| **Accessibility** | Are semantics, targets, contrast, and keyboard paths preserved? | A clickable card that is not focusable |

### The "one level up" rule

When you find a defect at Z1 (say, a low-contrast label), do not fix only the label. Ask:

- **One level up (Z2):** is the label correctly associated with its input?
- **One level up (Z3):** is the field in the right group, with the right priority?
- **One level up (Z4):** is the form's save model clear on this screen?
- **One level up (Z5):** does the error recover without losing the user's work?

A local fix that ignores the seam will reappear as a different symptom. The skill must always **fix at the lowest level that resolves the root cause, then verify upward.**

---

## 6. The macro verification: five distances

Micro reasoning can produce a locally perfect screen that fails as a whole. Verify at five distances.

### 6.1 The squint test (perceptual hierarchy)
Blur the screen 8–12px (or step back 2m). You should still see:
1. One dominant region (the content).
2. One dominant element per region (the title).
3. One dominant action (the primary CTA).
4. Clear grouping (sections don't merge).

If everything is equally fuzzy, there is no hierarchy. If the chrome is as dark as the content, the frame is competing.

### 6.2 The thumbnail test (composition)
Shrink to 25%. Check:
- Is the layout balanced, or is one corner heavy?
- Is the density even, or are there awkward gaps/clumps?
- Does the page have a clear top/middle/bottom rhythm?
- Does it look like the same product as the other screens?

### 6.3 The grayscale test (color independence)
Desaturate. Check:
- Is hierarchy preserved without hue?
- Are statuses distinguishable by icon/label, not color alone?
- Do disabled and enabled states differ by more than color?

### 6.4 The five orientation questions (screen-level cognition)
On arrival, can the user answer:
1. **Where am I?** (title, breadcrumb, nav state)
2. **What can I do here?** (primary action, affordances)
3. **What matters most?** (hierarchy, defaults)
4. **What happens if I act?** (labels, consequences, reversibility)
5. **How do I get back / undo?** (back, cancel, escape, undo)

If any answer takes more than ~2 seconds, the screen has a wayfinding defect.

### 6.5 The walk-the-path test (flow-level)
Simulate the real task, not the happy path:
- Interrupt it (close the tab, lose signal, get a phone call).
- Introduce an error (wrong input, declined card, permission denied).
- Return later (does state persist? is it obvious where they left off?).
- Do it 20 times (is the repeated path efficient, or does it force ceremony?).
- Do it on a phone, one-handed, in bright light.

A flow is only as good as its worst recovery path.

---

## 7. The context modulators (why "it depends" is answerable)

Every principle is conditional on context. Instead of vague "it depends," name the variables:

| Variable | Spectrum | What it changes |
|---|---|---|
| **Frequency** | Once vs hourly | Onboarding vs shortcuts; explicit vs implicit |
| **Expertise** | Novice vs expert vs mixed | Labels vs icons; guidance vs density |
| **Risk** | Reversible vs irreversible | Instant apply vs confirm; undo vs modal |
| **Stakes** | Casual vs financial/legal/safety | Speed vs verification; defaults vs explicit choice |
| **Device** | Desktop vs mobile vs tablet | Density, reach, hover, keyboard |
| **Input** | Mouse, keyboard, touch, voice, switch | Target size, focus model, gestures |
| **Environment** | Office, mobile, on-call, noisy, bright sun | Contrast, motion, interruption tolerance |
| **Content** | Short/long, structured/unstructured, media | Layout, measure, truncation, preview |
| **Data volume** | 0, 1, 10, 1k, 1M | Empty state, pagination, virtualization, aggregation |
| **User state** | Focused, interrupted, anxious, exploratory | Progressive disclosure, reassurance, save points |
| **Domain convention** | Regulated, creative, technical, consumer | How much to innovate vs follow Jakob's law |

**Rule of thumb:** the more frequent and reversible the action, the more you optimize for speed and density. The rarer and more consequential, the more you optimize for clarity and confirmation.

### The cost-of-error matrix

| | Low blast radius | High blast radius |
|---|---|---|
| **Reversible** | Act immediately, offer undo | Act, but make undo prominent |
| **Irreversible** | Confirm inline, name the consequence | Require explicit confirmation + typed/strong intent |

This single matrix resolves most debates about modals, toasts, and confirmation dialogs.

---

## 8. Principle conflict resolution

Principles are constraints, not commands. Here are the recurring collisions and their resolutions.

| Conflict | Resolution |
|---|---|
| **Consistency vs. convention** | Follow platform convention for *behavior* (back, scroll, keyboard); follow product consistency for *appearance*. Never be consistent with a broken pattern. |
| **Density vs. accessibility** | Density may reduce padding and chrome, never target size, contrast, or focus visibility. |
| **Discoverability vs. efficiency** | Always show the path for the novice; accelerate it for the expert. Never make the only path a hidden shortcut. |
| **Aesthetics vs. clarity** | Aesthetics may add emphasis, never subtract legibility. If it looks better but reads worse, it is worse. |
| **Delight vs. speed** | Delight belongs after task completion or in idle states. Never in the critical path of a repeated task. |
| **Choice vs. paralysis** | Default the common case; progressively disclose the rest. Fewer visible options, not fewer capabilities. |
| **Feedback vs. interruption** | Inline/passive first. Interrupt only when the consequence is high and the timing is right. |
| **Automation vs. control** | Automate reversible actions; require confirmation for irreversible ones. Always show what the system did and how to undo it. |
| **Simplicity vs. power** | Simple surface, powerful depth. Progressive disclosure, command palette, keyboard shortcuts. |
| **Novelty vs. familiarity** | Innovate on the *value*, not the *interaction grammar*. Users should not have to relearn "click." |

### The tie-breaker

When still stuck, choose the option that **reduces the user's worst-case outcome**, not the one that improves the average case. Trust is asymmetric: one catastrophic failure outweighs ten smooth successes.

---

## 9. The audit loop (how the skill should behave)

A skill that only generates is half a skill. It must also diagnose and repair. The loop:

```
INTAKE
  ↓  What is the artifact? (screenshot, code, flow, spec)
  ↓  Who is the user, what is the job, what is the context?
SCOPE
  ↓  Which zoom levels are in play? (Z0–Z6)
  ↓  Which SPACE dimensions are at risk?
INVENTORY
  ↓  List every entity at each level. Name them.
  ↓  List every state each entity can be in.
PASS 1 — STRUCTURE (top-down)
  ↓  Does the layout follow the job? Are regions prioritized?
PASS 2 — PERCEPTION (bottom-up)
  ↓  Hierarchy, grouping, contrast, type, rhythm.
PASS 3 — INTERACTION
  ↓  Affordances, feedback, states, errors, recovery.
PASS 4 — ACCESSIBILITY
  ↓  Keyboard, semantics, targets, contrast, motion, zoom.
PASS 5 — MACRO
  ↓  Squint, thumbnail, grayscale, five questions, walk the path.
SCORE
  ↓  Severity × frequency × confidence. Root-cause taxonomy.
REPAIR
  ↓  Fix at the lowest level that resolves the cause; verify upward.
REGRESSION
  ↓  Re-run the seams and macro tests. Did the fix break a sibling?
```

### Severity model

| Severity | Definition | Action |
|---|---|---|
| **S1 — Blocker** | User cannot complete the task, or is harmed (data loss, inaccessible, misleading destructive action) | Fix before ship |
| **S2 — Major** | Task is possible but slow, confusing, or error-prone; significant drop-off | Fix this cycle |
| **S3 — Minor** | Friction or inconsistency that a user notices but works around | Fix when nearby |
| **S4 — Polish** | Craft issue with no measurable task impact | Batch/opportunistic |

Score each finding: **Severity × Frequency × Confidence (1–3 each)**. A rare S1 still outranks a frequent S4. Confidence below 2 means "investigate," not "fix."

### Root-cause taxonomy

Most teams fix symptoms. The skill should classify the cause first:

1. **Perceptual** — hierarchy, contrast, grouping, type, density.
2. **Semantic** — labels, mental model, terminology, metaphor.
3. **Interaction** — affordance, feedback, state transition, timing.
4. **Content** — missing/ambiguous copy, defaults, examples, errors.
5. **State coverage** — empty, loading, error, partial, offline, permission.
6. **System consistency** — tokens, patterns, component drift.
7. **Accessibility** — semantics, keyboard, contrast, targets, motion.
8. **Performance** — latency, layout shift, jank, perceived speed.

A defect often has two causes (e.g., "confusing form" = semantic + state coverage). Name both; fix the upstream one first.

---

## 10. Worked example: the mobile pane, decomposed

The user's original example — top / middle / bottom — is a perfect demonstration of the method.

**Top-down derivation (Z6 → Z0)**

- **Z6 — Context:** a mobile app, one-handed use, frequent short sessions, thumb-driven.
- **Z5 — Flow:** the user opens a record, scans it, takes one action, leaves. The screen is a *destination*, not a workspace.
- **Z4 — Screen:** needs identity (where am I), content (what is this), and action (what can I do). Three jobs → three regions.
- **Z3 — Regions:** top = identity + secondary actions; middle = content (largest area); bottom = primary action (thumb-reachable).
- **Z2 — Components:** title + overflow menu; scrollable content; primary button + optional secondary.
- **Z1 — Atoms:** 44px icon buttons, 20–24px title, 16px body, 48px button.
- **Z0 — Tokens:** 4/8/16/24 spacing, 1 accent, 2 surface levels, 150ms transitions.

**Why the structure is correct (psychology)**

- **Top = first fixation.** The eye enters at the top-left in LTR reading cultures; putting identity there answers "where am I?" before "what is this?" (primacy + wayfinding).
- **Middle = largest area.** Content is the reason for the screen; allocating the most space to it is a direct mapping of priority to area (proximity/dominance).
- **Bottom = thumb zone.** On a phone held one-handed, the bottom third is the easiest reach; the top corners are the hardest. Primary action belongs where the thumb rests (Fitts's law + ergonomics).
- **Top-right = secondary.** The hardest zone is reserved for infrequent actions (overflow), which is correct: high cost of reach matches low frequency.
- **Scroll in the middle only.** Fixed top and bottom create a stable frame; the content moves, the controls don't (context preservation).

**Bottom-up verification (Z0 → Z6)**

- **Z0:** are the spacing steps consistent? Is the accent used once?
- **Z1:** are the icon buttons ≥44px? Is the title legible at arm's length? Is the button's label a verb?
- **Z2:** does the header stay fixed while content scrolls? Does the button have loading/disabled states?
- **Z3:** does the content region have a clear top edge (no content hidden under the header)? Does the bottom bar respect the safe area?
- **Z4:** can the user answer the five questions in 2 seconds? Is there an empty/error state?
- **Z5:** after the action, where does the user go? Is there a back path? Is the action reversible?
- **Z6:** does this screen feel like the same product as the list screen? Same type, spacing, color, motion?

**Macro test:** squint → title, content, and one button remain. Thumb test → the primary action is reachable without regripping. Grayscale → the button still reads as primary because of fill/contrast, not just color. Walk the path → the user can leave, return, and recover.

**The insight:** the layout is not "top/middle/bottom because that's common." It is common *because* it solves three constraints simultaneously — fixation order, area allocation, and reach. The convention is the compressed memory of those constraints. That is exactly the reasoning the skill must reproduce, rather than copying the convention.

---

## 11. Skill architecture (proposed)

The research supports a **router + reference library + procedure** structure, not a single monolithic prompt.

```
ux-skill/
├── SKILL.md                     # Router: when to use, the loop, the output format
├── references/
│   ├── 00-framework.md          # This document: SPACE, ladder, seams, conflicts
│   ├── 01-perception.md         # Z0–Z1: hierarchy, Gestalt, color, type, motion
│   ├── 02-components.md         # Z1–Z2: atoms and component states
│   ├── 03-patterns.md           # Z2–Z3: navigation, forms, tables, search, overlays
│   ├── 04-screens-flows.md      # Z4–Z5: archetypes, states, end-to-end journeys
│   ├── 05-behavior.md           # Cross-cutting psychology + ethics
│   ├── 06-accessibility.md      # Constraints and adaptive design
│   ├── 07-audit.md              # Procedure, severity, worked findings
│   ├── 08-reference-dna.md      # Linear/Vercel teardowns and numbers
│   └── 09-registry.md           # The principle registry (IDs, rules, diagnostics)
├── assets/
│   ├── audit-template.md
│   ├── component-worksheet.md
│   └── finding-template.md
└── scripts/
    └── check-contrast-and-targets.md   # Optional deterministic checks
```

### How the skill should dispatch

1. **Classify the request** by zoom level and mode:
   - *Generate* (make a new screen/component/flow)
   - *Diagnose* (find what's wrong)
   - *Repair* (fix a specific defect)
   - *Critique* (explain quality with evidence)
2. **Load only the references for the levels in play.** A button review loads 00, 01, 02, 06. A checkout review loads 00, 03, 04, 05, 06.
3. **Run the loop, not a checklist.** The loop forces root-cause reasoning; the checklist is only an inventory aid.
4. **Always produce the same output shape** (see §12), so findings are comparable and actionable.
5. **Never invent numbers.** If a value is unknown, give a range and state the assumption.

### Why modular references beat a giant prompt

- **Context economy:** loading 8,000 words of unrelated patterns degrades reasoning.
- **Composability:** the same framework applies at Z1 and Z6; only the reference changes.
- **Auditability:** each claim has a home and a citation.
- **Maintainability:** new patterns extend the library without rewriting the core.

---

## 12. Output contract for the skill

Every diagnosis or design response should use the same shape:

```
1. CONTEXT
   - Artifact, user, job, platform, constraints, assumptions.

2. VERDICT
   - One sentence: what works, what breaks, what matters most.

3. FINDINGS (ordered by severity × frequency)
   For each:
   - Observation (what is there)
   - Evidence (where, with numbers)
   - Principle (ID + name)
   - User impact (cognitive/perceptual/behavioral)
   - Root cause (taxonomy)
   - Fix (specific, with values)
   - Acceptance criteria (how to verify)

4. RECOMPOSITION CHECK
   - Does the fix hold at the level above? At the level below?
   - Squint / thumbnail / grayscale / five questions / walk the path.

5. RESIDUAL RISK
   - What remains uncertain, what to test, what not to change.
```

This format is itself a UX intervention: it separates observation from interpretation, forces evidence, and makes the recommendation testable.

---

## 13. What "good" means, operationally

A design is good when:

1. **The user can act without thinking about the interface.** (Low extraneous load.)
2. **The interface's priorities match the user's priorities.** (Hierarchy = task order.)
3. **Every state is designed, including the unhappy ones.** (Resilience.)
4. **Nothing is only discoverable by accident.** (Affordance + recognition.)
5. **The cost of a mistake is proportional to its likelihood.** (Error architecture.)
6. **It works for the slowest, least precise, least sighted user.** (Accessibility as floor.)
7. **It feels like one thing, not a collection of parts.** (System coherence.)
8. **It gets out of the way when the user is fluent.** (Efficiency.)
9. **It explains itself when the user is lost.** (Feedback + recovery.)
10. **It survives real content, real data, and real interruption.** (Robustness.)

Notice that only #7 and part of #1 are aesthetic. The rest are structural. That is the point: **design quality is mostly decisions, not decoration.**

---

## 14. The one-sentence version

> Decompose every interface into entities, ask the same six questions at every scale, resolve conflicts by safety → comprehension → efficiency → consistency → delight, then recompose and verify that the whole still answers the user's five questions under real conditions.

Everything else in this library is an elaboration of that sentence.
