# Why this page feels broken

Because it contradicts itself. The page claims a state ("a filter is applied") that the UI never shows, and it shows a result ("No issues") that it never explains. The user's two questions — *what did I do?* and *what do I do now?* — both go unanswered. That's the whole effect.

Here's the breakdown, in the order a user would hit it.

## 1. The filter is invisible, so the result looks like a bug

The single most damaging thing: the filter bar is in its default resting look while the content is filtered. No chips, no count, no highlighted control. So the user cannot tell whether

- they applied a filter and got zero results, or
- the list failed to load, or
- their team genuinely has no issues.

Visually those are identical, and two of the three are bad. The user defaults to "broken."

**The rule being violated:** every input that changes output has to be visible in the output state. Filters become part of the page's identity once applied — they're not a transient gesture. Hiding them means the list has no explicable reason to be empty.

## 2. "No issues" is a log line, not an empty state

Tiny text, top-left corner, no framing. A message in the corner of a blank canvas reads as debris — a leftover debug string or a failed component that rendered one word before giving up. Real empty states are composed: they sit in the visual center of the region they're describing, they're sized like content, and they carry an action.

Placement matters here more than usual. Top-left is where the *first row of the list* would be. Putting the message there makes it look like a row that failed to render.

## 3. Two different empties are being collapsed into one

"No issues" cannot serve both of these:

| Situation | Truth | What the user needs |
|---|---|---|
| Nothing exists yet | The list is empty-nothing-here | "Create your first issue" |
| Filter returned nothing | The list is full, you're looking at a slice | "Clear filters" |

Right now the copy implies the first while the state is the second. That's a lie with consequences: a user with 400 issues reads "No issues" and concludes the tool lost their data. This is how empty states generate support tickets.

## 4. There's no exit

No clear-filters control. To recover, the user has to reopen the filter bar, remember or guess what they set, and undo it manually. On a filtered-empty page that's the *only* thing they want to do, and it's the one thing that isn't offered. Every dollar of effort spent on the filter UI is wasted if the results page doesn't hand back a way out.

## 5. There's no forward action either

Even in a filtered-zero state, "create an issue" is legitimate — and better than legitimate: the filter tells you what the user is working on, so a new issue can arrive pre-filled with those values. That's a small piece of magic that turns a dead end into a shortcut. Its absence is a missed opportunity; the absence of *any* button is what makes the page feel like a terminal state.

---

## What I'd change

Rebuild the empty region as a proper centered block, roughly:

**Icon** — a small, neutral glyph (filter or empty-inbox), not decorative illustration.

**Headline** — states the cause, not the symptom.
- Filtered: *"No issues match these filters."*
- Truly empty: *"No issues yet."*

**Body** — one line of context, with numbers if you have them.
> *"12 filters applied. 348 issues exist outside this view."*

**Active filters, rendered** — the applied filters as removable chips, right there in the empty state, each with an ×. This does double duty: it explains *why* the page is empty and gives per-filter escape without a trip back to the bar. This is the single highest-value addition.

**Actions** — one primary, one secondary.
- Primary: **Clear all filters** (filtered state) — returns the user to a populated list, which is the fastest way to restore trust that the product works.
- Secondary: **New issue** — pre-filled from the active filters.
- Truly-empty state inverts this: **Create an issue** primary, no clear-filters at all.

## And fix the bar, not just the empty state

Chips in the empty state are a patch. The real fix is upstream: applied filters should always be visible as chips in the filter bar itself, with a count on the collapsed control ("Filters · 12") and a persistent *Clear all*. Then the empty state is a confirmation of something the user already understands, instead of the first and only place the filter becomes visible.

Do that and the "broken" feeling disappears, because the page stops asking the user to reverse-engineer it.
