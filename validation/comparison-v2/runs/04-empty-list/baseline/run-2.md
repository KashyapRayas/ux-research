# Why this page feels broken

Because the page is showing the *absence of content* without showing the *reason for the absence* — and those are two completely different screens that this design has collapsed into one.

## The core problem: "empty" is ambiguous

An issue list can be empty for at least four reasons: nothing has been created yet, everything is resolved, filters are excluding everything, or the data failed to load. The user cannot tell which. The filter bar is present but shows **no chips and no count**, which is the most damaging detail on the page. It reads as "filters may be applied, but we're not telling you." So the blank area becomes a question with no answer: *is there nothing here, or am I not seeing what's here?* That uncertainty is what people experience as "broken" — not the whiteness itself, but not knowing whether the whiteness is correct.

## Why each element contributes

**The blank white field.** At desktop width, a large unbroken white area under a normal header and sidebar reads as a failed render. Users have learned that empty content regions mean loading, permission errors, or a bug. The chrome around it looking healthy makes the void look *more* suspicious, not less — the frame loaded, the content didn't.

**"No issues" in the top-left.** This is the worst-placed element on the page. An empty state is a focal message; a single low-emphasis line parked in the corner behaves like a debug label or an unfinished string. It confirms the absence but explains nothing, and its placement fights the eye's expectation of a centered, deliberate state. It also says "No issues" rather than "No issues yet" or "No issues match your filters" — a flat, terminal statement with no next step and no tone.

**No clear-filters control.** With no chips visible, the user can't verify what's active, and with no reset, they can't escape a state they can't see. This is a trap: the cheapest possible recovery path is missing.

**No create action.** The page offers zero forward motion. There is no primary button anywhere in the content area, so the user's only options are to navigate away or refresh. An empty state's job is to be the *most* actionable screen in the product, and this one is the least.

**No count.** The filter bar's silence on "0 issues" removes the one piece of information that would make the emptiness legible: a zero result is a fact, not a mystery.

## What it should do instead

1. **Make the state explicit and distinct.** Separate copy for "no issues yet" vs. "no issues match these filters," with an icon and a one-line explanation of *why* the list is empty.
2. **Always show filter truth.** Render "0 issues" in the filter bar and surface active filters as chips even when there's only one; never let the bar be silent about scope.
3. **Give one primary action per state.** "Create issue" for a genuinely empty list; "Clear filters" (primary) plus "Create issue" (secondary) when filters are hiding results.
4. **Center and size the message.** A short headline, supporting line, and action, vertically centered in the content area — treat it as designed content, not a status string.
5. **Cover loading and error separately.** A skeleton and a retry state prevent this screen from absorbing failures and teaching users that blank means broken.

The page feels broken because it withholds the two things an empty state must never withhold: **the reason** and **the way out**.
