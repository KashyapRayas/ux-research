# Reference Index

Load only what the task needs. Each file is self-contained and cites its sources.

| File | Use for | Key sections |
|---|---|---|
| `00-framework.md` | The method, any multi-level task | SPACE rubric · Z0–Z6 ladder · seam checks · five distances · context modulators · conflict resolution · audit loop · worked mobile example |
| `01-perception-and-cognition.md` | Visual hierarchy, grouping, color, type, spacing, motion, attention, load | Salience race · Gestalt laws · luminance-first color · type scale · spacing geometry · motion timing · change blindness · working memory · folklore ledger · 34-row quick reference |
| `02-atomic-components.md` | Any atom/component | 12-state model · numbers ladder · buttons · text entry · selection · dates/files · labels/validation · nav atoms · overlays · feedback · tables · icons · focus management · spec table |
| `03-composite-patterns.md` | Multi-component patterns | Navigation · headers · sidebar · tabs/breadcrumbs · command palette · forms · validation · wizards · checkout · tables · cards/charts · search · settings · dashboards · feeds · pagination · overlays · keyboard systems · onboarding · notifications · AI · decision table |
| `04-screens-and-flows.md` | Whole screens and journeys | 15 archetypes (landing, shell, list, detail, settings, auth, onboarding, checkout, dashboard, search, errors, paywall, notifications, editor, mobile) · 8 flows · ten-question screen audit |
| `05-behavioral-principles.md` | Persuasion, trust, motivation, ethics | Evidence grades · dual-process · laws · mental models · recognition/scent · disclosure · defaults/anchoring · loss aversion · social influence · peak-end · reward loops · choice architecture · trust · SDT/Fogg/COM-B · habit · dark patterns · ethical rule |
| `06-accessibility-adaptive-platform.md` | Every audit; accessibility and adaptation | WCAG 2.2 · semantics/AT · motor input · cognitive access · visual diversity · responsive/container queries · platform conventions · i18n · performance · pre-flight checklist |
| `07-critique-and-verification.md` | Diagnose/critique/repair | Review methods · zoom ladder · usability metrics · quantitative/qualitative evidence · accessibility audits · visual QA · audit protocol · root-cause tree · finding format · LLM failure modes · 0–4 rubric |
| `08-reference-teardowns.md` | Craft calibration, "make it feel like Linear/Vercel" | Linear shell/list/detail/settings/command/AI · Linear mobile · Vercel dashboard · marketing heroes · onboarding flow · shared visual DNA · 14 anti-patterns |
| `09-registry.md` | Always; the rule lookup | Top 25 rules · PERC · GEST · COLOR · TYPE · SPACE · MOTION · COG · BTN · INP · SEL · NAV · FORM · TBL · SRCH · OVL · FBK · SCR · FLOW · A11Y · BEH · CRAFT · conflict table · evidence grades |

## Reading order by task

- **Button / input / component:** `09-registry` (relevant section) → `02-atomic-components` → `06-accessibility` (targets/focus).
- **Screen review:** `09-registry` → `01-perception` (hierarchy) → `04-screens-and-flows` (archetype + states) → `06-accessibility`.
- **Flow review:** `04-screens-and-flows` (flow section) → `03-composite-patterns` (forms/checkout) → `05-behavioral-principles` (loss aversion/trust) → `07-critique`.
- **Generation:** `00-framework` (structure) → relevant domain file → `08-reference-teardowns` (craft) → `06-accessibility`.
- **Ethics:** `05-behavioral-principles` (dark patterns + ethical rule) → refuse and propose a symmetric alternative.
- **System / design system:** `09-registry` (CRAFT) → `02-atomic-components` (states) → `01-perception` (tokens) → `06-accessibility`.

## Note on numbering

`09-registry.md` is the skill's registry, built from the research library's `10-principle-registry.md`. References to `09-registry` inside these files are correct for the skill package.
