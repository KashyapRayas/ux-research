# UX Audit — Desktop issue list, empty content area

## Context & assumptions

- **Artifact:** text description of a rendered screen, not a screenshot. No colors, sizes, or pixels are available, so no contrast ratio or type size is asserted below.
- **User:** an engineer or PM opening a bug tracker to triage. Frequency: several times a day. Stakes: moderate — a missed issue is missed work, and a false "all clear" is operationally costly.
- **Job:** "See what needs attention and act on it — or create the first item."
- **Could not verify:** hover, focus, loading behavior, screen reader output, responsive reflow, whether the header actually contains a create control, and whether any filter is silently active. These are labeled **Verify**, not treated as defects.

## Verdict

The shell works; the content region fails. The page cannot say *why* it is empty, because one static string — "No issues" — is doing the work of five different states. A true zero, a zero-result filter, a failed request, and a permission gap all render as the same blank field with the same tiny line, and none of them offers an action. So the screen answers the user's only question — "is this broken?" — with "maybe." That ambiguity *is* the feeling of brokenness: a legitimate empty state and an unrendered page have the same visual signature. The highest-leverage fix is not decoration; it is identification: a state-aware empty block that names its cause, shows a count, and offers exactly one next action.

## Inventory (states present vs. missing)

```
Z4 Screen: Issue list — empty content region
  Regions: sidebar | header | filter bar | content (blank) 
  Components: filter bar (no chips, no count), 1 text line, 0 buttons
  States present: one undifferentiated "empty"
  States missing: first-use zero · filtered zero · search no-results ·
                  loading · error · permission · offline · partial
```

One state was designed. Eight were not. That mismatch is the defect.

## Scorecard

| Dimension | 0–4 | Evidence |
|---|---|---|
| Hierarchy | 1 | Chrome is the only structure; the content region has no visual peak. |
| Clarity | 0 | The page cannot state why it is empty or what to do. |
| Consistency | 3 | Shell appears coherent; no visible drift, but the state vocabulary is absent. |
| Efficiency | 1 | No path to any task from this screen. |
| Feedback & states | 0 | One state stands in for five. |
| Error handling | 0 | A failed load would be indistinguishable from a legitimate zero. |
| Accessibility | 1 | Unverified; likely no heading or live announcement (see F5). |
| Craft | 2 | Restrained and quiet — but under-designed rather than composed. |

## Findings (severity-ordered)

### F1 — One empty state is impersonating five · S1 · frequency 3 · confidence 3
- **Observation:** The entire content region is a single static line, "No issues." There is no result count, no cause, no filter state, and no action.
- **Evidence:** Blank content area; filter bar visible with zero chips and no count; one line of text; zero buttons in the region.
- **Principle:** `FBK-09` distinguish empty from zero/loading/error/permission · `FBK-04` empty = explanation + action + example · `SRCH-04` show active filters and clear-all · `FLOW-10` no dead ends.
- **Impact:** Cognitive and behavioral. The user cannot tell whether they have no work, a mistyped query, no permission, or a failed request. In a triage tool, that is a false all-clear.
- **Root cause:** State coverage — the screen was designed in one state and shipped without the other four.
- **Fix:** Drive the region from an explicit state model (table below). Never render "No issues" unless the request succeeded *and* the total is genuinely zero *and* no filter is active. Every state carries cause + count + one action.
- **Acceptance:** Forcing each of true-zero, filtered-zero, and network-error produces three visually and verbally distinct screens, each with a count and one primary action.

### F2 — The empty region reads as a failed render · S2 · frequency 3 · confidence 3
- **Observation:** The only content is one small line at the top-left of a large white field. There is no heading, no block, no grouping — emptiness dominates.
- **Evidence:** Large blank region; a single line reported as "tiny"; no other content object; no bounded group.
- **Principle:** `PERC-01` one dominant element per view · `PERC-11` separate figure from ground · `GEST-03` group by region, not borders everywhere · `FBK-04`.
- **Impact:** Perceptual. "Large blank area + small gray text" is also the signature of a page that failed to paint. Users respond by refreshing — the exact behavior the screen must prevent.
- **Root cause:** Perceptual — no figure, no hierarchy; the void is the loudest element.
- **Fix:** Make the empty state a block, not a caption. Left-align it to the table's first-column spine (matching where rows would start; left alignment is correct here — do not center it above a left-aligned table). Heading 16–18px/600 ("No issues yet"), one sentence 13–14px muted, 8–12px between elements, one filled button, max width 360–420px. No card, no illustration — the block earns figure-ground through type weight and spacing, not a box.
- **Acceptance:** At 6–8px blur, the content region resolves to one block and one button; a first-time viewer can say what the region is within two seconds.

