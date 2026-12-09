# emil-design-eng

A companion skill to [`ux-design`](../ux-design/SKILL.md). It carries the craft layer: how a control should *feel* once you have decided what it should do.

**Vendored, not written here.** Upstream is [emilkowalski/skills](https://github.com/emilkowalski/skills), path `skills/emil-design-eng`. The copy here matches upstream at commit [`fba220c`](https://github.com/emilkowalski/skills/commit/fba220cc17cf5699e925e6b7eac006c36eed0d00) (2026-12-08). Licensed MIT, © 2026 Emil Kowalski — see [LICENSE](LICENSE). The origin is stated here and in the repository README so the attribution travels with the files.

**One local change:** two references to the upstream sibling skill `choreograph` (not shipped in this repository) were inlined so the skill has no dangling links. Everything else is verbatim.

## Why it is a separate skill

The two skills answer different questions, and mixing them would blur both:

| Question | Skill |
|---|---|
| What is wrong, why, and what is the evidence? | `ux-design` |
| What should the fix be, and how should the interaction move? | `ux-design` + `emil-design-eng` |
| How does a press, hover, popover, tooltip, drag, or transition feel? | `emil-design-eng` |

`ux-design` is evidence-graded: every claim is Observed, Derived, or Verify, and rules carry IDs. This skill is craft judgment — the accumulated detail of shipping polished interfaces. It is deliberately **not** folded into the principle registry, because it is practitioner knowledge, not graded research. Keeping it separate keeps the registry honest.

## Direction of authority

The handoff goes one way:

- `emil-design-eng` supplies **technique**: exact properties, curves, durations, origins, interruptibility, CSS mechanics.
- `ux-design` keeps the **constraint hierarchy**: safety and accessibility → comprehension → efficiency → consistency → delight.

So if the companion's advice would hide a focus ring, animate a keyboard-initiated action, or ignore `prefers-reduced-motion`, it is wrong in that context. The companion already says most of this; `ux-design` is the tiebreaker when it does not.

## What is not included

- `choreograph`, `animate`, `gestures`, and the rest of the upstream collection. They are excellent, but they solve narrower build problems than this repository's audit scope. Take them from upstream directly.
- The upstream `ui-cheatsheet.md` and `performance-cheatsheet.md`, which sit at the repository root rather than inside this skill.

## Files

```
emil-design-eng/
├── SKILL.md   # verbatim upstream skill (two sibling links inlined)
├── LICENSE    # upstream MIT license, © 2026 Emil Kowalski
└── README.md  # this provenance note
```
