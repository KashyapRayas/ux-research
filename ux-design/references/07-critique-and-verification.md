# Critique, Verification, and Measurement: A Rigorous Protocol for UX Audits

Most UX critique fails in one of two ways: it dresses taste as principle ("this feels cramped"), or it produces a checklist score with no evidence and no repair path. A professional audit must **find** defects, **prove** they are defects, and **rank** them so fixes change outcomes rather than satisfy a rubric.

This protocol targets professional web apps — the Linear/Vercel/Stripe/GitHub class — where density, speed, keyboard use, and correctness matter more than landing-page polish. Its central rule:

> **Expert review generates hypotheses. Observation and measurement confirm them. Neither is sufficient alone.**

A heuristic violation is a *candidate defect*. It becomes a defect when tied to a task, state, population, or measurable cost.

---

## 1. Expert review methods: what each can and cannot prove

### 1.1 Nielsen's ten heuristics and their limits

Nielsen's heuristics — visibility of status, match with the real world, user control, consistency, error prevention, recognition over recall, flexibility/efficiency, aesthetic/minimalist design, error recovery, help/documentation — remain the shared vocabulary of inspection [1]. Refined in 1994 from an analysis of 249 problems, they remain unchanged [1].

Their value is **coverage**: they stop whole categories (recovery, help, recognition) from being ignored. Limits matter:

- **Broad, not operational.** "Visibility of status" does not say whether a spinner, skeleton, or optimistic row is right; reviewers classify the same defect differently.
- **Desktop-GUI origins.** They say little about touch, dense tools, or accessibility, which is absent from the original set [3].
- **Weak validation and reliability.** Evidence that applying them causally improves usability is weak; one evaluator finds roughly a third of problems; severity agreement is poor [2][3]. A 2025 field study found practitioners mostly use them as an experience-based starting point, not the prescribed multi-evaluator method [4].

Treat the heuristics as a **coverage checklist and reporting vocabulary**, not an oracle.

### 1.2 Heuristic evaluation procedure

1. **Inspect independently.** Three to five evaluators, alone, in two passes: flow, then screen/state. Agree beforehand what counts as a defect, not a preference. Log location, observation, heuristic, impact — no fixes.
2. **Aggregate by root cause.** Keep disagreements visible; they often signal state or domain gaps.
3. **Rate severity independently, then validate top findings** in a task pass, analytics, or a short usability round.

### 1.3 Cognitive walkthrough

Walk one task step by step and ask four questions [5][6]: Will the user try to achieve the right result? Notice the correct action? Associate it with the result they want? See progress after acting? Every "no" is a candidate defect. Cheap and good at exposing model mismatches, but it tests only first-use learning, so alone it penalizes expert features [6].

### 1.4 Pluralistic walkthrough

Users, developers, and UX specialists walk a fixed screen sequence [7]. Each writes their next action before discussion; users speak first, then developers, then experts. It builds shared understanding early, but is slow, follows one path, and needs a facilitator who stops developers defending the design [7]. Use it before code, not instead of testing.

### 1.5 Task analysis, GOMS, and KLM

**Hierarchical task analysis** decomposes goals into subgoals, plans, and operations; without it you can say a flow feels long, not whether it is inefficient. **GOMS** models expert, error-free performance; the **Keystroke-Level Model** adds standard times — keystroke ≈0.28 s, pointing ≈1.1 s, mental preparation ≈1.2 s, plus wait `W` [8]. Use it comparatively — does a modal cost 4 seconds? — but it ignores learning, errors, interruption, and parallel activity [8].

### 1.6 Squint, blur, and grayscale

Blur a screenshot 5–10 px until text is illegible; what remains is the *actual* hierarchy of size, contrast, color, and isolation [9]. Is the first blob the primary action or metric? Can you still distinguish regions? Grayscale then removes hue: if primary and secondary buttons collapse into identical gray pills, hierarchy was color-only, failing color-blind users and forced-colors mode. These tests validate **rank**, not meaning.

### 1.7 First-impression and entry tests

- **5-second test:** show a screen for five seconds, then ask what it is for, what stood out, and what they would do next [11]. Complex screens may need ten seconds; five disadvantages lower working-memory users [11].
- **First-click test:** the first click predicts eventual success — 87% vs 46% in Bailey and Wolfson's studies, though live replications are more modest (~13% relative) and tree tests show roughly six times higher success [12]. Entry clarity is a leading indicator, not a guarantee.
- **Trunk test (Krug):** drop a user on a deep page and ask: What site is this? What page? What are the major sections? What are my options here? Where am I? How can I search? [10].