### F3 — The state is terminal: no create, no clear · S2 · frequency 3 · confidence 3
- **Observation:** There is no button to create an issue and no button to clear filters. The screen offers no exit from either cause of emptiness.
- **Evidence:** Both controls described as absent; no other affordance in the content region.
- **Principle:** `FBK-04` primary action · `FLOW-10` every terminal state has a next action · `SCR-03` header = identity + primary action · `BTN-01` one primary per view.
- **Impact:** Behavioral. A first-run user cannot create the first issue at all; a filtered user cannot escape the empty result. The job is blocked from this screen.
- **Root cause:** Interaction — the empty state was treated as an end, not a fork.
- **Fix:** One primary action, context-dependent: true zero → **New issue** (header top-right, 32px, and repeated as the only filled button in the block); filtered zero → **Clear filters** as primary, create stays secondary. Do not let the header create button and the empty-state button become two competing accents for the same action. If a create control already exists in the header, the empty block must still point to it — a control the user cannot find is not an action.
- **Acceptance:** From true zero, first issue is creatable in one click; from filtered zero, the full list returns in one click; tab order reaches the empty-state action before the table region.

### F4 — The filter bar carries no state · S2 · frequency 2 · confidence 3
- **Observation:** The filter bar is visible but shows no chips, no count, and no "all issues" label. It is indistinguishable from decoration.
- **Evidence:** Filter bar present; zero chips; no count text anywhere on screen.
- **Principle:** `SRCH-04` active filters + clear-all · `COG-03` recognition over recall · `TBL-08` design empty/partial states · `FBK-10` surface system status.
- **Impact:** Cognitive. An invisible constraint is worse than a visible one: the user re-runs the same failing query and blames the product.
- **Root cause:** Semantic — the bar expresses controls, not the current query.
- **Fix:** Always show the result count ("0 issues" or "0 of 143"). Render every applied filter as a chip with its own remove control, plus "Clear all" once two or more are active. With no filters, the bar reads "All issues" plus the filter control, so it is legibly a control, not empty chrome. Persist filter state in the URL.
- **Acceptance:** Any active filter is visible within one second of load and survives refresh and back navigation.

### F5 — Empty state is likely silent to assistive tech · S3 · **Verify** · confidence 1
- **Observation:** Unconfirmed whether "No issues" is a heading or a status region; its computed size and contrast are unknown.
- **Test:** With VoiceOver/NVDA on, change the result set from 12 to 0 and listen for an announcement. Inspect whether the line is an `h2` and whether a live region pre-exists. Measure computed font size and contrast. Tab to the empty-state action and confirm a visible 2px focus ring.
- **Fix if confirmed:** `h2` for the state heading; `role="status" aria-live="polite"` announcing "No issues match these filters. 0 of 143." Text ≥13px; muted text ≥4.5:1; controls ≥24×24 (44×44 touch).
- **Note:** This is a behavior-dependent verification, not a confirmed defect.

## Repair spec — the state model

| State | Trigger | Copy | Action |
|---|---|---|---|
| First-use zero | No issues ever, no filters | **No issues yet.** "Bugs, tasks, and requests you create will show up here." + one example line: *e.g. "Checkout fails on Safari"* | **Create issue** (primary); Import (secondary) |
| Filtered zero | Filters/search active, total > 0 | **No issues match these filters.** "0 of 143." Chips visible. | **Clear filters** (primary); Create issue (secondary) |
| Search zero | Query present | **No issues match "timeout".** | Clear search; browse all; create from query |
| Loading | Request in flight | 5–8 skeleton rows at the real row height; header and filter bar intact | — (never "No issues") |
| Error | Request failed | **Couldn't load issues.** "Your filters are intact. Check your connection and try again." + icon + text | **Retry** |
| Permission | No access | **You don't have access to this project's issues.** | Request access; switch project |
| Offline | Cached data exists | Rows + persistent "Offline — showing saved issues" banner | Retry on reconnect |

Only the first row may ever say "No issues." Error, loading, and permission must be visually distinct within the first glance — icon plus text, not color alone (`COLOR-03`).

## Recompose check

- **Squint:** currently the sidebar and filter bar are the only shapes; the content region is a hole. After repair: one block, one button, one heading.
- **Grayscale:** no color-only meaning exists today, so nothing is lost; ensure the new states distinguish by icon + wording, not a tint.
- **Five questions:** *Where am I* — yes. *What can I do* — no. *What matters most* — no. *What happens if I act* — not applicable. *How do I get back* — yes, via the shell. Two of five answered is the numeric version of "feels broken."
- **Walk the path:** filter → zero results → clear → return. The return path is unverified; `SRCH-07` requires query and filters restored from the URL. Test it before shipping.

## What to keep

The app shell is stable and correctly quiet — that is `SCR-02` working. The filter bar sits where a list toolbar belongs. The restraint is right: an empty issue list should not become an illustration, a tour, or a marketing panel. The fix is to *identify* the void, not to fill it. If the empty text aligns to the left edge of the table's first column, keep that alignment — it is correct for a table, and centering it would break the alignment spine.

## Residual risk

- The actual cause of this render is unknown: the description cannot distinguish a true zero from a silently failed request or an invisible filter. That is precisely F1's point — but it also means the first engineering step is to confirm which state the screenshot is in before polishing copy.
- Contrast, type size, focus visibility, and screen reader behavior are unverified. Run the F5 tests.
- Whether the header already contains a create action is unstated; if it does, F3 downgrades to a pointer problem, not a missing control.
- Do not add a decorative illustration or sample data to "fix" the blankness; both hide the state model instead of building it.
