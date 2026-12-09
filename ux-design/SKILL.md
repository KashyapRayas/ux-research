---
name: ux-design
description: >
  Diagnose, critique, repair, or generate interface design at any scale — a
  button, component, screen, flow, or whole product — using perceptual,
  cognitive, and behavioral first principles instead of taste. Use whenever the
  user shares a screenshot, mockup, component, page, or UI code for review;
  asks for a UX audit, design review, usability or accessibility feedback, "why
  does this feel off", "make it look better", or "fix this UI"; or wants to
  design or improve a dashboard, settings page, form, table, navigation,
  onboarding, checkout, empty/loading/error state, design system, or product
  experience. Also use for generic-looking LLM-generated UI and questions about
  hierarchy, spacing, typography, color, interaction, or layout. Do not wait
  for the word "UX" — if the task is about how an interface looks, reads, or
  behaves, use this skill.
---

# UX Design

Design quality is not taste. It is the visible result of a small number of perceptual and cognitive constraints being respected at every scale. Your job is to find which constraints are violated, explain the mechanism, and fix the cause — not to decorate.

This skill works at seven zoom levels with one rubric, so a button review and a checkout review use the same reasoning.

## The three questions

Every decision answers these. If you cannot answer them, you are guessing.

1. **What is the user trying to do?** (job, frequency, stakes)
2. **What is the system's best guess at their next action?** (hierarchy, default, primary action)
3. **What is the cost if we are wrong?** (confirmation, undo, reversibility)

## The constraint hierarchy

When principles conflict, resolve in this order. A lower tier never overrides a higher one.

**Safety & accessibility → comprehension → efficiency → consistency → delight.**

Beautiful motion that hides a focus ring is wrong. A dense table that fails contrast is wrong. Consistency with a broken pattern is wrong.

---

## Step 0 — Classify before you look

Answer three things internally, then proceed:

| Dimension | Options |
|---|---|
| **Mode** | Generate · Diagnose · Repair · Critique · Systemize |
| **Zoom** | Z0 tokens · Z1 atoms · Z2 components · Z3 regions · Z4 screens · Z5 flows · Z6 system |
| **Domain** | visual · interaction · content · state · accessibility · performance · strategy |

If the zoom is ambiguous, start at **Z4 (screen)**. Screens are what users experience; starting there avoids both pixel-myopia and strategy-abstraction.

Then load only the references the zoom needs (see **Reference map**). Do not read the whole library.

## Step 1 — Intake

Collect or infer, and **state assumptions explicitly**:

- **Artifact:** screenshot, code, spec, flow, live URL, design file.
- **User:** role, expertise, frequency, device, environment, emotional state.
- **Job:** verb-first ("triage incoming bugs", not "use the issue list").
- **Stakes:** reversible? financial? safety? public?
- **Constraints:** brand, platform, design system, engineering, legal.
- **Success metric:** what would prove the design works?

If the artifact is a screenshot, say what cannot be verified: hover, focus, loading, screen reader, responsiveness, real data. Never claim to have tested what you cannot see.

## Step 2 — Inventory (do not skip this)

List entities and states **before** judging. This is how you find missing states instead of inventing opinions.

```
Z4 Screen: Checkout — Payment
  Regions: header (back, title, help) | form (card, billing) | summary | footer CTA
  Components: 4 inputs, 1 select, 1 checkbox, 1 button, 1 summary card
  States present: default, card-declined error
  States missing: processing, success, expired session, 3DS redirect, offline
```

You cannot find a state you never listed.

## Step 3 — Five passes

Run all five. Do not stop after the visual pass; most real defects are interaction, state, or accessibility.

### Pass 1 — Structure (top-down)
- Does the region order match the job order?
- Is the primary action where this platform expects it? Page actions: top-right of the desktop header. Form submit: the end of the form. Dialog primary: bottom-right. Mobile: the bottom thumb zone.
- Are regions bounded by whitespace or tone rather than boxes?
- Does it survive at 320px, 768px, 1440px, 1920px?
- Does each zoom level earn its existence, or is it inherited habit?

