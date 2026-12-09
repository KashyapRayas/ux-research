# Changelog

All notable changes to this project are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [0.1.4] — 2026-12-09

### Added

- **Companion skill: `emil-design-eng`.** Emil Kowalski's design-engineering skill, vendored from [emilkowalski/skills](https://github.com/emilkowalski/skills) at `fba220c` under its MIT license (© 2026 Emil Kowalski). It ships with its own `LICENSE` and a provenance README. Kept separate from `ux-design` on purpose: the companion is craft judgment, not evidence-graded rules.
- The companion has one local change — two references to the upstream `choreograph` sibling skill, which is not shipped here, were inlined so the installed skill is self-contained.

### Changed

- `install.sh` installs both skills by default; `--ux-only` installs just `ux-design`.
- `ux-design/SKILL.md` and its README route motion, press/hover feel, popover origin, tooltip timing, drag physics, and CSS technique to the companion, with `ux-design` retaining the constraint hierarchy.
- Repository README documents the split, the one-way handoff on authority, and the MIT attribution. Skill line count corrected to 360.
- `scripts/check.sh` validates the companion's frontmatter, self-containment, license notice, and provenance README.

## [0.1.3] — 2026-12-03

### Added

- **Pre-registered rerun executed.** The protocol committed at `6d65676` was run as written: 60 responses (10 cases × 2 conditions × 3 runs), 20 blind grader files (3 pairs each, opposite A/B order for the second grader), and the fixed `analyze.py`. Primary outcome: mean preference **+0.60** (95% CI **+0.23 to +0.97**) → the skill outperforms the baseline under the pre-registered rule. Secondary score difference **+0.72/10** (CI +0.09 to +1.34); skill 47 / tie 2 / baseline 11 judgments; ahead in 8 cases, tied in 1, behind in 1. "Must not" violations: 0 skill vs. 16 baseline. Grader preference agreement 73%, κ = 0.27.
- Raw responses, grades, key, manifest, and analysis committed under `validation/rerun/run/`.

### Changed

- README and skill README lead with the pre-registered result; the two-run comparison-v2 is retained as a replication.

## [0.1.2] — 2026-12-03

### Added

- **Clean comparison rerun (`validation/comparison-v2/`).** Neutral, identical task text in both conditions; no behavioral hints; rubric frozen from `validation/cases.md` before any run; two independent runs per condition; two blind graders per case; 60 agent runs total. Result: **9.72 vs. 8.75 (+0.97), 10/10 preferred, six of ten within one point.** The advantage is precision (+0.45 of 2) and judgment (+0.20), not recall (+0.12). Grader totals agreed exactly on 26/40 outputs and within one point on 39/40.

### Changed

- README, skill README, roadmap and validation index now cite the rerun; the v1 comparison is marked superseded and kept for the record.

## [0.1.1] — 2026-12-03

### Fixed

