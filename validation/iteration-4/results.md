# Validation Report — Iteration 4

Four remaining cases, completing the ten-case suite. Each ran in a fresh agent with only the skill and the artifact.

| Case | Mode | Findings | Score | Key result |
|---|---|---|---|---|
| `empty-list` | Diagnose · Z4 | 5 | 10/10 | "No issues" is a label, not a state; specified six distinct empty states; found missing create and filter state |
| `a11y-nav` | Diagnose · Z3 | 8 | 10/10 | Zero tab stops, no accessible names, `div` logo, color-only current, 2.85:1 footer; one structural rewrite |
| `onboarding-generation` | Generate · Z5 | 595-line spec | 10/10 | Reuses the normal new-project path; no fake progress; failure names stage/cause/fix; build log deliberately not a live region |
| `conflict-resolution` | Resolve · Z2–Z3 | 142 lines | 10/10 | Separates row pitch from hit area; pointer 32/32; touch 40 with no inline targets; rejects split-the-difference |

## Notable quality signals

- **Empty state:** distinguished first-use, filtered-empty, search-empty, error, permission, and loading — and refused to "fix" it with an illustration.
- **Accessibility:** refused the tempting bad fix (`tabindex="0"` on divs plus a global `aria-label`) and named it as the same failure with more code.
- **Onboarding:** made onboarding the first run of the normal flow rather than a separate mode — the strongest possible answer to setup fatigue.
- **Conflict:** used a physical constraint (hit areas in the same column cannot overlap) to reject three plausible answers and justify the fourth. Its prompt asked it not to split the difference and to include acceptance tests; the no-skill baseline later reached the same core move (separate row height from target size) without that instruction.

## Suite result

All ten cases pass. See [`../benchmark.md`](../benchmark.md) for the scored table, deductions, and threats to validity.
