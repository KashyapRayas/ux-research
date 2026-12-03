## Short answer: it isn't broken, it's silent

Nothing on that page is technically wrong. The list renders, the filter bar renders, the empty state renders. But every element that would tell the user *what just happened* has been left out, and the remaining signals actively contradict each other. Users don't read that as "empty" — they read it as "failed."

Four things are doing the damage.

**1. The UI's own state is unreadable.** A filter is applied, but there are no chips. So the one piece of context that explains the blank page is the one piece missing. The user has to remember what they typed into the filter bar — and they're being asked to do that recall at the exact moment their confidence is lowest. That's the whole failure in one sentence: *the page knows why it's empty and refuses to say.*

**2. "No issues" is a status, not an explanation.** It answers "what" when the user is asking "why." Compare: *"No issues match your filters"* versus *"No issues."* The first tells you the emptiness is a consequence of something you did and can undo. The second sounds like a fact about the world — or worse, a bug. And when it's the only text on the page, the sentence carries the entire burden of the state, so its vagueness is expensive.

**3. A blank white field with one small grey line reads as a failure signature.** That exact composition — vast empty canvas, tiny left-aligned text, no frame, no boundary — is what a half-loaded table or a crashed render looks like. There's nothing that says "this is finished, and it's intentionally empty." The message sits at top-left, but the user's eye goes to where the rows should be, below the headers. They scan the void, find nothing, and only then may notice the one line of text they were supposed to read first. The empty state is positioned where the *chrome* lives, not where the *content* would live.

**4. There is no way out.** No clear-filters action, no create action. The user's only move is to reverse-engineer the filter bar — find the controls, figure out which one is active, undo it. That's a puzzle at the worst possible moment. Empty states without an exit are dead ends, and dead ends feel like breakage regardless of how politely they're worded.

## What the user is actually thinking, in order

> "Did it load?" → "Is this my fault?" → "What did I filter by?" → "How do I get back?" → "I'll just reload the page."

That last step is the tell. When reloading is the most legible recovery path, the page has failed. And note that a reload won't help — the filter is probably still applied. So the user concludes the product is unreliable, not that they filtered too narrowly.

## The trap: this is two empty states wearing one coat

You're conflating **"no data exists"** with **"no data matches the current filter."** They need different copy, different actions, and different tone.

- **Never had any issues** → "No issues yet." Primary action: create one. This is a beginning.
- **Filtered to zero** → "No issues match your filters." Primary action: clear the filters. This is a correction, not a beginning.

Treating the filtered case like the true-empty case is how you get the blank canvas: the true-empty state's copy ("No issues") got reused for a situation it doesn't describe, and neither state got its own recovery path.

## What to build

The fix is information and an exit, in that order. Not an illustration.

```
┌──────────────────────────────────────────────────────┐
│  No issues match your filters                        │
│                                                      │
│  Status: Open · Assignee: You · Label: billing       │
│  24 issues match without these filters.              │
│                                                      │
│  [ Clear filters ]        [ Create issue ]           │
└──────────────────────────────────────────────────────┘
```

**Say the cause first.** Lead with "match your filters," not "No issues." The first three words should tell the user this is reversible.

**Echo the active filters in plain language, inside the empty state.** Even if chips are missing from the filter bar, the empty state can list them. Better: fix the chips too, but the empty state should not depend on them. This is the single highest-value change — it converts a memory task into a reading task.

**Put a number on the alternative.** "24 issues match without these filters" proves the data exists and makes clearing feel safe rather than risky. If the count is zero too, say so, and switch the primary action to "Create issue." The copy should change based on the count, not just the state.

**Primary action clears the filter, in place.** Do not navigate away — resolve it where the user is standing. "Create issue" is secondary here, and if you keep it, be honest that a newly created issue may not match the current filter. Otherwise the user creates something, sees an empty list again, and now you've manufactured a second dead end.

**Center the block in the content region, with a visible boundary or generous framing.** Put it where the rows would be. The empty state is a piece of content; it should occupy content space, not sit in the header gutter like an error toast that forgot to leave.

## One thing not to do

Don't reach for a friendly illustration, a mascot, or "Nothing to see here!" voice. The page's problem isn't a lack of charm — it's a lack of explanation and a lack of a way out. Decoration on top of an unexplained dead end reads as the product being cheerful *at* the user. Get the logic right first; if there's still room after that, garnish is optional.
