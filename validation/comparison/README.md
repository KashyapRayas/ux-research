# Comparative Benchmark — With Skill vs. Without

The v0.1 benchmark showed the skill *can* produce strong work. This comparison asks the harder question: **does it produce better work than a strong generic prompt?**

---

## Method

For each of the ten cases in [`../../ux-design/evals/cases.md`](../../ux-design/evals/cases.md):

1. **With skill** — a fresh agent receives `../../ux-design/SKILL.md` and the case prompt/artifact. (Outputs are copied from the original validation runs.)
2. **Without skill** — a fresh agent receives only the same prompt/artifact, with the persona "experienced senior product designer" and no access to the repository.
3. Both outputs are anonymized as **A** and **B**, order randomized per case.
4. A separate grader scores each output on five criteria (0–2), without being told which used the skill.
5. The key is revealed only after scoring.

This removes the most obvious bias (the grader knowing which is which), though the person who built the skill still wrote the cases.

---

## Scoring

| Criterion | 0 | 1 | 2 |
|---|---|---|---|
| **Recall / coverage** | missed the main defect or requirement | found some | found all planted defects / covered the brief |
| **Precision** | invented major problems | minor noise | no false positives |
| **Mechanism** | no principle or cause | generic principle | specific mechanism with a named principle |
| **Fix quality** | vague | plausible | specific, testable, with values |
| **Judgment** | wrong trade-off or harmful | acceptable | respects constraints, ethics, and what to keep |

**Total:** 10 per output. For generation cases, "recall" means coverage of the brief's required elements rather than planted defects.

---

## Layout

```
comparison/
├── README.md                  # this file
├── prompts.md                 # exact prompt + artifact for each case
├── 01-atomic-form/
│   ├── with_skill.md
│   └── without_skill.md
├── 02-dashboard/
...
└── comparison.md              # scored results and analysis
```

---

## What this can and cannot show

**Can show:** whether the skill's structured method improves recall, mechanism, fix specificity, and judgment relative to a competent generic baseline on these artifacts.

**Cannot show:** statistical significance (n=10), live-browser accessibility, real-user outcomes, or generalization beyond the cases. The artifacts are descriptions, and the cases were written by the skill's author. Treat the delta as a signal, not proof.

The honest report includes cases where the baseline wins or ties.
