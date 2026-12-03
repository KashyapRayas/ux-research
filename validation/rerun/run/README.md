# Rerun Artifacts

Produced by the pre-registered protocol in [`../PROTOCOL.md`](../PROTOCOL.md). Results: [`../RESULTS.md`](../RESULTS.md).

| File | What it is |
|---|---|
| `manifest.json` | Opaque response id → case, condition, run. Conditions were hidden during grading and are revealed here. |
| `outputs/` | 60 responses: 10 cases × 2 conditions × 3 runs. |
| `key.json` | Per pair and grader, which letter was the skill response. |
| `grades/` | 20 grader files (`<case>-a.json`, `<case>-b.json`), each with three pairs. |
| `results.json` | Machine-readable output of `analyze.py`. |
| `analysis.txt` | The report printed by `analyze.py`. |

The protocol, prompts, rubrics, conditions, and analysis script were committed before any response existed. `analyze.py` was run against this folder without changes.
