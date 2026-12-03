# Comparative Benchmark — With Skill vs. Without

The self-graded benchmark ([`../benchmark.md`](../benchmark.md)) shows the skill *can* produce strong work. This comparison asks whether it produces better work than a strong generic prompt. **Read [`comparison.md`](comparison.md) for the corrected results: the run had flaws that limit what it can show.**

---

## Method, as actually run

For each of the ten cases in [`../cases.md`](../cases.md):

1. **With skill:** the output from the original validation runs, produced by an agent that read `../../ux-design/SKILL.md`. Its prompt asked for the skill's output format and, in cases 06, 09 and 10, stated the behavior under test. See [`prompts.md`](prompts.md).
2. **Without skill:** a fresh agent with the same task and artifact text, the persona "experienced senior product designer," and no repository access.
3. Both outputs were relabeled **A** and **B** in random order.
4. One grader per group of cases scored both outputs on five criteria (0–2) without being told which used the skill. The graders' expected findings were written after the outputs had been read.
5. The key was revealed after scoring.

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
├── README.md          # this file
├── comparison.md      # corrected results and analysis
├── prompts.md         # task/artifact text, and how the two conditions' instructions differed
├── 01-atomic-form/
│   ├── with_skill.md
│   └── without_skill.md
├── …                  # one folder per case
├── grading/
│   ├── grader-1.json  # cases 01, 02, 03, 09
│   ├── grader-2.json  # cases 04, 05, 10
│   ├── grader-3.json  # cases 06, 07, 08
│   ├── regrades.json  # second gradings of 06–08 (reliability sample; not in the totals)
│   └── key.json       # A/B → condition
├── anonymize.py       # builds the blind A/B copies
├── compile.py         # maps grades back to conditions
└── results.json
```

---

## What this can and cannot show

**Can show:** qualitative differences between the two conditions' outputs on these artifacts.

**Cannot show:** the size of the effect. Prompts differed, rubrics leaned toward the skill's answers, each case had one grader and one run per condition, and the artifacts are descriptions. The end of [`comparison.md`](comparison.md) lists what a decisive rerun needs.
