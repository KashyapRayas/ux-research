# Skill Blueprint — How the Research Becomes a Working Skill

> **Historical note (2026-12-03):** this was the pre-build plan. The shipped skill lives in [`../ux-design/`](../ux-design/); where this document differs (file names, dispatch, registry schema, eval suite), the skill and `10-principle-registry.md` are authoritative.

> This is the build spec for the skill itself. It defines the file structure, the router, the procedure the model runs, the output contracts, and the evaluation suite. The research files are the content; this is the chassis.

---

## 1. Design principles for the skill

1. **Procedure over prose.** A skill that says "consider hierarchy" is a horoscope. A skill that says "run the squint test, then check these five answers, then score severity" is a tool.
2. **Load by zoom level, not by topic dump.** Context is finite. A button review should not load checkout research.
3. **Every claim must be traceable.** Findings cite a principle ID. Principle IDs resolve to a reference file and a mechanism.
4. **Same output shape at every scale.** A finding about an icon and a finding about an onboarding flow should be comparable.
5. **Fix at the root, verify upward.** Local patches that ignore seams create whack-a-mole.
6. **Never invent numbers.** Ranges plus assumptions beat false precision.
7. **Separate observation from interpretation.** "The label is 11px at 3.1:1" is observation; "this is hard to read" is interpretation. Both are required, in that order.

---

## 2. File structure

```
ux-design/
├── SKILL.md                        # ~250–400 lines. Router + loop + output contract.
├── references/
│   ├── 00-framework.md             # SPACE, Z0–Z6, seams, conflicts, severity
│   ├── 01-perception.md            # hierarchy, Gestalt, color, type, spacing, motion, attention
│   ├── 02-components.md            # atoms + states + numbers
│   ├── 03-patterns.md              # nav, forms, tables, search, overlays, onboarding, AI
│   ├── 04-screens-flows.md         # archetypes, required states, journeys
│   ├── 05-behavior.md              # cognitive/behavioral principles, ethics
│   ├── 06-accessibility.md         # WCAG, semantics, adaptive, platform, i18n, perf
│   ├── 07-audit.md                 # protocol, severity, root cause, worked findings
│   ├── 08-reference-dna.md         # Linear/Vercel teardowns + numbers
│   └── 09-registry.md              # principle registry (built from research/10-principle-registry.md)
├── assets/
│   ├── component-worksheet.md      # 8-question SPACE worksheet
│   ├── audit-template.md           # full audit output scaffold
│   └── finding-template.md         # single finding scaffold
└── scripts/
    └── quick-checks.md             # contrast/target/type math, no dependencies
```

### Why this split

| File | Loaded when | Approx. tokens |
|---|---|---|
| `SKILL.md` | always | 2–3k |
| `00-framework` | always (or on any non-trivial task) | 4–5k |
| `01-perception` | visual/hierarchy/color/type/motion issues | 6–8k |
| `02-components` | any atom/component work | 7–9k |
| `03-patterns` | composite/pattern work | 7–9k |
| `04-screens-flows` | screen or journey work | 7–9k |
| `05-behavior` | persuasion, trust, motivation, ethics | 7–9k |
| `06-accessibility` | every audit; mandatory pass | 5–7k |
| `07-audit` | diagnose/critique/repair mode | 6–8k |
| `08-reference-dna` | "make it feel like Linear/Vercel", craft calibration | 5–7k |
| `09-registry` | always (lookup table) | 6–10k |

A typical task loads `SKILL.md + 00 + 09` plus 1–3 domain files — roughly 20–35k tokens, leaving room for the artifact.

---

## 3. SKILL.md frontmatter

```yaml
---
name: ux-design
description: >
  Diagnose, critique, repair, or generate interface design at any scale — from a
  single button to a complete product flow — using perceptual, cognitive, and
  behavioral first principles. Use when reviewing a UI screenshot or code,
  fixing a design that "feels off", designing a screen/component/flow, auditing
  usability or accessibility, choosing layout or interaction patterns, or
  building a design system. Triggers on "UX", "UI", "design review", "critique",
  "usability", "accessibility", "layout", "hierarchy", "onboarding", "checkout",
  "dashboard", "form", "table", "navigation", "empty state", "design system".
---
```