### 1.8 Hallway testing

Three colleagues, a task, no script; fast but unrepresentative — use for gross failures only [13].

---

## 2. Bottom-up and top-down analysis: the zoom ladder

### 2.1 Atomic decomposition

Atomic design has five levels — **atoms** (button, input), **molecules** (search + button), **organisms** (header, table), **templates** (layout), **pages** (real content) — and is not a waterfall: parts and whole shape each other [14].

| Level | Audit question | Typical defects |
|---|---|---|
| Atom | Works in every state, size, input? | Contrast, focus, disabled, hit area, label |
| Molecule | Composes under real labels/errors? | Wrapping, error placement, tab order |
| Organism | Holds with dense, empty, loading, error data? | Overflow, truncation, bulk actions |
| Template | Preserves hierarchy across breakpoints/locales? | Grid collapse, sticky overlap, RTL |
| Page | Works with real content/state? | Competing CTAs, first-read confusion |

**Audit the atom in isolation, then verify it in context.** A button that passes on white fails on a hero image; a 20-character label breaks in German; a row with three actions breaks with seven.

### 2.2 Consistency and design-system drift

Consistency means **the same thing looks and behaves the same, and different things look different**. Audit three layers:

1. **Tokens:** inventory raw colors, spacing, radii, type sizes, shadows; classify *exact*, *near* (1–2 px/hue off), *novel*, *unresolved*.
2. **Components:** find near-duplicates (three buttons, two modals, four tables), one-off overrides, out-of-contract use.
3. **Patterns:** destructive confirmation, save behavior, empty states, error placement, date formats, shortcuts.

**Drift** is accumulated bypass: a raw hex here, a `15px` there, a fourth gray, a modal with different focus behavior. It multiplies accessibility defects and makes every change more expensive.

### 2.3 Design lint

A **design lint** is a deterministic rule set for mechanical violations: raw hex, off-scale spacing/radii, foreign fonts, deprecated tokens, missing states/stories, forbidden DOM, known a11y errors [15]. Tools such as `@lapidist/design-lint`, `designlang`, and `lyse` add CI gates and fixes [15].

Lint catches the countable 40–60% on every commit. It cannot judge hierarchy, wording, task fit, or whether a state is meaningful. **Lint** what can be asserted; **review** what needs judgment; **test** what needs users. Put lint in CI with a baseline: fail on *new* drift, not the backlog.

---

## 3. Usability metrics: what each number measures

### 3.1 Behavioral metrics

| Metric | Construct | Measure | Trap |
|---|---|---|---|
| Task success | Effectiveness | Binary or graded completion | Team-defined success; partial counted as success |
| Time on task | Efficiency | Seconds to completion | Averages hide bimodality; fast can mean gave up |
| Error rate | Quality | Errors per task, severity-weighted | Double-counting; slips vs failures |
| Learnability | First-use ease | Trial 1 vs trials 2–3 | Confused with long-term efficiency |
| Memorability | Return-use ease | Performance after a gap | Rarely measured; unstable interval |
| Satisfaction | Attitude | Post-task/study survey | Single item; mood/context contaminate |

Report the profile, not a composite. A flow can be fast, successful, and disliked.

### 3.2 Satisfaction instruments

- **SUS:** ten items, 0–100; average ≈68, >80 strong, <50 poor [16]. SD ≈17.7: a ±10-point interval at 90% confidence needs ~11 respondents, ±5 ~36, ±2.5 ~138; benchmark tests need ~16/58/228 [17]. Small samples are reliable but imprecise; never benchmark a 3-person mean.
- **UMUX-Lite:** two items (usability, usefulness), 0–100; predicts SUS with >95% accuracy [18]. SD ≈19.3, so the same precision logic applies.
- **SEQ:** one 7-point task item ("How difficult or easy was this task?"); label endpoints only. Typical benchmark ≈5.5/7; compare within your product.
- **CES:** transactional effort for support/service flows, not the whole relationship; wording and scales vary, so benchmarks rarely compare.
- **NPS:** % 9–10 minus % 0–6 on likelihood to recommend; it measures **loyalty intention**, not experience quality [19][20]. Cutoffs are arbitrary, one item has limited discrimination, and evidence that it predicts growth better than satisfaction is weak [19][20]. Read the verbatim "why" more than the score.

### 3.3 HEART and PULSE

**HEART** — Happiness, Engagement, Adoption, Retention, Task success — is for choosing experience metrics, paired with **Goals → Signals → Metrics** [21][22]. Signal: "opens invite dialog but never sends"; metric: "invite completion per eligible session." **PULSE** — Page views, Uptime, Latency, Seven-day active, Earnings — is an operational dashboard, useful as guardrails but poor as a design outcome: more page views can mean confusion [22]. Choose metrics from the task and failure mode; instrument backward.