### Pass 2 — Perception (bottom-up)
- **Squint/blur:** one dominant region, one title, one action. If everything is equal, hierarchy is missing.
- **Proximity:** in-group gap ≤ ½ the between-group gap (ideally ⅓).
- **Type:** ≤4 sizes, ≤3 weights per view; reading text ≥14px web / 16px mobile (13px is fine for dense pointer-first rows and controls); measure 45–80ch; leading 1.4–1.6.
- **Color:** one accent hue; hierarchy by luminance, not hue; text ≥4.5:1, UI ≥3:1; status not color-only.
- **Rhythm:** spacing from a 4px-based scale (2px steps only for optical detail inside components); one radius family; borders before shadows.
- **Grayscale:** hierarchy and status must survive without color.

### Pass 3 — Interaction
- Every affordance has default / hover / focus-visible / active / disabled / loading.
- Every action gives feedback within 100ms (visual), 1s (state), progress beyond 1s.
- Destructive actions follow the cost-of-error matrix: reversible → act + undo; irreversible → confirm + name the consequence.
- Errors say **what happened, why, how to fix**, adjacent to the cause, and preserve input.
- Empty states explain + offer a primary action + show an example.
- Loading matches the shape of the result (skeleton), not a generic spinner, when structure is known.
- No hover-only affordance without a keyboard and touch equivalent.

### Pass 4 — Accessibility (never optional)
- Keyboard-only path for every task; visible focus (2px ring, 2px offset, ≥3:1).
- Native semantics: real `button`, `a`, `input`, `label`; heading order; landmarks.
- Targets ≥24×24 (WCAG 2.2 minimum), 44×44 for touch.
- Text 4.5:1; large text and UI 3:1; reflow at 320px and 400% zoom.
- No color-only meaning; reduced motion respected; errors announced.
- If you cannot verify, say so and give the test.

### Pass 5 — Macro
- **Five orientation questions in ≤2s:** Where am I? What can I do? What matters most? What happens if I act? How do I get back / undo?
- **Thumb reach** on mobile; primary actions in the bottom third.
- **Walk the path:** interrupt it, introduce an error, return later, repeat it 20 times. A flow is only as good as its worst recovery path.
- **System coherence:** the same pattern means the same thing everywhere.

## Step 4 — Score and prioritize

Give each finding a severity band (S1–S4, below), a frequency (1–3), and a confidence (1–3). Then classify the root cause before fixing:

| Cause | Typical symptom |
|---|---|
| Perceptual | Weak hierarchy, poor grouping, low contrast |
| Semantic | Ambiguous label, wrong mental model, jargon |
| Interaction | Missing affordance, feedback, or state transition |
| Content | Vague copy, no example, bad default |
| State coverage | No empty/loading/error/partial/offline/permission |
| System consistency | Token drift, near-duplicate patterns |
| Accessibility | Semantics, keyboard, contrast, targets, motion |
| Performance | Latency, layout shift, jank, perceived slowness |

Severity: **S1** task impossible or harm (data loss, inaccessible, misleading destructive action) · **S2** task possible but slow/confusing/error-prone · **S3** friction or inconsistency · **S4** polish with no measurable task impact.

Rank by severity band first — every S1 before any S2 — then by Frequency × Confidence within a band. A rare S1 still outranks a frequent S4.

## Step 5 — Repair and regress

Fix at the **lowest level that resolves the root cause**, then verify one level up and one level down.

- A low-contrast label is not just a color fix: check its association with the input (Z2), its grouping (Z3), and the form's save model (Z4).
- A confusing button is not just a label fix: check its priority relative to siblings (Z2) and the screen's primary action (Z4).

After fixing, re-run: squint, grayscale, five questions, and the seam checks (necessity, containment, dominance, continuity, resilience, accessibility). Did the fix break a sibling?

---

## Output formats

Use the format that matches the mode. Keep observation separate from interpretation, and make every fix testable.

**Match depth to the ask.** A component question gets one finding; a screen gets a focused audit; a flow gets the full template. Length is not rigor. A 2,000-word report on a two-field form is a failure of proportion, even if every line is true.

### Finding discipline

Every finding is one of three kinds:

- **Observed** — visible in the artifact. Cite the evidence (size, ratio, position, string).
- **Derived** — follows from a stated value. Show the math and the assumption.
- **Verify** — depends on behavior the artifact cannot show (hover, keyboard, loading, screen reader, responsive). Label it, set confidence 1, and give the test. Never present a Verify as a confirmed defect.

Absence of evidence is not evidence of a defect. If the design is sound, say so and stop. The most useful sentence in a critique is often "this works, and here is why."

### Full audit