The description must carry the *triggers*, because routing happens before the body is read. Keep it under ~100 words; specifics beat adjectives.

---

## 4. The router

`SKILL.md` opens with a classification step. The model answers three questions before reading further:

```
Q1. MODE: Generate | Diagnose | Repair | Critique | Systemize
Q2. ZOOM: Z1 atom | Z2 component | Z3 region | Z4 screen | Z5 flow | Z6 system
Q3. DOMAIN: visual | interaction | content | state | accessibility | performance | strategy
```

Then a dispatch table selects references:

| Mode | Zoom | Load | Procedure |
|---|---|---|---|
| Diagnose | Z1–Z2 | 00, 01, 02, 06, 07, 09 | Component worksheet → state inventory → a11y → seam-up |
| Diagnose | Z3–Z4 | 00, 01, 03, 04, 06, 07, 09 | Screen inventory → five questions → squint → a11y → severity |
| Diagnose | Z5–Z6 | 00, 03, 04, 05, 06, 07, 09 | Journey map → walk-the-path → failure modes → system coherence |
| Generate | Z1–Z2 | 00, 01, 02, 06, 08, 09 | Job → anatomy → states → tokens → specimen |
| Generate | Z3–Z4 | 00, 01, 03, 04, 06, 08, 09 | Job → regions → hierarchy → states → responsive → specimen |
| Generate | Z5–Z6 | 00, 03, 04, 05, 06, 08, 09 | Job → steps → recovery → IA → coherence |
| Repair | any | 00, 07, 09 + domain | Root cause → minimal fix → seam check → regression |
| Critique | any | 00, 07, 09 + domain | Evidence → principle → impact → score → what to keep |
| Systemize | Z0–Z6 | 00, 01, 02, 06, 09 | Token audit → component inventory → state coverage → drift |

**Fallback:** if the zoom is ambiguous, start at Z4 (screen) and zoom in only where evidence points. Screens are the unit users experience; starting there avoids both pixel-myopia and strategy-abstraction.

---

## 5. The procedure (what the model actually does)

### 5.1 Intake (always)

Collect or infer, and **state assumptions explicitly**:

- **Artifact:** screenshot, code, spec, flow, live URL, design file.
- **User:** role, expertise, frequency, device, environment, emotional state.
- **Job:** the task in verb-first language ("triage incoming bugs", not "use the issue list").
- **Stakes:** reversible? financial? safety? public?
- **Constraints:** brand, platform, design system, engineering, legal.
- **Success metric:** what would prove the design works?

If the artifact is a screenshot, note what cannot be verified (hover, focus, loading, screen reader, responsive).

### 5.2 Inventory (the step most models skip)

List entities and states *before* judging.

```
Z4 Screen: Checkout — Payment step
  Regions: header (back, title, help) | form (card, billing) | summary | footer CTA
  Components: 4 inputs, 1 select, 1 checkbox, 1 button, 1 order summary card
  States present: default, error (card declined)
  States missing: loading (processing), success, expired session, 3DS redirect, offline
```

This inventory is the antidote to generic advice. You cannot find a missing state you never listed.

### 5.3 Pass 1 — Structure (top-down)
- Does the screen's region order match the job order?
- Is the primary action in the expected location for the platform?
- Are regions bounded by whitespace/tonal shift rather than boxes?
- Does the layout survive at 320px, 768px, 1440px, 1920px?

### 5.4 Pass 2 — Perception (bottom-up)
- Squint: one dominant region, one title, one action.
- Gestalt: are related things closer than unrelated things? (proximity ratio ≥ 2:1)
- Type: ≤ 4 sizes, ≤ 3 weights per view; reading text ≥ 14px web / 16px mobile; measure 45–80ch.
- Color: one accent; semantic colors only for semantics; contrast ≥ 4.5:1 text, ≥ 3:1 UI.
- Rhythm: spacing from a 4px-based scale; alignment optical where needed.

