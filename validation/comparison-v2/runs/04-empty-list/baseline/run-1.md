# Why this page feels broken

It feels broken because the page is giving the user a **verdict without an explanation, and a dead end without an exit**. Everything the user can see — sidebar, header, filter bar — looks alive and functional. The one region that should carry the answer, the content area, is silent. The result reads less like "you have no issues" and more like "something failed to load."

Below is the specific diagnosis, then how I'd fix it.

## The failures, in order of severity

**1. It doesn't say which empty state this is.**
There are two completely different facts a list can communicate: *you have never created an issue* and *your filters match nothing*. They require opposite next actions — "create one" versus "widen or clear your filters." The page provides no signal either way. No active chips, no filter count, and no match count means the filter bar looks decorative rather than applied, so the user can't tell whether they are seeing an empty dataset or a hidden one. That ambiguity alone is what makes the page feel untrustworthy: the user cannot verify what they're looking at.

**2. There is no way out.**
No "Clear filters," no "Create issue." The user's most likely intent — either reset the view or start the thing the page is for — has no target. A blank region with no actionable control is the definition of a dead end.

**3. The "No issues" line is visually buried.**
A small text label pinned to the top-left of a large empty area reads as leftover debug text or a failed render, not as a deliberate message. Empty states are a focal moment; this one is styled like a footnote. The void around it dominates, which is exactly the visual signature of a broken page.

**4. Nothing confirms the page loaded successfully.**
No match count ("0 of 0" or "0 of 128"), no illustration or icon, no secondary line of context. Without a count derived from a total, the user has no evidence the request succeeded rather than silently returned nothing.

## The fix

**Make the state self-describing and give it an exit.** Center a compact block in the content area with three parts: a short heading, one line of cause, and one primary action.

- **True zero state:** Heading "No issues yet." Sub-line: "Issues track work that needs attention. Create the first one to get started." Primary button: **Create issue**.
- **Filtered zero state:** Heading "No issues match these filters." Sub-line naming the active constraints, e.g. "0 of 128 issues match *Status: Open* and *Assignee: Me*." Primary button: **Clear filters**, with **Create issue** as a secondary link.

**Surface filter state in the bar itself.** Applied filters should appear as removable chips with a visible count, so the bar never looks inert. If filters are applied, the bar must show them — that is the user's only model of why the list is empty.

**Confirm the load.** Always show a count in the results area header ("128 issues" or "0 of 128"), so empty is visibly a successful result, not a failure.

**Give the message presence.** Center it, size it above body text, and give it an icon or restrained illustration. Keep the sidebar and header as they are — they're the only things signalling the app is healthy, so the contrast with a clearly designed empty state will read as intentional rather than broken.

The underlying principle: an empty list is not an absence of content, it is a piece of content. It must answer *what happened*, *why*, and *what now*. This page answers none of the three.
