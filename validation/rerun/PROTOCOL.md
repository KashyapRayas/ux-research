# Pre-registered rerun: skill vs. no-skill baseline

This file, the prompts, the rubrics, the agent messages, and the analysis script were committed and pushed before any response in this rerun existed. Anything done differently is reported in `RESULTS.md`.

## Why rerun

The first comparison ([`../comparison/`](../comparison/)) gave the skill condition extra instructions in three cases, wrote its grading rubrics after reading the outputs, used one grader per case, and ran each condition once. This rerun removes those problems.

## Design

- **Cases:** the ten cases in [`../cases.md`](../cases.md), which predate every response. [`build_cases.py`](build_cases.py) turns them into [`prompts/`](prompts/) and [`rubric/`](rubric/) mechanically.
- **Prompts:** each case's request plus its artifact description, word for word. Neither condition is told what behavior is being tested.
- **Conditions:** identical messages, except that the skill condition first reads `ux-design/SKILL.md` and follows it. Both get the same persona ("experienced senior product designer"), and neither may read other files, search the web, or use the skill tool. Exact text: [`conditions.md`](conditions.md).
- **Skill version:** `ux-design/` at commit `b0f1217`, copied into an isolated folder by [`setup_env.py`](setup_env.py).
- **Isolation:** the installed copy in `~/.claude/skills` is moved aside while the rerun runs, so no agent can load it through the skill tool. Responses are written to opaque file names, so no agent's path reveals its condition.
- **Runs:** three independent runs per condition per case: 60 responses, each from a fresh agent.
- **Pairs:** run *n* with the skill against run *n* without it: 30 pairs.
- **Blinding:** [`anonymize.py`](anonymize.py) labels each pair A/B at random (seed 20261203). Every pair goes to two graders, and the second sees the opposite A/B order, so position bias cannot push both the same way.
- **Rubrics:** taken only from `cases.md` — planted defects, expected behavior, and "must not" lists — with the skill's rule IDs removed. The scoring criteria are reworded so they don't reward the skill's vocabulary: "mechanism" means explaining the cause in any words, not citing a rule ID.
- **Grading:** per response, five criteria scored 0–2 plus any "must not" violations; per pair, a preference (A, B, or tie), its strength, and a one-sentence reason. Graders see only the task, the rubric, and the anonymized responses, and are told not to reward length, formatting, rule IDs, or jargon.

## Analysis, fixed in advance ([`analyze.py`](analyze.py))

- **Primary outcome:** mean preference, scored +1 when the skill's response is preferred, −1 when the baseline's is, and 0 for a tie; averaged within each case (3 pairs × 2 graders), then across the ten cases. 95% CI from a t-distribution over the ten case means (df = 9). A bootstrap over cases (10,000 resamples, seed 20261203) is reported as a cross-check only. In 2,000 simulated reruns with no real difference, the percentile bootstrap declared a winner 8.1% of the time and the t-interval 4.6%, against a 5% target.
- **Decision rule:** the skill outperforms the baseline only if the lower bound of the t-interval is above 0; the baseline outperforms the skill if the upper bound is below 0; otherwise the result is inconclusive.
- **Secondary:** mean total-score difference (0–10) with the same intervals; a sign test over cases; per-criterion means; "must not" violations per condition; grader agreement (percent agreement and Cohen's kappa on preferences); run-to-run spread; response length; responses that name the skill despite being told not to.
- **Failures:** a run that writes no response is rerun once with the same message; a grader that writes invalid JSON is rerun once. Both are reported.

## Limits that remain

- The same person wrote the cases, the skill, and this protocol. There are no adversarial cases from an outside author.
- Every agent and grader runs on the same underlying model.
- Artifacts are text descriptions, not live interfaces.
- Case 9's artifact calls the screen "well-built," which tells both conditions what to expect.
- The skill's house style (rule IDs, Verify labels) is recognizable, so blinding is imperfect.