### 3.4 Sample size

- **Qualitative:** five users per round is *discovery*, not prevalence. At ~31% per-user detection, five find ~85% of problems affecting at least that share [23][25]; at 20% detection you need ~9, at 10% ~18 [24]. Three rounds of five beat one round of fifteen because fixes change the design [23].
- **Surveys:** use the precision table; NPS needs hundreds per arm for a 5-point difference, thousands for 1–2 points.
- **A/B:** size from the minimum detectable effect you care about, not the traffic you have.

---

## 4. Quantitative evidence

### 4.1 A/B testing

- **Underpowered tests.** A "significant" result must be large to clear the threshold, so the observed effect is biased upward (winner's curse); inflated wins vanish in aggregate.
- **Peeking.** A fixed-sample p-value assumes one look at a pre-specified N. Checking daily inflates a 5% false-positive rate to ~26%; weekly looks to ~13% [27]. Fix with a fixed horizon, group-sequential boundaries, or always-valid inference (mSPRT) [26][27].
- **Novelty and primacy.** New UI gets a curiosity bump; familiar UI gets a temporary returning-user penalty. Segment new vs returning and run multiple visit cycles — 1–2 weeks minimum, longer for low-frequency products [27].
- **Multiple comparisons.** Twenty metrics at 5% gives ~64% chance of a false win. Pre-register one primary metric; treat the rest as guardrails; correct (Holm/BH) when testing many [26].
- **SRM and interference.** If arms are not split as intended, the test is uninterpretable; network effects and shared accounts violate independence, so use cluster/switchback designs.

### 4.2 Funnels, cohorts, and benchmarks

A funnel needs **explicit steps**, a consistent denominator, and a time window. Most errors are definitional: sessions vs users, wrong start event, page-load counted as action, ignored segments. Drop-off says *where* to look, never *why*. **Cohorts** group by acquisition period or behavior and track retention; they answer "did this help new users?" not "did this cause the change?" without a comparison.

Benchmarks are treacherous: Baymard reports 11.3 average checkout fields in 2024, another count 23.48 form elements — because "field" is defined differently [36]. Compare only when definition, population, and year match.

### 4.3 Session replay and heatmaps

These generate hypotheses, not prevalence.

- **Clicks are not intent.** A hot area can be a working CTA, a confusing non-interactive element, or a distraction [28][29].
- **Scroll is not reading.** Exposure ≠ comprehension.
- **One replay is not a population.** Sample structurally: 20–30 for a directional read, 30–50 for diagnosis; random from the relevant population; classify against a pre-written codebook [29].
- **Watch abandoners, not just converters.** Diagnosis lives in failure [29].
- **Split by device, version, audience.** Combined heatmaps average layouts that do not exist; a mid-capture deploy shows two pages.
- **Derived signals are filters.** Rage/dead/error clicks find sessions worth watching; counts are heuristics, not measurements [29].

### 4.4 Analytics event design

Use a consistent taxonomy (`object_action` or `verb_noun`, past tense, snake_case: `checkout_completed`) [39]. Define properties and types in an owned tracking plan; without an owner it goes stale [39]. Instrument **intent, attempt, outcome, failure** — `invite_submitted`, `invite_succeeded`, `invite_failed` with reason codes — not just clicks. Version schemas, validate in CI, audit duplicates/dead events, never put PII in names or free-text properties; hundreds of events is a symptom, not maturity.

---

## 5. Qualitative evidence

### 5.1 Moderated vs unmoderated

| | Moderated | Unmoderated |
|---|---|---|
| Strength | Probing, follow-up, handling failure | Scale, speed, natural setting, lower cost |
| Weakness | Moderator bias, small N | No probing, abandonment, self-selection |
| Best for | Why, mental models, complex flows | Whether, where, first-click, benchmark tasks |

Neither is automatically better. A bad moderator contaminates more than a good script; unmoderated replaces moderator bias with task-design bias and self-selection.

### 5.2 The 5-user logic

Five users is a **qualitative discovery** rule. It assumes any problem someone hits is worth fixing and per-user detection is ~31% [23][24]; then five find ~85% of the *obvious* problems, those affecting roughly a third or more of users. It does not estimate prevalence and does not hold for open-ended exploration or mature interfaces [25]. For segments (admin vs member, novice vs expert), test 3–4 per segment [23].

### 5.3 Interviews, diary studies, contextual inquiry

- **Interviews** elicit mental models and past behavior. Ask "Tell me about the last time you…" not "Would you…?"
- **Diary studies** capture experiences over time — onboarding, weekly reporting, incidents. They reduce recall bias but suffer dropout and self-report bias [30].
- **Contextual inquiry** observes users in their environment with an apprenticeship stance: watch, ask what is happening, validate your interpretation. It finds workarounds that never appear in a lab [30].

### 5.4 Surveys and leading questions

Surveys suit attitudes, priorities, and segmentation; they are poor at discovering unknown problems. Use closed, single-construct items; avoid double-barreled questions, absolutes, and hypotheticals.

**Leading questions** put the desired answer into the question, and the moderator is often the authority:

- Leading: "Did you find the new export button easy to use?"
- Neutral: "Walk me through what you did when you wanted to export."

Do not echo the participant's wording as your own; it confirms their framing. Ask open, non-directive questions, keep a neutral expression, and pilot the script [31]. Triangulate across **methods** (inspection, task test, analytics), **sources** (users, support, logs, code), and **time** (before/after): three independent lines pointing at one defect is a finding.

---

## 6. Accessibility audits: automation is a floor

Automated tools such as axe and Lighthouse are fast, consistent, and incomplete. The "30%" figure refers to the share of **WCAG success criteria** automation can test. Deque's audit data found automation caught **57% of total issues by volume**, because machine-testable criteria (contrast, names/roles, parsing, alt-text presence) are very common [32]. Guided semi-automated tests raise coverage to ~80%; the remaining ~20% needs expert manual testing [32]. Zero automated violations means the countable subset is clean, not that the product is accessible.

Only humans and assistive technology can judge: whether alt text is meaningful; whether tab order matches logic; whether focus is trapped, restored, or lost; whether a screen reader announces the right name/role/value/state/error; whether live updates announce at the right time; whether custom widgets honor their ARIA roles; whether reading order survives CSS-off; whether cognitive load, plain language, and time limits are usable; whether motion respects `prefers-reduced-motion`.

**Manual pass:** keyboard only (tab order, visible focus, no traps, Escape, Enter/Space, arrows, skip link); screen reader (headings, landmarks, labels, errors, tables, dialogs, live regions, route-change focus); 200% zoom and 320 CSS px reflow [34]; contrast — 4.5:1 normal, 3:1 large (≥18pt or ≥14pt bold) and 3:1 non-text/focus [33]; target size ≥24×24 CSS px [35]; forms (persistent labels, specific errors, preserved input); motion/media (reduced motion, no autoplay sound, captions); forced-colors/high-contrast.

Accessibility is a **gate**, not one dimension among eight. A keyboard trap or unlabeled core control blocks release regardless of visual quality.

---

## 7. Visual and design QA

**Grid and spacing.** Use a 4/8-point base and a spacing scale (4, 8, 12, 16, 24, 32, 48, 64). Flag off-scale values; they fingerprint per-element tuning. Check shared edges (labels/inputs, icons/baselines, card padding, columns). Enforce proximity: space within a group < space between groups.

**Type and tokens.** Modular scale (12/14/16/20/24/32/40/48) with line heights; flag near-duplicates; 45–75 characters per line; tabular numerals in tables. Use semantic tokens (`text-default`, `surface-raised`, `border-strong`, `danger`), not raw hex. Dark mode is a token mapping, not a second design.

**State inventory.** Missing states are the most common defect in human and AI UI: default, hover, focus-visible, active/selected, disabled/read-only, loading, empty, error, partial, permission-denied, offline/stale, overflow. A component with only a default state is a mockup.

**Content stress.** Test 3- and 60-character names, CJK, German compounds, Arabic/Hebrew; 1, 999, 1,000,000, negatives, decimals, currency, percent; long errors/tooltips/legal copy; 30–40% i18n expansion; pluralization and date/number formats; RTL mirroring (logical properties, directional icons, charts); 200% zoom and 320 px width [34]; breakpoint transitions; dark-mode elevation, images, charts, status colors, focus rings; and a full keyboard-only pass.

---

## 8. The audit protocol

**0. Intake.** Product/surface, roles, top tasks, business goals, known pain points, prior research, analytics access, design system/token source, platform/browser matrix, locales, WCAG target, constraints. Output: one-page brief with explicit non-goals.

**1. Scope.** Choose surfaces, flows, states, platforms, locales. Sample high-traffic flows, high-risk flows (money, permissions, deletion), and likely-missing states (empty, error, permission). State exclusions. Output: scope matrix.

**2. Inventory.** List screens, components, states, tasks; build a task × screen × state × platform matrix; record design-system version and token source. Output: inventory + prioritized test list.

**3. Heuristic pass.** Three to five evaluators, independent, flow then screen. Log location, observation, heuristic, impact, evidence — no fixes. Output: raw log.

**4. Task-based pass.** Select 3–5 representative tasks; cognitive walkthrough each; first-click/5-second for entry; KLM for high-frequency expert flows; observe five users per round on the riskiest flow. Record success, time, errors, assists. Output: task findings.

**5. Accessibility pass.** axe/Lighthouse on every template and state, then keyboard, screen reader, zoom/reflow, contrast, target size, forms, motion, forced colors. Log criterion, element, evidence, impact. Output: gated a11y findings.

**6. Visual QA.** Grid/spacing, tokens, type, contrast, state inventory, content stress, responsive, dark mode, keyboard-only; squint/grayscale on key screens. Output: system/visual findings.

**7. Consolidate and root-cause.** Deduplicate by root cause, not screen. Remove false positives with a written reason. Classify (Section 9). Output: consolidated findings.

**8. Severity and priority.** Score I × F × C; apply overrides; separate severity from effort. Output: ranked list.

**9. Prioritized fix list.** Recommendation, owner, effort, dependencies, acceptance criteria, regression test. Group by systemic cause ("replace raw grays with semantic tokens"), not by screen. Output: fix plan.

**10. Regression.** Re-run the same tasks, states, and automated checks; verify acceptance criteria, not "looks better"; add a lint rule or test for every mechanizable class. Output: regression report + baseline.

### 8.1 Severity model

Score three factors independently, then multiply.

**Impact (I).** 1 **Cosmetic:** only on inspection; no task/trust effect. 2 **Minor:** friction/delay; completes with slight effort. 3 **Major:** task failure, wrong outcome, significant delay, workaround, or support contact. 4 **Critical:** data loss, irreversible action, security/privacy exposure, legal/accessibility blocker, or cannot complete a core task.

**Frequency (F).** 1 **Rare:** <5% or a narrow edge case. 2 **Occasional:** 5–25%. 3 **Common:** 26–60%. 4 **Pervasive:** >60%, or every time in a core flow.

**Confidence (C).** 1 **Hypothesis:** inspection only. 2 **Supported:** heuristic + DOM/code evidence, or 1–2 observations. 3 **Verified:** reproduced, measured, multiple evaluators/users, or automated + manual confirmation.

**Severity Index = I × F × C** (1–48).

| Band | Score | Meaning | Release rule |
|---|---|---|---|
| **P0** | 24–48, or I=4 & C≥2, or legal/safety/security gate | Catastrophic/blocking | Fix before release; no waiver without owner sign-off |
| **P1** | 12–23, or I=3 & C=3 | Major | Fix current cycle; schedule explicitly |
| **P2** | 5–11 | Moderate | Next planned iteration |
| **P3** | 1–4 | Minor/cosmetic | Batch or accept; document |

Map to Nielsen: P0 ≈ 4, P1 ≈ 3, P2 ≈ 2, P3 ≈ 1 [2]. Report the distribution and P0/P1 count; never average across findings. Estimate frequency rather than assume it; for unreleased designs mark confidence 1. **Severity is not priority** — priority adds effort, dependencies, and strategy, so a cheap P2 may ship before an expensive P0 (which still blocks release).

---

## 9. Root-cause taxonomy and decision tree

| Root cause | What it is | Evidence | Fix |
|---|---|---|---|
| **Perceptual** | Hierarchy, contrast, grouping, density, affordance, motion | Squint/grayscale, heatmap, first-click | Weight/contrast/position; reduce competition |
| **Semantic** | Labels, jargon, mental model, icon meaning, error copy | Interviews, walkthrough, tickets | User language; rename objects; add context |
| **Interaction** | Target, hit area, state transition, focus, gesture, latency, undo | Keyboard pass, replay, rage clicks | Enlarge target, fix state machine, add undo |
| **Content** | Missing, placeholder, wrong, untranslated | Inventory, i18n stress | Real copy, empty-state guidance, locale review |
| **State coverage** | Empty/loading/error/partial/permission/offline/stale | State matrix, replay, logs | Design and implement missing states |
| **System consistency** | Tokens, components, patterns, conventions | Design lint, inventory | Consolidate; add lint rule |
| **Accessibility** | Semantics, keyboard, AT, contrast, zoom, motion | axe + manual + AT | Fix semantics/focus/contrast; regression test |
| **Performance** | Load, INP, layout shift, optimistic UI | RUM, Lighthouse, replay | Critical path, skeletons, optimistic updates |

**Decision tree.** Ask in order; first "yes" is dominant.

1. Unavailable/unusable for a group due to disability or input method? → **Accessibility.**
2. Fails only with certain data, permissions, or states? → **State coverage** or **Content.**
3. Fails only here while the pattern works elsewhere? → **System consistency.**
4. Users misunderstand the words or object model? → **Semantic.**
5. Users fail to see the right thing first? → **Perceptual.**
6. They see it but cannot operate it? → **Interaction.**
7. Works but feels slow/unstable? → **Performance.**
8. Content itself missing/wrong/untranslated? → **Content.**

Then ask "why did this happen?" once more; the root cause is often one level up (the missing error state exists because the component API has no error prop).

---

## 10. How to write a UX finding

A finding is an argument with evidence and a testable remedy: **Title** (surface — defect — consequence), **Observation/evidence** (what/where/state, reproducible steps, screenshot/DOM/analytics/quote), **Principle** (one primary heuristic or standard), **Impact** (who, how often, how severely), **Fix** (specific, systemic where possible), **Acceptance criteria** (testable, including states/keyboard/AT/zoom), **Severity** (I × F × C).

### Example 1 — Atomic

**Title:** Work email uses placeholder as its only label; context and errors are lost.

**Observation/evidence:** On `/settings/profile`, the field has no visible `<label>`; `#9CA3AF` on white is ≈2.8:1. On failure the border turns red and a generic message appears at the top, unassociated. DOM: `<input placeholder="Work email">` with no label or `aria-label`; axe flags it; screen reader says "edit text, blank."

**Principle:** Recognition over recall (6); WCAG 3.3.2, 1.3.1, 1.4.3 [1][33].

**Impact:** Meaning is lost once users type; AT users hear an unlabeled field; recovery requires scanning to the top.

**Fix:** Persistent label; placeholder as example; `aria-describedby` for help/error; adjacent error; 4.5:1 token.

**Acceptance:** Accessible name "Work email"; label visible at 200% and dark mode; error announced and linked; contrast ≥4.5; axe + screen-reader pass; regression test. **Severity:** I=3, F=4, C=3 → 36 → P0.

### Example 2 — Composite

**Title:** Data-table row actions are hover-only; keyboard and touch users cannot reach destructive actions.

**Observation/evidence:** In "Members," five actions live in a `⋯` menu that appears only on row hover. Tabbing does not reveal it; touch cannot open it; when open, focus stays on the trigger and Escape does not close. Trigger is a `<div>` with no `tabindex` or `aria-haspopup`/`aria-expanded`; support tickets mention iPad failures.

**Principle:** Recognition (6); flexibility/efficiency (7); keyboard (2.1.1); name/role/value (4.1.2) [1].

**Impact:** Keyboard/touch admins cannot manage members; mouse users face accidental destructive actions.

**Fix:** Keep one primary action visible; use a real `<button>` menu on click/Enter/Space/ArrowDown; `focus-within` only as enhancement; roving focus, Escape-to-close, focus return; `aria-haspopup="menu"`; confirm destructive actions by name.

**Acceptance:** All actions reachable by keyboard/touch; trigger named; `aria-expanded` toggles; Escape returns focus; operable at 320 px; destructive action confirmed; automated keyboard test. **Severity:** I=4, F=3, C=3 → 36 → P0.

### Example 3 — Flow-level

**Title:** Invite flow gives no success confirmation and clears email on failure, producing duplicate invites.

**Observation/evidence:** On submit, a spinner runs, the dialog closes with no toast or row change. On duplicate email, it reopens with the field cleared and "Something went wrong"; users cannot tell if the first attempt worked. Funnel: `invite_opened` → `invite_submitted` (92%) → `invite_succeeded` (61%), 22% duplicate submits; replays show re-typing; tickets quote "I didn't know if it sent."

**Principle:** Visibility of status (1); recognize/diagnose/recover (9); user control (3) [1].

**Impact:** Users cannot distinguish success from failure; duplicates annoy recipients and create cleanup; trust drops.

**Fix:** Pending row with email/status; success keeps the dialog open with "Sent to…" and "Invite another"; duplicate preserves email, explains the pending invite, offers Resend/Revoke; log outcomes with reason codes; idempotency key.

**Acceptance:** Success/failure announced visually and programmatically; email preserved on error; duplicate gets a specific message and resend path; double-submit creates one invite; funnel events carry reason codes; regression covers success, duplicate, network failure, permission-denied. **Severity:** I=4, F=3, C=3 → 36 → P0.

---

## 11. Common LLM failure modes in UI generation

LLMs default to the statistical center of training data: indigo gradients, Inter, centered heroes, three feature cards, uniform radii, soft shadows. Anthropic calls the result "AI slop," driven by distributional convergence [37][38].

| Failure | Tell | Detection | Correction |
|---|---|---|---|
| Generic gradient hero | Indigo→purple on white, unrelated to UI | Remove it; nothing changes | Derive palette from brand/product; use real product visual |
| Centered everything | All text, cards, CTAs centered; no shared edge | Alignment audit; zigzag reading path | Asymmetric grid; left-align body; center deliberately |
| Weak hierarchy | Everything same volume; multiple "primary" CTAs | Blur test: multiple equal blobs | One primary per screen; demote rest; size/weight/space before color |
| Arbitrary spacing | 14/18/22 px; inconsistent padding | Token lint | 4/8 scale; spacing by role (section > group > element) |
| Card-on-card | Every group is a rounded card; uniform 16 px | Count containers; radius audit | Remove containers; vary radius by role; use dividers |
| Icon soup | Icon per label; emoji; mixed sets | Icon inventory | One set; icons only where they aid recognition |
| Placeholder-as-label | Placeholder is only label | DOM/axe; contrast | Persistent label; placeholder as example |
| Missing states | Happy path only | State matrix; force failure/empty | Design all states as component contract |
| Inaccessible contrast | Light gray text on white | Contrast + grayscale | Semantic text tokens ≥4.5:1; dark mode test |
| Non-semantic markup | `div` buttons, clickable rows | DOM + keyboard/AT | Real `button`/`a`/`input`; headings; landmarks |
| Over-animation | Everything fades/slides; parallax | Reduced-motion + timing audit | Animate state changes only; 150–250 ms; respect preference |

The fix is always the same: **replace defaults with explicit constraints** — tokens, scales, component inventory, state contract, real content — then lint. "Better taste" is not reproducible; a constraint is.

---

## 12. Scoring rubric

Score each dimension 0–4 against evidence: **0** absent/broken (task impossible or hard standard violated); **1** weak (unreliable, recurring workarounds); **2** adequate (works for the common case, gaps in edge states); **3** strong (works across states, inputs, platforms); **4** exemplary (deliberate, systematic, holds under stress). Use the lowest credible score; never average away a failure.

| Dimension | Covers | A 4 looks like |
|---|---|---|
| **Hierarchy** | Primary action, scan path, grouping, density | One clear first read; secondary recedes; survives blur/grayscale |
| **Clarity** | Labels, copy, model, next step | New user predicts what happens; no jargon; states explain next action |
| **Consistency** | Tokens, components, patterns, conventions | Same thing looks/behaves same; no near-duplicates; drift linted |
| **Efficiency** | Steps, cognitive load, accelerators, latency | Expert path fast; shortcuts discoverable; no needless modal |
| **Feedback** | Status, pending, success, progress | Every action has immediate, accurate, non-blocking feedback |
| **Error handling** | Prevention, recovery, language, preservation | Prevented where possible; specific, adjacent, preserved, recoverable |
| **Accessibility** | WCAG 2.2 AA, keyboard, AT, zoom, motion | Keyboard/AT pass; 320 px reflow; reduced motion; systematic contrast/focus |
| **Craft** | Type, spacing, color, states, detail, brand | On-scale type/space; every state designed; details intentional |

**Gates.** Accessibility ≤1 caps the overall at 2.0/4; error handling ≤1 on a destructive/financial flow caps at 2.0. Report the eight-number **profile** before any composite; a single score hides the difference between beautiful/inaccessible and plain/accessible. Score per **surface or flow**, not the whole product. Calibrate two evaluators on three surfaces; if they differ by >1 point, reconcile with evidence, not consensus.

---

## 13. References

1. Nielsen, J. "10 Usability Heuristics for User Interface Design." NN/g. https://www.nngroup.com/articles/ten-usability-heuristics/
2. Nielsen, J. "Severity Ratings for Usability Problems." NN/g. https://www.nngroup.com/articles/how-to-rate-the-severity-of-usability-problems/
3. "Nielsen's Heuristic Evaluation: Limitations in Principles and Practice." UXPA Magazine, 2017. https://uxpamagazine.org/nielsens-heuristic-evaluation/
4. "Rethinking Heuristics…" CHI EA, 2025. https://dl.acm.org/doi/10.1145/3706599.3720064
5. "Evaluate Interface Learnability with Cognitive Walkthroughs." NN/g. https://www.nngroup.com/articles/cognitive-walkthroughs/
6. Wharton et al. "The Cognitive Walkthrough Method: A Practitioner's Guide." https://www.colorado.edu/ics/sites/default/files/attached-files/93-07.pdf
7. "Pluralistic Usability Walkthrough." Usability BOK. https://www.usabilitybok.org/pluralistic-walkthrough/
8. Kieras, D. "Using the Keystroke-Level Model to Estimate Execution Times." https://web.eecs.umich.edu/~kieras/docs/GOMS/KLM.pdf
9. "Visual Hierarchy in UX: Definition." NN/g. https://www.nngroup.com/articles/visual-hierarchy-ux-definition/
10. Krug, S. *Don't Make Me Think, Revisited* (trunk test excerpt). https://ptgmedia.pearsoncmg.com/images/9780321965516/samplepages/0321965515.pdf
11. "5-Second Usability Test." NN/g. https://www.nngroup.com/videos/5-second-usability-test/
12. Sauro, J. "The Importance of the First Choice in Website Navigation." MeasuringU. https://measuringu.com/first-choice/
13. "Hallway Usability Testing." Boagworld. https://boagworld.com/design/hallway-usability-testing/
14. Frost, B. "Atomic Design Methodology." https://atomicdesign.bradfrost.com/chapter-2/
15. "@lapidist/design-lint." GitHub. https://github.com/bylapidist/design-lint/
16. Sauro, J. "Measuring Usability with the System Usability Scale." MeasuringU. https://measuringu.com/sus/
17. Sauro, J. "Sample Sizes for Comparing SUS to a Benchmark." MeasuringU. https://measuringu.com/sample-sizes-for-sus-benchmark-tests/
18. "UX-Lite Sample Sizes for Comparison to a Benchmark." MeasuringU. https://measuringu.com/ux-lite-sample-sizes-for-comparison-to-a-benchmark/
19. Sauro, J. "How Harmful Is the Net Promoter Score?" MeasuringU. https://measuringu.com/nps-harmful/
20. "Should You Use Net Promoter Score as a Metric?" MIT Sloan Management Review. https://sloanreview.mit.edu/article/should-you-use-net-promoter-score-as-a-metric/
21. Rodden, Hutchinson, Fu. "Measuring the User Experience on a Large Scale." CHI 2010. https://research.google/pubs/measuring-the-user-experience-on-a-large-scale-user-centered-metrics-for-web-applications/
22. Sauro, J. "Should You Love the HEART Framework?" MeasuringU. https://measuringu.com/heart-framework/
23. Nielsen, J. "Why You Only Need to Test with 5 Users." NN/g. https://www.nngroup.com/articles/why-You-only-need-to-test-with-5-users/
24. "Why 5 Participants Are Okay in a Qualitative Study, but Not in a Quantitative One." NN/g. https://www.nngroup.com/articles/5-test-users-qual-quant/
25. Sauro, J. "Will Five Users Really Find 85% Of All Usability Problems?" MeasuringU. https://measuringu.com/five-user-85/
26. Deng, A. "Statistical Analysis of A/B Tests." https://alexdeng.github.io/causal/abstats.html
27. "Four Ways an A/B Test Lies: Power, Peeking, SRM and Interference." https://praveentn.live/learn/blog/ab-testing-trust-power-peeking-srm-interference
28. "Session replay vs. heatmaps: when to use each." Amplitude. https://amplitude.com/explore/analytics/session-replay-vs-heatmaps
29. "Heatmap and Session-Replay Misreading." Product Philosophy. https://productphilosophy.com/articles/heatmap-session-replay-misreading
30. "Context Methods: Field Studies and Diary Studies." NN/g. https://www.nngroup.com/articles/context-methods-field-diary-studies/
31. "Leading Questions." NN/g. https://www.nngroup.com/articles/leading-questions/
32. "The Automated Accessibility Coverage Report." Deque. https://www.deque.com/automated-accessibility-coverage-report/
33. "Understanding SC 1.4.3: Contrast (Minimum)." W3C. https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
34. "Understanding SC 1.4.10: Reflow." W3C. https://www.w3.org/WAI/WCAG22/Understanding/reflow.html
35. "Understanding SC 2.5.8: Target Size (Minimum)." W3C. https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html
36. "Average Checkout Flow Form Fields." Baymard. https://baymard.com/blog/checkout-flow-average-form-fields
37. "Improving frontend design through Skills." Anthropic. https://claude.com/blog/improving-frontend-design-through-skills
38. "Why AI Design Looks Generic." Superdesign. https://superdesign.dev/blog/why-ai-design-looks-generic
39. "Event Taxonomy." Amplitude. https://amplitude.com/explore/data/event-taxonomy