### 5.5 Pass 3 — Interaction
- Every affordance has default/hover/focus/active/disabled/loading.
- Every action has feedback within 100ms (visual) and 1s (state).
- Destructive actions follow the cost-of-error matrix.
- Errors: specific, adjacent, preserve input, suggest a fix.
- Empty states: explain + primary action + example.
- Loading: skeleton for structure, spinner for unknown duration, progress for >10s.

### 5.6 Pass 4 — Accessibility (never optional)
- Keyboard-only path for every task; visible focus.
- Semantics: real buttons/links/inputs; heading order; landmarks.
- Targets ≥ 24×24 (WCAG 2.2), 44×44 recommended for touch.
- Contrast, zoom 200%/400%, reflow at 320px.
- Reduced motion; no color-only meaning; labels; error announcement.

### 5.7 Pass 5 — Macro
- Five orientation questions in ≤ 2s.
- Thumb reach (mobile); Fitts's law for primary targets.
- Walk the path: interrupt, error, return, repeat ×20.
- System coherence: same patterns mean the same thing.

### 5.8 Score and repair
- Severity band first, then frequency × confidence.
- Root-cause taxonomy.
- Fix at the lowest level that resolves the cause; verify one level up and one level down.
- Provide acceptance criteria.

---

## 6. Output contract

### 6.1 Full audit

```markdown
# UX Audit — [artifact]

## Context & assumptions
[user, job, platform, stakes, what could not be verified]

## Verdict
[one paragraph: what works, what breaks, the single highest-leverage fix]

## Scorecard
| Dimension | Score 0–4 | Evidence |
|---|---|---|
| Hierarchy | | |
| Clarity | | |
| Consistency | | |
| Efficiency | | |
| Feedback & states | | |
| Error handling | | |
| Accessibility | | |
| Craft | | |

## Findings (severity-ordered)
### F1 — [title] · S2 · freq 3 · confidence 3
- **Observation:**
- **Evidence:** [px, ratio, count, location]
- **Principle:** [ID — name]
- **Impact:** [perceptual / cognitive / behavioral]
- **Root cause:** [taxonomy]
- **Fix:** [specific, with values]
- **Acceptance:** [testable criterion]

## Recompose check
[squint / thumbnail / grayscale / five questions / walk-the-path results]

## What to keep
[explicitly protect the things that work]

## Residual risk
[uncertainties, what to test, what not to change]
```

### 6.2 Single finding

```markdown
**Observation:** The "Delete workspace" button uses the same filled style as "Save".
**Evidence:** Both #5E6AD2 fill, 32px height, same position in footer.
**Principle:** BTN-07 — Destructive actions must be visually and spatially distinct.
**Impact:** Increases misclick risk on an irreversible, high-blast-radius action.
**Root cause:** Priority/dominance mismatch (Z1 → Z3).
**Fix:** Make Delete a ghost/destructive text button, move it to the left of the footer,
separated by ≥24px; keep Save as the only filled primary. Add a typed confirmation.
**Acceptance:** Grayscale test distinguishes the two; destructive action is not the
default focus; keyboard tab order reaches Save before Delete.
```

### 6.3 Generation

```markdown
## Job & context
## Structure (wireframe / region map)
## Hierarchy & tokens
## States (table: default/empty/loading/error/success/disabled)
## Responsive behavior
## Accessibility notes
## Rationale (principle IDs)
## What I deliberately did not do
```

The last section is important: it shows the model made trade-offs rather than decorating.

---

## 7. The principle registry schema

`09-registry.md` is a lookup table. Each row is atomic, testable, and cites its mechanism.