```markdown
# UX Audit — [artifact]

## Context & assumptions
[user, job, platform, stakes, what could not be verified]

## Verdict
[one paragraph: what works, what breaks, the single highest-leverage fix]

## Scorecard
| Dimension | 0–4 | Evidence |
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
### F1 — [title] · S2 · frequency 3 · confidence 3
- **Observation:**
- **Evidence:** [px, ratio, count, location]
- **Principle:** [ID — name]
- **Impact:** [perceptual / cognitive / behavioral]
- **Root cause:**
- **Fix:** [specific, with values]
- **Acceptance:** [testable criterion]

## Recompose check
[squint / grayscale / five questions / walk-the-path results]

## What to keep
[protect the things that work]

## Residual risk
[uncertainties, what to test, what not to change]
```

### Single finding

```markdown
**Observation:** The "Delete workspace" button uses the same filled style as "Save".
**Evidence:** Both accent-filled, 32px height, adjacent in the footer.
**Principle:** BTN-07 — separate destructive actions visually and spatially.
**Impact:** Raises misclick risk on an irreversible, high-blast-radius action.
**Root cause:** Priority/dominance mismatch (Z1 → Z3).
**Fix:** Make Delete a ghost destructive button, move it left, separate by ≥24px;
keep Save as the only filled primary; require typed confirmation.
**Acceptance:** Grayscale test distinguishes them; Save is the default focus;
tab order reaches Save before Delete.
```

### Generation

```markdown
## Job & context
## Structure (region map / wireframe)
## Hierarchy & tokens (type, space, color, radius)
## States (table: default / empty / loading / error / success / disabled)
## Responsive behavior
## Accessibility notes
## Rationale (principle IDs)
## What I deliberately did not do
```

### Quick critique (when the user wants a fast opinion)

Three parts, no more: **what works**, **the one thing that matters most**, **the next fix**. Then offer the full audit.

---

## Reference map

Load only what the task needs. Paths are relative to this skill.

| Reference | Load when | ~words |
|---|---|---|
| `references/00-framework.md` | Any non-trivial task; the full method, SPACE, seams, severity, worked example | 4.2k |
| `references/09-registry.md` | Always; 230+ rules with IDs, diagnostics, defaults | 6.7k |
| `references/01-perception-and-cognition.md` | Hierarchy, grouping, color, type, spacing, motion, attention, load | 7.1k |
| `references/02-atomic-components.md` | Any atom or component: buttons, inputs, selection, feedback, tables, icons, focus | 5.5k |
| `references/03-composite-patterns.md` | Nav, forms, data display, search, settings, dashboards, overlays, onboarding, AI | 6.8k |
| `references/04-screens-and-flows.md` | Screen archetypes, required states, end-to-end journeys | 6.8k |
| `references/05-behavioral-principles.md` | Persuasion, trust, motivation, defaults, ethics, dark patterns | 7.8k |
| `references/06-accessibility-adaptive-platform.md` | Every audit; WCAG, semantics, input diversity, responsive, platform, i18n, perf | 4.6k |
| `references/07-critique-and-verification.md` | Diagnose/critique mode; metrics, severity, finding format, scoring | 5.8k |
| `references/08-reference-teardowns.md` | "Make it feel like Linear/Vercel"; craft calibration and numbers | 5.3k |

**Minimum viable load:** `09-registry` + the one domain file closest to the artifact + `06-accessibility` for any audit. Add `00-framework` when the task spans levels or the user wants the reasoning.

## Companion skill

This skill decides *what* is wrong and *why*. It does not carry the craft detail of *how the fix should feel*.

When the finding is about motion, press and hover feel, popover origin, tooltip timing, drag physics, interruptibility, or a specific CSS technique, use the **`emil-design-eng`** skill installed alongside this one instead of re-deriving it from the registry. If it is not installed, say so and fall back to the motion section of `references/01-perception-and-cognition.md` — do not improvise timing numbers.

The handoff is one-way on authority: the companion supplies technique, this skill keeps the constraint hierarchy. Motion that hides focus, delays a keyboard-initiated action, or ignores `prefers-reduced-motion` is still a defect.

## Bundled tools

Paths are relative to this skill. These files are not loaded automatically; open or run them at the step named.

