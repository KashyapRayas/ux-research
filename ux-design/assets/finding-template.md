# Finding Template

Keep it to one screen. Observation and interpretation are separate lines.

```markdown
### [Short title] · S[1–4] · freq [1–3] · conf [1–3]

**Observation**
What is literally there.

**Status**
Observed / Derived / Verify — see the finding discipline in SKILL.md. A Verify
finding is a test, not a defect; set confidence 1.

**Evidence**
Numbers, positions, states, counts. "The label is #8A8F98 on #0F1011 at 11px"
not "the label is hard to read."

**Principle**
`[ID]` — [name]. One sentence on the mechanism.

**Impact**
What the user does, fails to do, or feels — and why.

**Root cause**
One of: perceptual / semantic / interaction / content / state coverage /
consistency / accessibility / performance. If two, name the upstream one.

**Fix**
Specific and buildable. Values, not adjectives.

**Acceptance**
A test someone can run: "Tab reaches Save before Delete", "grayscale still
distinguishes primary", "error text is announced by the screen reader".
```

## Severity guide

| Level | Definition | Action |
|---|---|---|
| **S1** | Task impossible, harm, data loss, inaccessible, misleading destructive action | Before ship |
| **S2** | Task possible but slow, confusing, or error-prone; meaningful drop-off | This cycle |
| **S3** | Friction or inconsistency users work around | When nearby |
| **S4** | Craft issue with no measurable task impact | Batch |

Priority: severity band first (every S1 before any S2), then Frequency × Confidence within a band. Do not let a frequent S4 outrank a rare S1.