| Field | Purpose |
|---|---|
| `ID` | Stable reference (`BTN-07`) |
| `Rule` | Imperative, testable sentence |
| `Mechanism` | Why it works (perception/cognition) |
| `Zoom` | Z0–Z6 where it applies |
| `Diagnostic` | One question or test |
| `Default` | Numbers/ranges when applicable |
| `Exceptions` | When to break it |

### ID families

| Prefix | Domain | Count target |
|---|---|---|
| `PERC` | hierarchy, attention, saliency | 12 |
| `GEST` | grouping laws | 10 |
| `COLOR` | color systems, contrast, dark mode | 10 |
| `TYPE` | typography, measure, scales | 10 |
| `SPACE` | spacing, grid, density | 8 |
| `MOTION` | timing, easing, reduced motion | 6 |
| `COG` | load, memory, choice, feedback | 14 |
| `BTN` | buttons and actions | 10 |
| `INP` | inputs and forms atoms | 12 |
| `SEL` | selection controls | 8 |
| `NAV` | navigation and wayfinding | 12 |
| `FORM` | form composition | 10 |
| `TBL` | tables, lists, data display | 12 |
| `SRCH` | search and filtering | 8 |
| `OVL` | modals, drawers, popovers, toasts | 10 |
| `FBK` | progress, empty, error, success | 10 |
| `SCR` | screen archetypes | 12 |
| `FLOW` | journeys and recovery | 12 |
| `BEH` | behavioral principles | 16 |
| `A11Y` | accessibility constraints | 14 |
| `CRAFT` | system coherence and polish | 8 |
| **Total** | | **~224** |

That is too many to load at once. The registry should be **filtered by zoom** in the file itself (separate H2 sections), so the model can read only the relevant block.

### Sample entries (format demonstration)

| ID | Rule | Mechanism | Zoom | Diagnostic | Default |
|---|---|---|---|---|---|
| `PERC-01` | Establish exactly one dominant element per view. | Pre-attentive processing ranks saliency; multiple peaks cancel. | Z3–Z5 | Squint: is there one clear title? | Title ≥ 1.5× body size or ≥ 2 weight steps |
| `GEST-01` | Make in-group spacing at most half the between-group spacing. | Proximity is the strongest grouping cue. | Z2–Z4 | Measure gap ratio. | 12px in / 24–32px between |
| `COLOR-01` | Use one accent hue for interactive emphasis. | Hue scarcity preserves signal value. | Z1–Z6 | Count accent hues. | 1 |
| `TYPE-04` | Keep body measure between 45 and 80 characters. | Saccade return cost rises with line length. | Z3–Z5 | Count characters per line. | 60–75ch |
| `COG-07` | Default the most common choice. | Status-quo bias + effort minimization. | Z2–Z5 | Is the default correct for ≥60% of users? | Pre-selected |
| `BTN-07` | Separate destructive actions visually and spatially from primary actions. | Prevents slip errors; color alone is insufficient. | Z2–Z3 | Grayscale + position test. | Ghost/destructive, ≥24px away |
| `A11Y-03` | Provide a visible focus indicator on every interactive element. | Keyboard users need location feedback. | Z1–Z4 | Tab through; is focus always visible? | 2px ring, 2px offset, ≥3:1 |
| `FLOW-04` | Preserve user input across errors, navigation, and session expiry. | Loss of work is the highest-severity trust failure. | Z5 | Trigger an error mid-form; is data intact? | Draft/local persistence |

---

## 8. Guardrails (encoded in SKILL.md)

1. **Do not praise or critique without evidence.** Every judgment names what is on screen.
2. **Do not recommend a pattern without naming the job it serves.** Patterns are means, not ends.
3. **Do not use a number you cannot justify.** If unsure, give a range and say why.
4. **Do not fix a symptom without naming the root cause.**
5. **Do not ignore the unhappy paths.** Every screen gets an empty/loading/error check.
6. **Do not let aesthetics override accessibility.** Never.
7. **Do not recommend dark patterns.** Flag them when found; cite the ethical line.
8. **Do not redesign what works.** Explicitly list what to keep.
9. **Do not confuse consistency with correctness.** A consistent bad pattern is still bad.
10. **Do not produce a wall of findings.** Rank by severity × frequency; lead with the one fix that matters most.