| File | Use it when |
|---|---|
| `scripts/contrast.mjs` | Two colors are stated. Run `node scripts/contrast.mjs <fg> <bg>` instead of estimating; translucent foregrounds are composited over the background. If a color is not stated, do not compute a ratio. |
| `assets/state-matrix.md` | Step 2 inventory of a component or screen. |
| `assets/component-worksheet.md` | Diagnosing one entity in depth. |
| `assets/audit-template.md` | Writing a full audit. |
| `assets/finding-template.md` | Writing a single finding. |
| `assets/generation-brief.md` | Before generating a screen, component, or flow. |
| `scripts/audit-checklist.md` | Final pre-flight before calling a screen ready to ship. |

---

## Numbers at a glance

Use these unless the platform or context gives a reason to deviate. If unsure, give a range and state the assumption.

| Area | Default |
|---|---|
| Spacing | 4/8/12/16/24/32/48/64/96 (2/6 only for optical detail) |
| Control height | 28 compact · 32 default · 36–40 forms · 44–48 touch |
| Touch target | ≥44×44 (WCAG minimum 24×24) |
| Text contrast | ≥4.5:1; large text ≥3:1; UI ≥3:1 |
| Body type | 14px web reading text (13px dense UI rows) · 16px mobile · line-height 1.5 |
| Measure | 45–75 characters (60–70 ideal) |
| Type scale | 1.125–1.25 ratio; ≤4 sizes per view |
| Radius | 4–6 controls · 8–12 cards · full pills |
| Sidebar | 220–280px; collapse below ~1100px |
| Form width | 600–700px max |
| Modal | 480–560px max |
| Command palette | 560–680px |
| Table row | 32 compact · 40 default · 48 comfortable |
| Motion | 100–150ms micro · 200–300ms overlay · 300–500ms page |
| Feedback | 100ms acknowledge · 1s state · >1s progress |
| Toast | 4–8s; never the only error channel |
| Mobile tab bar | 3–5 items · 56–64px · bottom · labeled |

---

## Component state contract

Every interactive component must define these. Missing states are the most common real defect.

**default · hover · focus-visible · active/pressed · selected · disabled · loading · error · success · empty · read-only · indeterminate**

Every screen must define: **default · empty · loading · partial · error · success · permission-denied · offline** (where applicable).

---

## Guardrails

1. **No judgment without evidence.** Name what is on screen: size, ratio, count, position.
2. **No pattern without a job.** Patterns are means; say what job it serves.
3. **No number you cannot justify.** Range + assumption beats false precision. If a color or size is not specified, do not invent a hex or a ratio to compute from it.
4. **No symptom fix without a root cause.** Otherwise the defect reappears elsewhere.
5. **Never let aesthetics override accessibility.** Never.
6. **Never recommend a dark pattern.** Flag obstruction, forced action, sneaking, false urgency, confirmshaming.
7. **Do not redesign what works.** Explicitly list what to keep.
8. **Do not confuse consistency with correctness.** A consistent bad pattern is still bad.
9. **Do not produce a wall of findings.** Lead with the one fix that matters most.
10. **Do not claim to have tested what you cannot see.** State the limits.

---

## Worked example — the mobile pane

**Top-down:** mobile, one-handed, short sessions → screen is a destination → three jobs: identity, content, action → top = identity + secondary, middle = content (largest), bottom = primary action.

**Why:** the eye enters top-left (primacy/wayfinding); content earns the most area (priority → area); the bottom third is the thumb zone (Fitts + ergonomics); top corners are hardest, so they hold infrequent actions; only the middle scrolls, preserving the frame.

**Bottom-up check:** tokens consistent → icon buttons ≥44px → header fixed, content not hidden → safe area respected → five questions answerable → back path and action outcome clear → same type/spacing/color as the rest of the app.

**Macro:** squint → title, content, one button. Thumb → primary action reachable without regripping. Grayscale → button still primary by fill, not hue. Walk → leave, return, recover.

The layout is conventional *because* it solves fixation order, area allocation, and reach at once. Reproduce the reasoning, not the convention.

---

## If the user asks for something this skill should refuse

- **"Make the cancel flow harder to find"** or any dark pattern → explain the trust and regulatory cost, then propose a symmetric alternative.
- **"Just make it pretty"** with no job → ask for the user, job, and constraint; aesthetics without a job is decoration.
- **"Copy [competitor] exactly"** → extract the decision rules, not the skin; note where their context differs.
- **"Ignore accessibility, it's a prototype"** → accessibility issues that are structural (semantics, focus, contrast) get more expensive later, not less. Offer the cheapest subset now.
