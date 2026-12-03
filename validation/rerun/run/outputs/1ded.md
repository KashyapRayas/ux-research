# Why this page feels broken

Because it is telling you three different things at once, and none of them is the truth.

The truth is: **a filter returned zero matches.** That is a normal, valid outcome. But the page renders it with the visual grammar of "there is nothing here," "nothing loaded," and "something failed" all at the same time — and it hides the one piece of information that would explain it. Your instinct is right. This isn't an aesthetic complaint; the screen is failing its first job, which is to answer *what am I looking at?*

## The three contradictions

**1. A filter is applied, but the UI says no filter is applied.**
The filter bar is present and the results are filtered, yet the chip row is empty. That is the root of the "broken" feeling: the user can see the *effect* of a filter and none of its *cause*. A result set that doesn't match its controls reads as a bug, not a state. Either the chips aren't rendering (a state-desync bug — the query reads from the URL while the chip row reads from local state, or the filter came from a saved/default view), or the filter is a default view like "Open" that was never represented in the first place. Both produce the same experience: the list is lying about why it's empty.

**2. "No issues" describes the world when it should describe the query.**
There is a large difference between *"you have no issues"* and *"none of your 128 issues match this filter."* The copy asserts the first. If the user knows they have issues — and they usually do — the sentence contradicts their memory. That's the moment the page stops feeling empty and starts feeling like data loss. The first line of a filtered-empty state should reassure before it explains: nothing is gone, the view is just narrow.

**3. A terminal state with no exit.**
No clear-filters action, no create action. The only ways out are guessing which filter to change or using the browser back button. A dead end at the exact moment the user is confused is what converts confusion into distrust.

## Why the blankness specifically reads as breakage

The layout still argues "here is a list": header, filter bar, column structure, a content region sized for rows. Then the body delivers one small gray sentence in the top-left — sitting exactly where row one would be. That's the signature of a default table "empty text" prop: the message is occupying the *position of a row*, not the *position of an answer*.

So the eye enters top-left, finds a 12–13px string at metadata weight, and has nowhere to go. The content region has no dominant element, no optical center, no mass. Empty is indistinguishable from unfinished: with no skeleton, no result count, and no message at page scale, a user cannot tell "finished, zero results" from "still loading" or "failed to paint." And in a work tool, a blank list triggers the oldest fear there is: *did my data disappear?*

## The fix

**P1 — Make the filter visible next to its result.** Render active filters as chips with field, value, and a per-chip remove, plus a "Clear all" beside them. If more than four, collapse to "+2 more." If the filter is a built-in view ("Open"), represent it too — tabs with counts are the cleanest form: `All 128 · Open 0 · Closed 128`. Zero counts belong in the tab, visible before the user clicks. Then check whether the missing chips are a rendering bug; if the URL says `?status=open&assignee=me` and the chip row is blank, fix that first. This one change converts an inexplicable blank into an explained result.

**P2 — Replace the row-level text with a composed empty state.** One block, max ~440px wide, horizontally centered in the list region, sitting roughly a third of the way down (not dead-center of the viewport — keep it anchored to the content, below the toolbar). Title 16–18px medium; one sentence at 14px; two actions. Something like:

> **No issues match these filters**
> All 128 issues are still here — none are open and assigned to you.
> **[Clear filters]**  [New issue]

The first clause answers the anxiety, the second explains the cause in the filter's own words, and the actions are the two things a person actually wants: widen the view, or add to it. Use the real numbers when you have them; "128" is doing more work than any illustration could.

**P3 — Keep create reachable at all times.** A list's job when it has zero rows is still "create." Put "New issue" in the page header as the single primary action, and repeat it in the empty state as a secondary — the empty state is a legitimate second home for it, not a duplicate.

## Don't collapse the five states into one sentence

The current screen says "No issues" for at least four different situations. They need different copy and different actions:

| State | Copy | Action |
|---|---|---|
| First use, truly empty | "No issues yet — issues track work from open to done." | **Create issue**, plus one example row |
| Filtered to zero | "No issues match these filters. All 128 are still here." | **Clear filters**, New issue |
| Loading | Skeleton rows at real row height | — |
| Load failed | "Couldn't load issues. Your filters are still applied." | **Retry** |
| No permission | "These issues aren't shared with you." | **Request access** |

Also announce the result count in a polite live region when a filter is applied, and make the empty-state title a real heading so a screen-reader user tabbing by heading hears the state instead of silence. If the empty state replaces content after an action, move focus to that heading.

## What to keep

The filter bar staying visible is correct — don't navigate away, don't modal it, and above all don't silently clear the filter to "fix" the emptiness. Changing the user's query without telling them is worse than showing zero results. The honesty of "No issues" is also right in spirit; it just needs to be a statement about the query, at page scale, with a way forward.

## Check before you build

Confirm whether the chip row is broken or the filter is an unrepresented default view; the fix differs, and the first is a bug. Then verify the zero-result state at 320px (the block shouldn't crowd the toolbar) and with a screen reader (count and state announced, heading reachable). If the filter came from a link someone shared, the state should survive reload — the receiver should land on the same explained zero, not a mystery.