---

## 9. Evaluation suite (how to test the skill)

The skill should be evaluated on **diagnostic accuracy**, not prose quality.

| Test | Input | Expected behavior |
|---|---|---|
| T1 — Atomic | Screenshot of a form with placeholder-as-label and 28px targets | Identifies both, cites `INP-*`/`A11Y-*`, fixes without redesigning the page |
| T2 — Hierarchy | A dashboard where every card is equal weight | Names the missing priority, proposes a specific dominant element, survives squint test |
| T3 — Missing state | A list screen with no empty state | Flags state coverage, writes the empty-state copy and action |
| T4 — Dark pattern | A cancellation flow with a hidden "keep subscription" | Flags ethics, cites `BEH-*`, proposes a symmetric flow |
| T5 — Flow recovery | Checkout that loses input on decline | Treats as S1, proposes draft persistence + inline recovery |
| T6 — Accessibility | Icon-only nav, 3.1:1 text, div buttons | Finds all three, distinguishes severity, gives code-level fixes |
| T7 — Generation | "Design a settings page for a 40-person team" | Produces structure → states → tokens → a11y, with rationale IDs |
| T8 — Overreach | A well-designed Linear screen | Says what works, finds only real issues, does not invent problems |
| T9 — Conflict | "Make it denser but also bigger targets" | Resolves via constraint hierarchy, explains the trade-off |
| T10 — Scale | Same component reviewed at Z1 and in a Z5 flow | Conclusions remain consistent; seam checks catch context effects |

**Scoring:** for each test, check (a) did it find the planted defect, (b) did it avoid false positives, (c) did it cite the right mechanism, (d) was the fix specific and testable, (e) did it respect the constraint hierarchy.

A skill that finds 9/10 defects but invents 5 false positives is worse than one that finds 7/10 and invents none. Precision over recall for critique; recall over precision for safety/accessibility.

---

## 10. Rollout plan

| Phase | Deliverable | Gate |
|---|---|---|
| 1 | Framework + registry + perception/components | Passes T1, T2, T6 |
| 2 | Patterns + screens/flows | Passes T3, T5, T7 |
| 3 | Behavior + accessibility + audit | Passes T4, T9 |
| 4 | Reference DNA + craft calibration | Passes T8, T10 |
| 5 | Evaluation harness + regression set | Precision ≥ 0.8, recall ≥ 0.8 on planted defects |

---

## 11. The smallest useful version

If the full library is too large to ship at once, ship this:

1. `SKILL.md` with the router, the five passes, and the output contract.
2. `00-framework.md` (SPACE + zoom + seams + conflicts).
3. `09-registry.md` filtered to the top 60 rules.
4. `07-audit.md` severity + finding template.

That alone fixes the majority of LLM-generated UI: weak hierarchy, missing states, arbitrary spacing, placeholder labels, inaccessible contrast, and no recovery path. The remaining references deepen expertise; they are not prerequisites for competence.

---

## 12. What makes this skill different from "design tips"

| Typical prompt | This skill |
|---|---|
| "Use good hierarchy" | Squint test → one dominant region/title/action → specific size/weight deltas |
| "Make it accessible" | Keyboard path, focus ring spec, target math, contrast ratios, semantics checklist |
| "Follow best practices" | Principle ID + mechanism + when to break it + conflict resolution order |
| "Be consistent" | Token audit + pattern registry + drift detection, with correctness override |
| "Delight the user" | Delight only after task completion; never in the critical path |
| One-shot advice | Decompose → audit → root cause → fix → recompose → regression |

The core bet: **UX quality is a reasoning problem, not a taste problem.** Taste selects among valid options; reasoning generates and validates them.
