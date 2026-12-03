# Changelog

All notable changes to this project are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [0.1.0] — 2026-12-03

### Added

- **Research library** (~67,000 words):
  - `00-synthesis.md` — executive findings, fractal table, four forces, seven tensions, evidence audit, premium-UI thesis, LLM failure modes.
  - `00-framework.md` — SPACE rubric, Z0–Z6 decomposition, seam checks, macro tests, context modulators, conflict hierarchy, severity, worked example.
  - `01-perception-and-cognition.md` — hierarchy, Gestalt, color, type, spacing, motion, attention, load, folklore ledger.
  - `02-atomic-components.md` — 14 component families, 12-state contract, numbers, diagnostics.
  - `03-composite-patterns.md` — navigation, forms, tables, search, settings, dashboards, overlays, onboarding, AI.
  - `04-screens-and-flows.md` — 16 screen archetypes and 8 end-to-end flows.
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
  - Comparative benchmark: ten no-skill baseline runs, anonymized A/B, three blind graders. Skill 9.90 vs. baseline 8.30 (+1.60), 10 wins / 0 ties / 0 losses, with eight of ten cases within one point.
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