- **Benchmark reporting.** The comparison claimed identical prompts and said grader knowledge of the expected findings "helps both conditions equally." In fact cases 06, 09 and 10 gave the skill condition extra instructions, the grading rubrics were written after reading the outputs, and each case had one grader. The report, prompts file, README, and iteration notes now say so; the conservative reading is at most +1.14 on the seven comparable cases. Discarded second gradings of cases 06–08 are restored in `validation/comparison/grading/regrades.json`.
- **Registry.** The top-25 list cited `FBK-06` for error messages; the error rule is `FBK-05`. Top-25 rows now copy their definitions verbatim, and CI checks that they match.
- **Contradictory rules.** `TYPE-01` (13px allowed for dense UI), `TYPE-03` (≤3 weights, matching its own default), `SPACE-01` (4px base, 2px optical steps), and `SCR-05` (page, form, dialog, and mobile placement) are scoped instead of contradicting the reference teardowns.
- **Priority formula.** Findings rank by severity band first, then frequency × confidence; multiplying the S1–S4 number ranked blockers last.
- **`contrast.mjs`.** Translucent foregrounds were treated as opaque (`#ffffff14` on `#0f1011` reported 19.05:1 instead of 1.21:1), and `--batch` skipped every line starting with `#`, so it never reported anything. Both fixed; invalid input now fails cleanly.
- **WCAG numbering.** Focus Not Obscured (Minimum) is 2.4.11 (AA), not 2.4.12.
- **Citations.** Four dead links replaced or annotated; the aesthetic-usability fluency result names its source (Preßler, Schmid & Hurtienne, CHI '23); vendor activation statistics are graded C.
- **Docs.** Corrected counts (15 screen archetypes, 21 rule families, 21 runs); removed claims of `Zoom`/`Exceptions` registry columns and of measured trigger accuracy; fixed a typo.
- **Install.** `--project` and `--opencode` refuse to install into the repository itself; the README shows running them from the target project.

### Changed

- `SKILL.md` now points to its bundled tools (contrast script, templates, checklist).
- Test cases moved from `ux-design/evals/cases.md` to `validation/cases.md`, so the answer keys are not installed with the skill.
- `research/00-framework.md` drops its pre-build skill-architecture sections; `research/09-skill-blueprint.md` is marked historical and its sample IDs corrected.
- CI uses actions v7 and Node 24; `scripts/check.sh` also checks rule-ID consistency, research/reference sync, the contrast script, and every relative link.
- Commits are attributed to KashyapRayas, and LICENSE and CITATION credit KashyapRayas.

## [0.1.0] — 2026-12-03

### Added

- **Research library** (~67,000 words):
  - `00-synthesis.md` — executive findings, fractal table, four forces, seven tensions, evidence audit, premium-UI thesis, LLM failure modes.
  - `00-framework.md` — SPACE rubric, Z0–Z6 decomposition, seam checks, macro tests, context modulators, conflict hierarchy, severity, worked example.
  - `01-perception-and-cognition.md` — hierarchy, Gestalt, color, type, spacing, motion, attention, load, folklore ledger.
  - `02-atomic-components.md` — 14 component families, 12-state contract, numbers, diagnostics.
  - `03-composite-patterns.md` — navigation, forms, tables, search, settings, dashboards, overlays, onboarding, AI.
  - `04-screens-and-flows.md` — 15 screen archetypes and 8 end-to-end flows.
  - `05-behavioral-principles.md` — 40 principles with evidence grades, ethics, dark patterns, regulation.
  - `06-accessibility-adaptive-platform.md` — WCAG 2.2, semantics, input diversity, responsive, platform, i18n, performance.
  - `07-critique-and-verification.md` — audit protocol, metrics, severity, root cause, LLM failure modes, scoring.
  - `08-reference-teardowns.md` — Linear (web + iOS), Vercel, marketing heroes, onboarding, visual DNA.
  - `09-skill-blueprint.md` — how the research becomes a skill.
  - `10-principle-registry.md` — 236 testable rules with IDs and diagnostics.
- **Skill package** (`ux-design/`):
  - 338-line `SKILL.md` router with classification, five passes, output contracts, guardrails.
  - 10 reference files, 5 templates, contrast checker, pre-flight checklist.
  - 10 eval cases with planted defects and scoring rubric.
- **Validation** (`validation/`):
  - Eleven independent runs: a ten-case benchmark across diagnose, critique, generate, resolve, and refuse, plus a quick-critique proportion test.
  - Comparative benchmark: ten no-skill baseline runs, anonymized A/B, three blind graders. Skill 9.90 vs. baseline 8.30 (+1.60), 10 wins / 0 ties / 0 losses, with eight of ten cases within one point. Overstated; see the correction in 0.1.1.
  - Per-iteration reports, blind grades, and scored benchmark.
- **Repo tooling**:
  - `install.sh` for personal, project, and OpenCode installs.
  - `scripts/check.sh` structure/frontmatter/registry checks.
  - GitHub Actions validation workflow.
  - MIT license (code/skill), CC BY 4.0 (research), citation metadata, roadmap.

### Known gaps

- No live DOM, keyboard, screen-reader, or real-user testing yet.
- AI-native interaction conventions are thin.
- Motion and cross-cultural visual research need primary sources.
- Trigger description has not been optimized with a statistical eval loop.
