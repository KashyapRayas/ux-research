# Roadmap

This is an open-source experiment. The roadmap is ordered by what most improves the **reliability of the reasoning**, not by what is easiest to add.

---

## v0.1 — current

- [x] 67,000-word research library across 7 streams
- [x] 236-rule principle registry with IDs and diagnostics
- [x] 338-line skill router with five passes and output contracts
- [x] 10 domain references, 5 templates, contrast checker
- [x] 10 eval cases
- [x] 21 validation runs (11 with the skill, 10 without)
- [x] Repo scaffolding, licenses, CI

---

## v0.2 — prove it

- [ ] **Rerun the with/without comparison properly.** The first run (`validation/comparison/`) had asymmetric prompts, rubrics written after reading the outputs, and one grader per case, so it supports at most +1.14 on the comparable cases. Rerun with identical neutral prompts, rubrics frozen from `validation/cases.md`, a pinned `SKILL.md`, three runs per condition, and two graders per case.
- [ ] **Trigger optimization.** Test 20 realistic prompts (10 should-trigger, 10 near-miss) and tune the description for recall without false positives.
- [ ] **Live accessibility harness.** Keyboard, focus, zoom, and screen-reader checks on a small set of reference components — not descriptions.
- [ ] **Blind A/B critique.** Compare the skill against a strong generic design prompt on the same artifacts; grade by independent reviewers.
- [ ] **Regression set.** Freeze the ten current case outputs as a regression suite; no rule change may degrade them.

**Exit criterion:** precision ≥ 0.8 and recall ≥ 0.8 on planted defects, with zero invented major issues on the good-screen case.

---

## v0.3 — deepen

- [ ] **AI-native interaction conventions.** Streaming, citations, tool use, interruption, trust calibration, human-in-the-loop. This is the thinnest section and the most important new surface.
- [ ] **Motion and haptics.** Functional motion research, reduced-motion patterns, perceived-performance evidence.
- [ ] **B2B vs consumer divergence.** Where the "laws" were tested on consumer tasks and break under expert, high-frequency, dense workflows.
- [ ] **Cross-cultural visual conventions.** Color, iconography, reading direction, density preferences — with non-Western sources.
- [ ] **Measurement mapping.** Which design decisions move which metrics (task success, SUS, HEART) in which contexts.
- [ ] **Dark mode perception.** Experimental evidence for elevation, halation, and desaturation beyond practitioner guidance.

---

## v0.4 — make it usable

- [ ] **Figma / code integrations.** A review mode that reads a frame or a component file, not just a description.
- [ ] **Project-specific calibration.** A short profile (brand, density, platform, audience) that modulates defaults without changing principles.
- [ ] **Design-system linter.** Token drift, state coverage, contrast, target size, and spacing-scale checks against a real token file.
- [ ] **Training mode.** Explain the reasoning interactively rather than only producing a verdict.

---

## v1.0 — trust

- [ ] Published benchmark with confidence intervals.
- [ ] Independent replication of the eval suite by someone who did not build the skill.
- [ ] A public "known failures" page — cases where the skill is wrong, with the reason.
- [ ] Versioned rule changes with a migration note.

---

## Non-goals

- A component library or Figma kit.
- A style generator that produces a single aesthetic.
- Engagement optimization or growth hacking.
- Any advice that depends on deceiving users.

---

## A note on direction

This roadmap is a personal notebook, not a commitment. The repo is published as a snapshot: there is no issue queue, no PR process, and no maintenance promise. If you want to take it further, fork it and change what you need.
