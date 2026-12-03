# Contributing

Thanks for considering a contribution. This project is an experiment in making UX reasoning testable, so the most valuable contributions are **counter-evidence**, **new eval cases**, and **domain depth** — not more opinions.

By participating, you agree to the [Code of Conduct](CODE_OF_CONDUCT.md).

---

## What we need most

| Contribution | Why it matters | Effort |
|---|---|---|
| **Counter-evidence** | A rule that is wrong, overstated, or context-bound | Low |
| **New eval case** | Proves the skill catches or avoids a defect | Medium |
| **Domain reference** | Motion, AI-native UI, B2B vs consumer, cross-cultural conventions | High |
| **Accessibility field data** | Real failure patterns and their impact | High |
| **Translation** | Makes the method usable beyond English | Medium |
| **Typo / clarity fix** | Low glamour, high value | Low |

---

## Evidence standard

Every principle must answer four questions:

1. **Mechanism** — why does this work in perception, cognition, or behavior?
2. **Scope** — at which zoom levels (Z0–Z6) and in which contexts does it hold?
3. **Diagnostic** — what test would show that it is violated?
4. **Evidence** — a citation, a study, or a clearly labeled practitioner observation.

Behavioral claims carry an evidence grade:

- **A** — robust, replicated experimental evidence.
- **B** — good evidence, context-dependent or field-dominated.
- **C** — plausible, mixed, or largely correlational.
- **D** — weak/contested; a hypothesis, not a rule.

Do not present C/D claims as law. If a popular claim is folklore — 7±2 menu items, the 3-click rule, "users don't scroll," universal color psychology — flag it in the folklore ledger rather than repeating it.

---

## Adding a principle

Add it to the relevant section of `research/10-principle-registry.md`, using the existing table format:

| Field | Requirement |
|---|---|
| `ID` | Stable, unique, family prefix (`BTN-07`) |
| `Rule` | Imperative and testable — not "consider hierarchy" |
| `Mechanism` | The perceptual/cognitive reason |
| `Zoom` | Where it applies |
| `Diagnostic` | One question or test |
| `Default` | Numbers/ranges, or "—" |
| `Exceptions` | When it yields, and to what |

If the rule changes the skill's behavior, update the matching reference in `ux-design/references/` and, if needed, `ux-design/SKILL.md`.

---

## Adding an eval case

Add it to `ux-design/evals/cases.md` with:

- **Prompt** — what a real user would type.
- **Artifact** — screenshot description, code, or flow.
- **Planted defects** — what is actually wrong.
- **Expected findings** — principle IDs and fixes.
- **Must not** — false positives the skill should avoid.
- **Scoring** — recall, precision, mechanism, fix quality, judgment.

Precision matters more than recall. A skill that invents problems is worse than one that misses a minor issue.

---

## Style

- Plain language. Sentence case. Active verbs.
- Numbers with ranges and assumptions; never false precision.
- No dark patterns, no engagement-hacking advice, no "make the cancel button harder to find."
- Distinguish observation from interpretation.
- Prefer "this fails because…" over "this is bad."

---

## Local checks

```bash
# Contrast helper
node ux-design/scripts/contrast.mjs "#8a8f98" "#0f1011"

# Structure + frontmatter + registry uniqueness
bash scripts/check.sh
```

---

## Pull requests

1. Open an issue for anything larger than a typo.
2. Keep a PR to one concern.
3. Say what evidence you used and what you are unsure about.
4. If you change a rule, note the downstream files you updated.
5. Expect review to ask "what would falsify this?" — that is the point.

---

## What we will decline

- Advice that depends on deceiving users.
- "Best practice" with no mechanism or source.
- Aesthetic preferences presented as universal rules.
- Claims about accessibility compliance without a test.
