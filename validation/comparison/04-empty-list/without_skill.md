# Why This Page Feels Broken

## Short answer

The page is not empty — it is *ambiguous*. Four different realities look identical here: (1) the list is genuinely empty, (2) filters silently exclude everything, (3) the data failed to load, (4) nothing has been created yet. The user cannot tell which one they are in, and every action that would resolve the ambiguity has been removed. That's what "broken" feels like: not an absence of content, but an absence of explanation and of a way out.

A blank white canvas is the single loudest possible signal that something crashed. Users read blankness as failure far more readily than they read it as "zero results."

## The specific failures, in order of severity

### 1. There is no way to act (the fatal one)

Empty states exist to move users forward. This one offers no exit:

- No **Clear filters** button — so if the emptiness is filter-induced, the user's only recovery is manual chip-by-chip removal, which they can't even see because...
- No **active filter chips** are shown. The filter bar appears to be in a default state. If filters *are* applied, the UI is actively lying about it.
- No **New issue / Create issue** button — so even the happy path, "you have no issues yet, start one," is blocked. The primary action of the page vanishes exactly when it is most needed.
- No secondary actions either: no import, no refresh/retry, no link to docs, no "view all projects."

The user has been handed a dead end with no explanation. That's the definition of feeling broken.

### 2. "No issues" is asserted, not explained

A single tiny line at the top-left is the weakest possible empty state. It reads as a system log line, not as communication. Problems:

- **Position:** top-left, aligned to where content *would* start, so it looks like a truncated or failed render rather than a deliberate message. It is visually indistinguishable from a stray fragment of the list.
- **Scale:** tiny type in a vast white field makes the emptiness feel accidental. The eye finds no anchor and concludes the paint didn't finish.
- **Wording:** "No issues" is a *status*, not a *sentence*. It doesn't say why, doesn't say what to do, doesn't distinguish "none exist" from "none match."
- **Tone:** no icon, no illustration, no heading, no supporting line. There's nothing to reassure the user that the app is working correctly and this is a valid state.

### 3. It cannot distinguish "zero results" from "zero matches"

These are completely different messages and they demand different copy and different actions:

| Situation | What the user needs to hear | What they need to do |
|---|---|---|
| No issues exist yet | "No issues yet. Create your first issue to start tracking work." | Create issue |
| Filters exclude everything | "No issues match these filters." | Clear filters (and see which filters) |
| Load failed | "Couldn't load issues. Retry." | Retry |
| No permission | "You don't have access to this project's issues." | Request access |

The current page says "No issues" for all four. If filters *are* applied but hidden, the page is worse than unhelpful — it's misleading, and the user will conclude their data was deleted.

### 4. The filter bar is in an indeterminate state

A filter bar with no chips and no count is a filter bar the user cannot audit. Two things are missing:

- **Visible chips for every active filter**, each individually dismissible.
- **A count or summary** ("Showing 0 of 148", "3 filters applied"). The count is the cheapest possible disambiguator: if it says "0 of 148," filters are the cause. If it says "0 of 0," the list is genuinely empty. Without it, the user is guessing.

Also absent: a **"Clear all"** affordance in the bar itself, which is where users reach for it first.

### 5. The void has no structure

A blank white region of this size reads as an unrendered container. Even when empty, the page should communicate its skeleton:

- Keep the **column headers / table frame** so the user sees "this is a list, currently with nothing in it," not "this is a hole."
- Or, if switching to a centered empty state, **commit to it** — vertically and horizontally center the message block in the content area rather than stranding a line in the corner.

Right now it is neither a structured empty table nor a proper centered empty state. It's the worst of both.

### 6. No reassurance that the app is healthy

Blank + silent + no actions = "it's broken." Users will refresh, assume an outage, or file a support ticket. Small signals fix this cheaply: a muted illustration or icon, a clear heading, a supporting sentence, and one obvious primary button. These are not decoration; they are the proof that the page rendered on purpose.

## What it should be

A centered empty state occupying the content area, with:

1. **An icon or light illustration** — neutral, not alarming.
2. **A heading that names the situation** — "No issues yet" *or* "No issues match your filters."
3. **One supporting line** — the *why* and the *what next*, in plain language.
4. **A primary action** — "New issue" (empty) or "Clear all filters" (filtered). Exactly one primary; a secondary like "Import" or "Retry" only if relevant.
5. **A visible filter summary** — chips with individual dismiss, plus "0 of N" so the cause is never a guess.

Filtered-empty and truly-empty must be two distinct components, each with its own copy and its own primary action. A single "No issues" string serving both is the root bug.

## Root cause

The empty state was treated as a fallback string rather than as a designed screen. Every element that would give the user orientation — count, chips, clear action, create action, hierarchy, centering — was omitted, leaving a blank canvas plus a fragment of text. The page isn't visually broken; it's *semantically* broken: it withholds the information and the affordances needed to understand and escape the state.
