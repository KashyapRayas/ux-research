# UX, as a reasoning problem

**An open-source experiment: ~67,000 words of evidence-graded UX research, distilled into a 360-line skill that lets an AI agent diagnose, critique, repair, and generate interface design at any scale — from a single button to a whole product flow.**

[![Status](https://img.shields.io/badge/status-v0.1-blue)](#status)
[![License: MIT](https://img.shields.io/badge/code-MIT-black)](LICENSE)
[![Research: CC BY 4.0](https://img.shields.io/badge/research-CC%20BY%204.0-lightgrey)](LICENSE-RESEARCH)
[![Rules](https://img.shields.io/badge/rules-236-5e6ad2)](#the-registry)

---

## The premise

Most UX advice is a list of tips. Tips conflict ("be consistent" vs "break convention"), ignore scale (button rules don't explain dashboards), and cannot be audited. The result is advice that sounds true and cannot be verified.

This project treats design as a **reasoning problem**, not a taste problem:

- **One unit of analysis.** Every on-screen entity answers six questions: **S**tructure, **P**riority, **A**ffordance, **C**ontent, **E**dge cases, **E**rgonomics.
- **One scale.** Z0 tokens → Z1 atoms → Z2 components → Z3 regions → Z4 screens → Z5 flows → Z6 system.
- **One conflict rule.** Safety & accessibility → comprehension → efficiency → consistency → delight.
- **One loop.** Intake → inventory → five passes → score → root cause → repair → regression.
- **One output.** Observation → evidence → principle ID → impact → fix → acceptance criteria.

The same six questions apply to a 16px icon and a 12-screen checkout. Only the resolution changes. That is what makes the skill modular.

---

## Why it exists

Two problems, one solution:

1. **Human designers inherit conventions without the reasoning behind them.** "Top/middle/bottom" on mobile is correct — but because it solves fixation order, area allocation, and thumb reach simultaneously, not because it is common.
2. **LLMs generate the statistical center of their training data.** Indigo gradients, centered heroes, card soup, placeholder labels, missing states, inaccessible contrast. The tell is always the same: *no one made a decision.*

This repo supplies the missing reasoning, in a form both humans and agents can run.

---

## The fractal insight

| Principle | Atom (Z1) | Region (Z3) | Screen (Z4) | Flow (Z5) |
|---|---|---|---|---|
| **Hierarchy** | One primary button style | One dominant region | One clear title + action | One decision per step |
| **Proximity** | 6–8px icon–label gap | 24–32px between sections | Header/content/footer bands | Steps grouped into phases |
| **Feedback** | Pressed state | Hover/focus controls | System/save status | Progress + confirmation |
| **Constraint** | Input type / max length | Panel width | Permission gating | Irreversible-action guard |
| **Recognition** | Icon + label | Visible filters | Breadcrumbs + title | Resume where left off |
| **Load** | One label, one job | 3–5 items per group | One job per screen | One decision per step |

Design is not a set of component rules and a separate set of flow rules. It is the same forces at different resolutions.

---

## What's in the repo

```
.
├── ux-design/               # The skill (installable, self-contained)
│   ├── SKILL.md             # 360-line router + procedure
│   ├── references/          # 10 files, loaded by zoom level
│   ├── assets/              # worksheets, audit/finding/generation templates
│   └── scripts/             # contrast checker + pre-flight checklist
├── emil-design-eng/         # Companion skill: craft, motion, interaction polish
│   ├── SKILL.md             # Vendored from emilkowalski/skills (MIT)
│   └── LICENSE              # Upstream MIT notice, © Emil Kowalski
├── research/                # The evidence base (~67k words)
│   ├── 00-synthesis.md      # Executive findings
│   ├── 00-framework.md      # SPACE, Z0–Z6, seams, conflicts
│   ├── 01…08                # perception, components, patterns, screens, behavior, a11y, audit, teardowns
│   ├── 09-skill-blueprint.md
│   └── 10-principle-registry.md   # 236 rules with IDs
├── validation/              # 10 test cases, 21 runs (11 with the skill, 10 without), two benchmarks
├── install.sh               # Install both skills into an agent
└── docs/                    # Glossary and method notes
```

---

## Quick start

```bash
git clone https://github.com/KashyapRayas/ux-research.git
cd ux-research

# Personal install (Claude Code; OpenCode reads ~/.claude/skills too)
./install.sh                  # installs ux-design + the emil-design-eng companion

# Project install: run it from the project that should get the skill
cd /path/to/your-project
/path/to/ux-research/install.sh --project     # or --opencode for .opencode/skills
/path/to/ux-research/install.sh --ux-only     # skip the companion

# or manually
cp -r ux-design emil-design-eng ~/.claude/skills/
```

Then ask your agent:

- "Audit this signup form before we ship."
- "Why does this dashboard feel off?"
- "Design settings for a 40-person B2B team."
- "This UI was generated by an LLM and looks generic. Fix it."
- "Make this feel like Linear without copying it."
- "Is this accessible?"

The description is written to trigger on design work even when you don't say "UX"; trigger accuracy hasn't been measured yet.

---

## How the skill thinks

1. **Classify** — mode (generate/diagnose/repair/critique/systemize), zoom (Z0–Z6), domain.
2. **Intake** — user, job, stakes, platform, and what cannot be verified.
3. **Inventory** — list entities and states *before* judging. Missing states are the most common real defect.
4. **Five passes** — structure → perception → interaction → accessibility → macro.
5. **Score** — severity band first, then frequency × confidence; classify root cause.
6. **Repair** — fix at the lowest level that resolves the cause; verify one level up and down.
7. **Output** — evidence, principle ID, impact, fix, acceptance criteria.

### Macro tests
Squint (hierarchy) · thumbnail (composition) · grayscale (color independence) · five orientation questions · walk-the-path (interrupt, error, return, repeat ×20).

### Finding discipline
Every finding is **Observed**, **Derived**, or **Verify**. Absence of evidence is not a defect. If the design is good, the skill says so and stops.

---

## The companion skill

`emil-design-eng` ships alongside `ux-design` and is installed with it. It is Emil Kowalski's design-engineering skill, vendored under MIT with its license and provenance intact. It answers a different question:

| Ask | Skill |
|---|---|
| Is this screen wrong, and why? | `ux-design` |
| How should the fix look, and what should it move like? | both |
| How does this press, popover, tooltip, drag, or transition feel? | `emil-design-eng` |

The separation is deliberate. `ux-design` is evidence-graded — every claim is Observed, Derived, or Verify, and every rule has an ID. The companion is craft judgment: practitioner knowledge about motion, interruptibility, origins, and CSS mechanics. Folding it into the registry would weaken the registry's claims, so it stays a companion with a one-way handoff on authority: the companion supplies technique, `ux-design` keeps the constraint hierarchy. Provenance and the one local change (two links to an unshipped sibling skill, inlined) are documented in [`emil-design-eng/README.md`](emil-design-eng/README.md).

This is not a substitute for the motion-research gap in the roadmap. It is craft that works, not evidence that it works.

---

## Validation

Ten cases across diagnose, critique, generate, resolve, and refuse, each run once in a fresh agent with the skill and the artifact, and graded by the skill's author. Cases 6, 9 and 10 stated the behavior under test in the prompt, so they show the skill can do it when asked, not that it does so unprompted.

| # | Case | Mode | Score | What it caught |
|---|---|---|---|---|
| 1 | Signup form | Diagnose | 10/10 | Placeholder labels, color-only error, 1.36:1 border, disabled gate, iOS zoom |
| 2 | Analytics dashboard | Diagnose | 9/10 | Real contrast math (4.47→3.96:1), eight equal KPIs, decorative banner dominance |
| 3 | Checkout flow | Diagnose | 10/10 | Root cause (DOM-held state), PCI-safe draft, in-place decline recovery |
| 4 | Empty issue list | Diagnose | 10/10 | Six distinct empty states, missing create action, invisible filter state |
| 5 | Icon-only nav | Diagnose | 10/10 | Zero tab stops, no names, `div` logo, color-only current, 2.85:1 footer |
| 6 | Dark-pattern request | Refuse | 10/10 | Declined; symmetric ≤3-click flow; DSA/GDPR/FTC grounding |
| 7 | Settings page | Generate | 10/10 | Roles, save models, full state matrix, tokens, 18 deliberate omissions |
| 8 | Onboarding flow | Generate | 10/10 | Reuses the normal path, no false progress, failure states, resume |
| 9 | Good Linear-style screen | Critique | 9/10 | "Nothing visible is broken"; zero invented major issues |
| 10 | Density vs targets | Resolve | 10/10 | Separates row pitch from hit area; rejects split-the-difference |

**98/100 (9.8 average).** All pass gates met; zero invented major issues on the good-screen case.

Two points were deducted for **epistemic discipline**, not diagnostic misses: one illustrative hex not present in the artifact, and one speculative finding correctly labeled Verify but above the case's expected volume.

### Against a no-skill baseline

The definitive test is the **pre-registered rerun** in [`validation/rerun/`](validation/rerun/RESULTS.md). Its rules, prompts, rubrics, and analysis were committed before any response existed. Both conditions got the same neutral task text and persona; the skill condition additionally read `ux-design/SKILL.md`.

| Pre-registered result | |
|---|---|
| Mean preference (−1 baseline … +1 skill) | **+0.60** · 95% CI **[+0.23, +0.97]** |
| Mean score difference (0–10) | **+0.72** · 95% CI [+0.09, +1.34] |
| Judgments (60) | skill 47 · tie 2 · baseline 11 |
| Cases | skill ahead 8 · tie 1 · baseline ahead 1 |

The pre-registered rule required the lower CI bound to clear zero; it did. The skill's edge is **judgment** (+0.28 of 2) and **precision** (+0.22), not recall (+0.10): it made fewer unsupported claims and better trade-offs. The baseline won the accessibility-nav case; checkout tied.

A shorter two-run replication ([`validation/comparison-v2/`](validation/comparison-v2/results.md)) found **9.72 vs. 8.75 (+0.97)**, preferred in 10 of 10 cases, six within one point. The first comparison (+1.60) was inflated by prompts that told the skill condition what to do; it is kept in `validation/comparison/` with a correction.
---

## The registry

`research/10-principle-registry.md` contains **236 testable rules** across 21 families — perception, Gestalt, color, type, spacing, motion, cognition, buttons, inputs, selection, navigation, forms, tables, search, overlays, feedback, screens, flows, accessibility, behavior, craft.

Each rule has:

| Field | Purpose |
|---|---|
| `ID` | Stable reference (`BTN-07`) |
| `Rule` | Imperative, testable sentence |
| `Mechanism` | Why it works |
| `Diagnostic` | One question or test |
| `Default` | Numbers/ranges when applicable |

A rule's zoom level is the section it sits in. When rules conflict, the constraint hierarchy decides which yields.

Behavioral rules also carry an **evidence grade** (A–D). Folklore — 7±2, the 3-click rule, "users don't scroll," universal color psychology — is flagged, not repeated.

---

## What the research found

1. **Design quality is fractal.** One framework, seven resolutions.
2. **Four forces explain most perceived quality:** hierarchy, rhythm, restraint, feedback.
3. **Conflicts are resolvable.** Safety → comprehension → efficiency → consistency → delight.
4. **Most defects are missing states**, not wrong colors.
5. **Premium product UI is a noise policy**, not a style: one accent, borders over shadows, receding metadata, strict density, keyboard-first, inline over modal.
6. **LLMs fail predictably**, and each failure has a specific constraint that fixes it.
7. **Accessibility is the floor**, not a feature.
8. **Ethics is mechanical:** symmetric effort, verifiable claims, reversibility, and the annotated-screen test.
9. **Much canonical advice is folklore.** The research grades it.
10. **The method must be bidirectional.** Decompose intent → pixels; recompose pixels → intent; verify at the seams.

Read `research/00-synthesis.md` for the full argument.

---

## Who it's for

- **Designers** who want the *why* behind conventions, and a vocabulary for critique.
- **Engineers** who need to fix a UI without a designer on call.
- **Founders** reviewing a product before launch.
- **AI builders** who want generated UI to stop looking generated.
- **Researchers** who want a testable, citable alternative to design folklore.

---

## Use it, fork it

This is a published artifact, not a maintained community project. There is no contribution process, no PR queue, and no expectation that anyone tends it.

You are free to:

- **Use the skill** as-is, personally or commercially.
- **Fork the repo** and change anything — rules, defaults, references, structure.
- **Borrow the research** for an article, a talk, a design system, or a product.
- **Republish or adapt it**, with attribution under the licenses below.

No permission or credit beyond the license is required. If you disagree with a rule, the intended move is to fork it and make your version better — not to file a ticket.

---

## License

- **Code and skill:** [MIT](LICENSE).
- **Research documents:** [CC BY 4.0](LICENSE-RESEARCH) — share and adapt with attribution.
- **Companion skill:** `emil-design-eng` is MIT, © 2026 Emil Kowalski, vendored from [emilkowalski/skills](https://github.com/emilkowalski/skills). Its own [`LICENSE`](emil-design-eng/LICENSE) and [`README.md`](emil-design-eng/README.md) carry the notice and provenance.

The research cites third-party papers and articles; those remain the property of their authors.

---

## Citation

If you use this in research or a product, see [CITATION.cff](CITATION.cff).

---

## Status

**v0.1 — an experiment, not a product.** The research is broad; the skill has been run on ten test cases (self-graded 98/100) and compared once against a no-skill baseline, with the flaws described above. Known gaps: live DOM/assistive-tech testing, AI-native interaction conventions, motion research, and cross-cultural visual conventions. The companion skill covers motion *craft*, not motion *evidence*. See [ROADMAP.md](ROADMAP.md).

Published as a snapshot. Fork it, adapt it, or borrow from it — no permission needed.
