# Research Library Index

Research base for a modular UX skill that diagnoses, critiques, repairs, and generates interface design at any scale — from a single button to a complete product flow — using perceptual, cognitive, and behavioral first principles.

**Status:** research complete; the skill built from it lives in `../ux-design/`. `09-skill-blueprint.md` documents the translation.

**Total:** ~67,000 words · 12 documents · 230+ testable principles · 7 parallel research streams · Mobbin teardowns of Linear and Vercel.

---

## Start here

1. **`00-synthesis.md`** — the executive findings: the fractal nature of design, the four forces, the seven tensions, what the evidence supports, and what LLMs get wrong.
2. **`00-framework.md`** — the reasoning engine: SPACE rubric, Z0–Z6 decomposition ladder, seam checks, conflict resolution, severity model.
3. **`10-principle-registry.md`** — the lookup table: 230+ rules with IDs, mechanisms, diagnostics, defaults.

Then go deeper by domain.

---

## Document map

| # | File | Words | Contents |
|---|---|---|---|
| 00 | `00-synthesis.md` | 3.1k | Executive summary, fractal table, four forces, seven tensions, evidence audit, premium-UI thesis, LLM failure modes, gaps |
| 00 | `00-framework.md` | 4.2k | The method: UX entity, SPACE, Z0–Z6, seam checks, macro tests, context modulators, conflict hierarchy, audit loop, worked mobile example |
| 01 | `01-perception-and-cognition.md` | 7.1k | Visual hierarchy, Gestalt, color/dark mode, typography, spacing, motion, attention, cognitive load, signal detection, folklore ledger |
| 02 | `02-atomic-components.md` | 5.5k | 14 component families as state machines: buttons, inputs, selection, dates/files, labels/validation, nav atoms, overlays, feedback, tables, icons, focus |
| 03 | `03-composite-patterns.md` | 6.8k | Navigation, forms, tables, search, settings, dashboards, lists, pagination, overlays, keyboard systems, onboarding, notifications, collaboration, AI |
| 04 | `04-screens-and-flows.md` | 6.8k | 15 screen archetypes + 8 end-to-end flows, each with structure, psychology, states, numbers, diagnostics |
| 05 | `05-behavioral-principles.md` | 7.8k | 40 behavioral principles with evidence grades, ethical use, dark-pattern inversions, regulation |
| 06 | `06-accessibility-adaptive-platform.md` | 4.6k | WCAG 2.2, semantics/AT, motor and cognitive access, responsive/container queries, platform conventions, i18n, performance |
| 07 | `07-critique-and-verification.md` | 5.8k | Audit protocol, metrics, severity, root-cause taxonomy, finding format, LLM failure modes, scoring rubric |
| 08 | `08-reference-teardowns.md` | 5.3k | Linear web/mobile, Vercel dashboard, marketing heroes, onboarding flow, shared visual DNA, 14 anti-patterns |
| 09 | `09-skill-blueprint.md` | 3.1k | Skill file structure, router, dispatch table, output contracts, registry schema, guardrails, evaluation suite |
| 10 | `10-principle-registry.md` | 6.7k | 236 rules across 21 families, each with ID, mechanism, diagnostic, and default |

---

## The ten findings that shaped the design

1. **Design quality is fractal.** Hierarchy, proximity, feedback, constraint, recognition, and load manifest identically at atom, screen, and flow scale. The skill needs one framework with seven resolutions, not seven separate rulebooks.
2. **Most "UX laws" are heuristics, not laws.** 7±2 is wrong (~4 chunks); Hick only holds for equiprobable/familiar/simultaneous choices; the 3-click rule is unsupported; Zeigarnik recall is ~null. A credible skill must grade its evidence.
3. **Four forces explain most perceived quality:** hierarchy (one thing leads), rhythm (repetition on a scale), restraint (signal through scarcity), feedback (every action answers).
4. **Conflicts are resolvable, not relativistic.** Safety → comprehension → efficiency → consistency → delight. That ordering converts "it depends" into a decision.
5. **Most defects are missing states, not wrong colors.** The 12-state component contract and the six-state screen contract catch more real problems than aesthetic critique.
6. **Premium product UI is a noise policy.** One accent, borders over shadows, receding metadata, strict density rhythm, keyboard-first, inline over modal, every state designed.
7. **LLMs fail predictably.** Gradient heroes, centered everything, weak hierarchy, arbitrary spacing, card soup, placeholder labels, missing states, inaccessible contrast, non-semantic markup. Each has a specific constraint that fixes it.
8. **Accessibility is the floor, not a feature.** Contrast, target size, focus, keyboard, semantics, reflow. A design that fails here is not "less polished"; it is broken.
9. **Ethics is mechanical.** Symmetric effort, verifiable claims, reversibility, and the annotated-screen test. Dark patterns are both wrong and strategically corrosive.
10. **The method must be bidirectional.** Decompose intent → pixels; recompose pixels → intent; verify at the seams. A design is done when both directions agree.

---

## The framework in one page

**The unit:** every on-screen entity answers six questions — **S**tructure, **P**riority, **A**ffordance, **C**ontent, **E**dge cases, **E**rgonomics (SPACE).

**The scale:** Z0 tokens → Z1 atoms → Z2 components → Z3 regions → Z4 screens → Z5 flows → Z6 system.

**The loop:** intake → inventory → structure pass → perception pass → interaction pass → accessibility pass → macro pass → score → root cause → repair → regression.

**The macro tests:** squint (hierarchy), thumbnail (composition), grayscale (color independence), five orientation questions (where/what/matters/happens/leave), walk-the-path (interrupt, error, return, repeat).

**The output:** observation → evidence → principle ID → impact → root cause → fix → acceptance criteria → recompose check.

---

## Reading paths

- **Designer wanting principles:** `00-synthesis` → `01-perception` → `02-components` → `08-reference-teardowns`.
- **Engineer fixing a UI:** `00-framework` → `10-registry` → `02-components` → `06-accessibility`.
- **Founder reviewing a product:** `00-synthesis` → `04-screens-flows` → `07-critique`.
- **Building the skill:** `09-skill-blueprint` → `00-framework` → `10-registry`.

---

## From research to skill

The library is structured so the skill did not have to re-derive anything. `09-skill-blueprint.md` documents the translation; the result lives in [`../ux-design/`](../ux-design/):

- `SKILL.md` — router, five passes, output contract.
- `references/` — the domain files, adapted for on-demand loading.
- `assets/` — component worksheet, audit/finding/generation templates, state matrix.
- `scripts/` — contrast checker and pre-flight checklist.
- The 10 planted-defect test cases live in [`../validation/cases.md`](../validation/cases.md), outside the skill, so the answer keys are never installed with it.

For the project-level overview, see the [repository README](../README.md).
