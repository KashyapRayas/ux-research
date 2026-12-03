# The Principle Registry

> The lookup table the skill reasons with. Every rule has a stable ID, a mechanism, a diagnostic, and a default; its zoom level is the section it sits in. Rules are **constraints, not commands** — the conflict hierarchy in `00-framework.md` decides when they yield.
>
> **How to use:** filter by zoom (Z0–Z6) and domain, run the diagnostic, then apply the rule with the stated default. If two rules conflict, resolve by *safety → comprehension → efficiency → consistency → delight*.

---

## The 25 rules that fix most interfaces

If you only encode 25 rules, encode these. They cover the defects that account for the majority of bad UI, human or machine.

| ID | Rule |
|---|---|
| `PERC-01` | One dominant element per view. |
| `PERC-02` | Rank emphasis by channel: motion > luminance > size > isolation > hue > weight > position. |
| `GEST-01` | In-group gap ≤ ½ between-group gap. |
| `GEST-03` | Prefer common region over borders around every item. |
| `COLOR-01` | One accent hue for interaction. |
| `COLOR-02` | Build hierarchy with luminance, not hue. |
| `TYPE-01` | Reading text ≥14px web, ≥16px mobile; leading 1.4–1.6. Dense pointer-first UI may set rows and controls at 13px. |
| `TYPE-04` | Measure 45–75 characters per line. |
| `SPACE-01` | Use a 4px-based spacing scale; 2px steps only for optical detail inside components. |
| `COG-01` | Working memory ≈4 chunks; externalize the rest. |
| `COG-03` | Prefer recognition over recall. |
| `COG-07` | Default the most common, safest option. |
| `BTN-01` | Exactly one primary action per view. |
| `BTN-07` | Separate destructive actions spatially and visually. |
| `INP-01` | Labels persist; placeholders are hints, not labels. |
| `INP-03` | Validate on blur; clear errors on input. |
| `FORM-01` | Single column by default. |
| `TBL-02` | Right-align numbers; tabular figures; consistent decimals. |
| `NAV-02` | Always show current location. |
| `OVL-01` | Modal only for short, blocking, high-consequence decisions. |
| `FBK-04` | Empty state = explanation + primary action + example. |
| `FBK-05` | Error state = what, why, fix, and preserved input. |
| `FLOW-04` | Preserve work across error, navigation, and expiry. |
| `A11Y-01` | Text 4.5:1; large text/UI 3:1. |
| `A11Y-03` | Visible focus on every interactive element. |

---

## Z0 — PERCEPTION (PERC)

| ID | Rule | Mechanism | Diagnostic | Default |
|---|---|---|---|---|
| `PERC-01` | One dominant element per view. | Pre-attentive saliency; multiple peaks cancel. | Squint: one clear title? | Title ≥1.5× body or +2 weight steps |
| `PERC-02` | Rank emphasis by channel: motion > luminance > size > isolation > hue > weight > position. | Parallel feature extraction weights channels unequally. | Which channel carries the primary? | Luminance + size, not hue alone |
| `PERC-03` | Use isolation sparingly — one distinct element per group. | Von Restorff: distinctiveness aids recall but saturates. | How many "unique" elements? | ≤1 per group, ≤2–3 per screen |
| `PERC-04` | Test hierarchy under blur, grayscale, and 200ms flash. | Compensatory channels hide weak structure. | Does hierarchy survive? | 6–8px blur, 0 saturation, 200ms |
| `PERC-05` | Do not design for an F-pattern; design for scent. | F-pattern is a failure mode of weak scanning cues. | Does each section have a clear entry point? | Strong left edge + subheads |
| `PERC-06` | Treat the fold as a false floor, not a wall. | Users scroll when scent continues. | Is there a continuation cue? | Partial next section visible |
| `PERC-07` | Avoid ad-shaped containers for important content. | Banner blindness generalizes from ads. | Would this be filtered as promo? | No boxed gradient promo blocks |
| `PERC-08` | Make state changes perceptible; never rely on change alone. | Change blindness / inattentional blindness. | How would they notice? | Toast 4–8s + persistent state |
| `PERC-09` | Keep simultaneous visual "pop-outs" to ~3. | Attention is a limited parallel channel. | Count distinct salient items. | ≤3 |
| `PERC-10` | Balance visual weight across the composition. | The eye expects equilibrium; imbalance reads as tension. | Does one corner dominate? | Distribute mass; anchor bottom-right |
| `PERC-11` | Separate figure from ground deliberately. | Figure-ground is prerequisite for object perception. | Can you tell what is content vs chrome? | 2–3 surface levels max |
| `PERC-12` | Respect viewport edges and safe areas. | Peripheral vision and physical obstruction. | Is anything clipped/under a notch? | 16–24px gutters; safe-area insets |

## Z0 — GESTALT (GEST)

| ID | Rule | Mechanism | Diagnostic | Default |
|---|---|---|---|---|
| `GEST-01` | In-group gap ≤ ½ between-group gap. | Proximity is the strongest grouping cue. | Measure ratio. | 8–12px in, 24–32px between |
| `GEST-02` | Make similar things look similar; different things different. | Similarity groups by shared features. | Do same-function elements match? | Shared size/weight/color by role |
| `GEST-03` | Prefer common region over borders around every item. | Shared background groups without visual noise. | Does it group without borders? | Container fill + padding |
| `GEST-04` | Connect related elements with alignment and continuous edges. | Uniform connectedness is stronger than proximity. | Do related items share an edge? | One alignment spine per region |
| `GEST-05` | Minimize left-edge x-positions. | Continuity/alignment; the eye follows lines. | How many left edges? | 1–2 per region |
| `GEST-06` | Use closure: let containers be implied by whitespace. | The visual system completes simple shapes. | Can you remove a border and still see the group? | Remove one box layer |
| `GEST-07` | Animate related elements together. | Common fate groups co-moving objects. | Do siblings move as one? | Stagger ≤30ms |
| `GEST-08` | Prefer the simplest interpretation (Prägnanz). | The eye resolves ambiguity toward simplicity. | Is the grouping ambiguous? | Symmetric, aligned, few shapes |
| `GEST-09` | Separate figure from ground with luminance, not outline alone. | Contrast defines edges. | Grayscale: do layers separate? | ≥3:1 surface separation |
| `GEST-10` | Use no more than 2 nesting levels of containers. | Each boundary adds parsing cost. | Count nested boxes. | Card > section, never card-in-card-in-card |

## Z0 — COLOR (COLOR)

| ID | Rule | Mechanism | Diagnostic | Default |
|---|---|---|---|---|
| `COLOR-01` | One accent hue for interaction. | Hue scarcity preserves signal value. | Count accent hues. | 1 |
| `COLOR-02` | Build hierarchy with luminance, not hue. | Luminance drives form; hue is secondary. | Grayscale: hierarchy intact? | 3–4 luminance steps |
| `COLOR-03` | Encode status redundantly: color + icon + label. | ~8% of men have CVD; color alone fails. | Can status be read without color? | Dot + text |
| `COLOR-04` | Text ≥4.5:1; large text/UI ≥3:1. | WCAG 2.2 normative; legibility floor. | Measure ratio. | AA minimum |
| `COLOR-05` | Dark mode: elevate with lightness, not shadow. | Shadows are invisible on dark; halation flattens. | Do layers separate without shadow? | +3–6% lightness per level |
| `COLOR-06` | Avoid pure #000/#FFF for large surfaces. | Halation and harsh contrast increase fatigue. | Is the canvas pure black/white? | #0B–#12 dark; #FAFAFA light |
| `COLOR-07` | Avoid saturated red/blue adjacency on dark. | Chromostereopsis causes vibration/false depth. | Do edges shimmer? | Desaturate or separate by luminance |
| `COLOR-08` | Judge color in context; identical hex ≠ identical perception. | Simultaneous contrast / color constancy. | Does it look right on its actual surface? | Test on final background |
| `COLOR-09` | Disabled states must remain legible and distinguishable. | Disabled ≠ invisible; users still need to read it. | Can you read the disabled label? | ≥3:1 label; cursor + opacity cue |
| `COLOR-10` | Semantic colors are roles, not decoration. | Learned associations; misuse destroys meaning. | Is red used for anything but error/destructive? | Red = error/destructive only |
| `COLOR-11` | Cap the neutral palette at 6–8 steps per theme. | More steps create inconsistency without perceptual gain. | Count grays. | 6–8 |
| `COLOR-12` | Data viz: max 5–7 categorical hues, ordered by luminance. | Discriminability limits; CVD safety. | Can series be told apart in grayscale? | 5–7 + patterns/labels |

## Z0 — TYPOGRAPHY (TYPE)

| ID | Rule | Mechanism | Diagnostic | Default |
|---|---|---|---|---|
| `TYPE-01` | Reading text ≥14px web, ≥16px mobile; leading 1.4–1.6. Dense pointer-first UI may set rows and controls at 13px. | Legibility thresholds; saccade comfort. | Measure computed size. | 14/16px, 1.5; 13px dense UI |
| `TYPE-02` | Use a modular scale; adjacent steps ≥10–15% apart. | JND; hierarchy needs perceptible difference. | Are adjacent sizes distinguishable? | 1.125–1.25 ratio |
| `TYPE-03` | Use ≤3 weights and ≤4 sizes per view. | Too many ranks flatten hierarchy. | Count sizes/weights. | 400/500/600; 4 sizes |
| `TYPE-04` | Measure 45–75 characters per line. | Return-sweep cost rises with length. | Count characters. | 60–70ch |
| `TYPE-05` | Tighten tracking as size grows; loosen for small caps. | Optical spacing changes with scale. | Does display type look loose? | −0.01 to −0.03em display |
| `TYPE-06` | Use tabular numerals in tables and timers. | Proportional digits jitter and misalign. | Do columns stay steady? | `font-variant-numeric: tabular-nums` |
| `TYPE-07` | Truncate at the end, preserving identifying information. | Middle/end truncation differ in recognition. | Is the unique part visible? | End-ellipsis; middle for paths |
| `TYPE-08` | Never use all-caps for long strings. | Word-shape recognition is lost. | Is it >3 words? | Small caps only for labels |
| `TYPE-09` | Labels persist above fields. | Recognition over recall; placeholder vanishes. | Is the label visible when filled? | 12–13px external label |
| `TYPE-10` | Limit to one type family, or two with distinct roles. | Too many voices read as noise. | Count families. | 1 sans + optional mono |
| `TYPE-11` | Line-height decreases as size increases. | Large text needs proportionally less leading. | Does display type look airy? | 1.05–1.15 display, 1.5 body |
| `TYPE-12` | Align text left in LTR; avoid centered paragraphs. | Ragged left edge slows scanning. | Is body centered? | Left-align; center only short/display |

## Z0 — SPACE (SPACE)

| ID | Rule | Mechanism | Diagnostic | Default |
|---|---|---|---|---|
| `SPACE-01` | Use a 4px-based spacing scale; 2px steps only for optical detail inside components. | Rhythm and clean scaling. | Any values off the scale? | 4/8/12/16/24/32/48/64/96; 2/6 inside components |
| `SPACE-02` | Give the primary element the most space. | Area encodes priority. | Does the main thing dominate? | 2–4× secondary |
| `SPACE-03` | Make density a mode, not a constant. | Task and expertise vary. | Is there a compact option? | 32/40/48 row modes |
| `SPACE-04` | Section spacing 2–4× item spacing. | Proximity hierarchy at region scale. | Ratio? | 32–48px sections |
| `SPACE-05` | Optically align; bounding boxes lie. | Ink, not geometry, is what the eye sees. | Does it *look* centered? | 1–2px overhang for round glyphs |
| `SPACE-06` | Radius by role: 4–6 controls, 8–12 cards, full pills. | Curvature carries affordance/brand meaning. | Is radius consistent by role? | Child = parent − padding |
| `SPACE-07` | Cap content width for reading; let data go wide. | Measure vs comparison need different widths. | Is prose >80ch? | 640–760 prose; fluid tables |
| `SPACE-08` | Whitespace is a hierarchy tool, not leftover. | Space separates and ranks. | Is spacing intentional? | Group 8–12, section 24–48 |

## Z0 — MOTION (MOTION)

| ID | Rule | Mechanism | Diagnostic | Default |
|---|---|---|---|---|
| `MOTION-01` | Duration scales with distance and size. | Perceived speed depends on travel. | Does it feel proportional? | 100–150 micro, 200–300 overlay, 300–500 page |
| `MOTION-02` | Ease-out on enter, ease-in on exit. | Natural deceleration/acceleration. | Is motion mechanical? | cubic-bezier(0.2,0,0,1) |
| `MOTION-03` | Feedback within 100ms; state within 1s; progress beyond 1s. | Perceived-performance thresholds. | What happens at 100ms? | Instant visual ack |
| `MOTION-04` | Animate to explain causality, not to decorate. | Motion conveys object identity and relation. | What does it explain? | Shared-element transitions |
| `MOTION-05` | Respect `prefers-reduced-motion`: remove large-area movement. | Vestibular safety. | Is big motion disabled? | Opacity ≤150ms or instant |
| `MOTION-06` | Never animate layout properties in lists. | Jank and reflow. | Does it stutter? | Transform/opacity only |
| `MOTION-07` | Keep exits faster than entrances. | Users are done; delay feels like lag. | Is dismissal sluggish? | Exit = 60–70% of enter |
| `MOTION-08` | Don't animate on every state change. | Motion fatigue; attention theft. | Does everything move? | Motion reserved for meaning |

## Z0 — COGNITION (COG)

| ID | Rule | Mechanism | Diagnostic | Default |
|---|---|---|---|---|
| `COG-01` | Working memory ≈4 chunks; externalize the rest. | Cowan's capacity limit. | How many things must be held? | ≤4 per group |
| `COG-02` | Chunk long content into meaningful groups. | Chunking expands effective capacity. | Are there natural groups? | 3–5 per group |
| `COG-03` | Prefer recognition over recall. | Retrieval is costlier than recognition. | What must be remembered? | Show options/state/history |
| `COG-04` | Apply Hick's law: fewer, clearer, grouped choices. | Decision time grows with log(options). | Are options distinct? | 3–5 primary; group >7 |
| `COG-05` | Disclose progressively; don't delete capability. | Rare features shouldn't tax the common path. | Is advanced content hidden? | 2 levels; 80/20 split |
| `COG-06` | Tesler's law: absorb complexity into the system. | Complexity is conserved. | Who pays it? | Defaults, detection, undo |
| `COG-07` | Default the most common, safest option. | Status-quo bias; effort minimization. | Is the default right for most? | Pre-select |
| `COG-08` | Give feedback proportional to the action. | Signal detection: match salience to stakes. | Is the feedback size right? | Inline < toast < modal |
| `COG-09` | Prevent errors before validating them. | Error prevention beats error messages. | Can this be impossible to get wrong? | Constraints, formats, defaults |
| `COG-10` | Match the user's mental model, not the system's. | Transfer of learning. | Would a new user predict this? | Domain language |
| `COG-11` | Follow convention for behavior (Jakob's law). | Learned expectations reduce learning cost. | Does it behave like the platform? | Platform defaults |
| `COG-12` | Show progress toward a real goal. | Goal-gradient effect. | Is progress visible? | Counts, bars, checklists |
| `COG-13` | Support resumption of interrupted work. | Zeigarnik: incomplete tasks stay salient. | Can they pick up where they left off? | Drafts, recents, resume |
| `COG-14` | Separate intrinsic, extraneous, and germane load. | Only extraneous load is waste. | Is this complexity essential? | Remove extraneous only |

## Z1 — BUTTONS (BTN)

| ID | Rule | Mechanism | Diagnostic | Default |
|---|---|---|---|---|
| `BTN-01` | Exactly one primary action per view. | Von Restorff; decision clarity. | Squint: one obvious next action? | 1 filled |
| `BTN-02` | Labels are verbs that name the outcome. | Clear affordance; reduces ambiguity. | Does it say what happens? | "Create project", not "OK" |
| `BTN-03` | Use a consistent hierarchy: primary, secondary, ghost, destructive. | Predictable weight = predictable consequence. | Do weights map to importance? | 1 primary, rest secondary |
| `BTN-04` | Visual target ≥44×44 on touch; ≥24×24 pointer. | Fitts's law; motor precision. | Measure hit area. | 32 visual / 44 hit |
| `BTN-05` | Disabled is not validation; explain why unavailable. | Disabled buttons hide the fix. | Is the reason visible? | Keep enabled, validate on submit |
| `BTN-06` | Loading locks width and prevents double submit. | Feedback + idempotency. | Does it collapse/jump? | Spinner + `aria-busy` |
| `BTN-07` | Separate destructive actions spatially and visually. | Slip prevention; color alone insufficient. | Grayscale + distance test. | Ghost/destructive, ≥24px away |
| `BTN-08` | Icon-only buttons need a label (tooltip + `aria-label`). | Recognition; ambiguous metaphors. | Can you name it without hover? | Icon + tooltip + SR label |
| `BTN-09` | Buttons act; links navigate. | Semantic expectation and browser behavior. | Does it change URL? | `<button>` vs `<a>` |
| `BTN-10` | Every button has hover, focus-visible, active, disabled, loading. | State coverage; feedback. | Tab and press it. | 2px focus ring |

## Z1 — INPUTS (INP)

| ID | Rule | Mechanism | Diagnostic | Default |
|---|---|---|---|---|
| `INP-01` | Labels persist; placeholders are hints, not labels. | Recognition over recall. | Is the label visible when filled? | External label |
| `INP-02` | Show format/constraints before the user types. | Error prevention. | Is the expected format visible? | Helper text + example |
| `INP-03` | Validate on blur; clear errors on input. | Avoid punishing incomplete input. | Does typing trigger red? | Blur → error; input → clear |
| `INP-04` | Error text says what, why, and how to fix. | Recovery, not blame. | Can the user act on it? | Specific + example |
| `INP-05` | Mark optional, not required, when most are required. | Reduce visual noise. | Which is the minority? | "Optional" label |
| `INP-06` | Use correct `type`, `inputmode`, `autocomplete`. | Mobile keyboards + autofill. | Does the right keyboard appear? | `email`, `tel`, `numeric` |
| `INP-07` | Field width signals expected content length. | Affordance/mapping. | Does a ZIP look like a paragraph? | Width ∝ content |
| `INP-08` | Never block paste; never fight the mask. | User autonomy + error recovery. | Can you paste a code? | Allow paste |
| `INP-09` | Show character counts before the limit, not after. | Error prevention. | Is the limit visible early? | Counter near limit |
| `INP-10` | Group related fields with fieldsets/legends. | Gestalt + semantics. | Are groups named? | `<fieldset>` + legend |
| `INP-11` | Inputs need a visible boundary, not just a placeholder. | Affordance; discoverability. | Can you see where to click? | 1px border or fill |
| `INP-12` | Mobile inputs ≥16px font to prevent zoom. | iOS auto-zoom threshold. | Does focus zoom the page? | 16px |
| `INP-13` | Preserve values after failed submission. | Trust; loss aversion. | Is input intact? | Repopulate |
| `INP-14` | Autofill and autocomplete are accessibility features. | Reduces motor/cognitive load. | Do they work? | Correct tokens |

## Z1 — SELECTION (SEL)

| ID | Rule | Mechanism | Diagnostic | Default |
|---|---|---|---|---|
| `SEL-01` | Checkbox = multiple; radio = one; switch = immediate. | Affordance must match consequence. | Does the control match the effect? | Semantic control |
| `SEL-02` | Make the whole row/label clickable. | Fitts's law. | Can you click the text? | Label wraps input |
| `SEL-03` | Show indeterminate state for partial selection. | Prevents false "all selected" belief. | Does mixed read as mixed? | `aria-checked="mixed"` |
| `SEL-04` | Switch changes apply immediately; save-required uses checkbox/radio. | Expectation mismatch causes data loss. | Does it save on toggle? | Immediate + rollback |
| `SEL-05` | Radio groups are one tab stop; arrows move and select. | Keyboard convention. | Can arrows change selection? | Roving tabindex |
| `SEL-06` | Defaults are powerful; never preselect sensitive consent. | Default effect / ethics. | Is consent opt-in? | No pre-checked consent |
| `SEL-07` | Independent choices ≥8px apart; related ≤4px. | Gestalt proximity. | Are groups clear? | 8px |
| `SEL-08` | Selection is not color-only. | CVD + contrast. | Is there a check/shape? | Check + fill |

## Z2–Z3 — NAVIGATION (NAV)

| ID | Rule | Mechanism | Diagnostic | Default |
|---|---|---|---|---|
| `NAV-01` | ≤7 top-level destinations; group the rest. | Hick's law; scanning. | Count top-level items. | 3–7 |
| `NAV-02` | Always show current location. | Wayfinding; orientation. | Can you answer "where am I?" | Active state + title |
| `NAV-03` | Keep navigation persistent and stable. | Spatial memory. | Does the frame move? | Fixed shell |
| `NAV-04` | Back behavior matches platform expectation. | Jakob's law; learned reflex. | Does back do what's expected? | Browser/app back |
| `NAV-05` | Breadcrumbs for hierarchy ≥3 levels. | Orientation + upward navigation. | Can you jump up? | Home > Section > Item |
| `NAV-06` | Search is navigation for large systems. | Information scent. | Is search prominent? | Top of sidebar + ⌘K |
| `NAV-07` | Command palette accelerates, never replaces, visible nav. | Novice/expert balance. | Is the only path hidden? | Visible nav + shortcut |
| `NAV-08` | Label nav groups; don't rely on icons alone. | Recognition. | Can a new user predict destination? | Text + icon |
| `NAV-09` | Collapse secondary nav before primary. | Priority preservation. | What disappears first? | Overflow > rail |
| `NAV-10` | Mobile tab bar 3–5 items, bottom, labeled. | Thumb zone + recognition. | Is it reachable and labeled? | 3–5, 56–64px |
| `NAV-11` | Provide a skip link and landmarks. | Keyboard/screen-reader efficiency. | First Tab reveals skip? | "Skip to content" |
| `NAV-12` | Every view is deep-linkable. | Shareability, return, trust. | Can you paste the URL? | URL reflects state |

## Z2–Z3 — FORMS (FORM)

| ID | Rule | Mechanism | Diagnostic | Default |
|---|---|---|---|---|
| `FORM-01` | Single column by default. | Reading path + completion. | Are there parallel columns? | 1 column |
| `FORM-02` | One decision per step in multi-step flows. | Cognitive load; abandonment. | Does a step ask two things? | 1 job/step |
| `FORM-03` | Group by meaning, not by database schema. | Mental model. | Would a user group these together? | Fieldsets |
| `FORM-04` | Make the save model obvious: auto-save, explicit save, or both. | Predictability; trust. | Do you know if it saved? | Auto-save + status |
| `FORM-05` | Disclose advanced/rare fields progressively. | 80/20; reduce intimidation. | Is the common path clean? | "Advanced" disclosure |
| `FORM-06` | Pre-fill what you can infer; ask only what you must. | Effort minimization. | Are you asking for known data? | Smart defaults |
| `FORM-07` | Put errors next to the field and summarize at submit. | Local recovery + global orientation. | Is the error adjacent? | Inline + summary |
| `FORM-08` | Preserve input across validation, navigation, and session expiry. | Loss aversion; trust. | Is data intact? | Draft persistence |
| `FORM-09` | Show a review step for consequential submissions. | Error prevention. | Can they check before commit? | Summary step |
| `FORM-10` | Match mobile keyboard and scroll the field into view. | Ergonomics. | Is the field hidden by keyboard? | `scrollIntoView` |
| `FORM-11` | Cap form width at 600–700px. | Measure; scanning. | Is it full-bleed? | 640px |
| `FORM-12` | Never use placeholder as the only label. | Recall; accessibility. | Label gone when filled? | Persistent label |

## Z2–Z3 — TABLES & LISTS (TBL)

| ID | Rule | Mechanism | Diagnostic | Default |
|---|---|---|---|---|
| `TBL-01` | Rows for homogeneous comparison; cards for heterogeneous preview. | Column alignment vs visual variety. | Do items share attributes? | Table if shared |
| `TBL-02` | Right-align numbers; tabular figures; consistent decimals. | Magnitude comparison. | Do digits line up? | `tabular-nums`, right |
| `TBL-03` | Offer density modes for expert workflows. | Task/user variance. | Is compact available? | 32/40/48 |
| `TBL-04` | Sticky header for long tables. | Context preservation while scrolling. | Does the header stay? | Sticky `<thead>` |
| `TBL-05` | Order columns by decision priority, not data model. | Scanning efficiency. | Is the key column first? | Identity, status, key metric |
| `TBL-06` | Make sorting visible: affordance + current state. | Feedback + control. | Can you tell sort order? | Arrow + `aria-sort` |
| `TBL-07` | Bulk selection states scope and count. | Error prevention. | Is the count visible? | "6 selected" |
| `TBL-08` | Design empty, loading, partial, and error rows. | State coverage. | What if 0 rows? | Skeleton + empty |
| `TBL-09` | Truncate secondary columns; never the identifier. | Recognition. | Is the unique part visible? | End ellipsis + tooltip |
| `TBL-10` | Collapse to cards/priority columns on narrow screens. | Reflow. | Does it work at 320px? | Hide low-priority cols |
| `TBL-11` | Pagination for comparison/return; infinite for browsing. | Task model. | Do users need page 7? | Table = pages |
| `TBL-12` | Row actions available on hover *and* keyboard/focus. | Discoverability + accessibility. | Can keyboard reach them? | Always in DOM |

## Z2–Z3 — SEARCH (SRCH)

| ID | Rule | Mechanism | Diagnostic | Default |
|---|---|---|---|---|
| `SRCH-01` | Make search prominent where content >~50 items. | Information foraging. | Is it findable? | Top of page/sidebar |
| `SRCH-02` | Suggest before submitting. | Recognition over recall. | Do suggestions appear? | Debounce 200–300ms |
| `SRCH-03` | Design no-results recovery: spell fix, broaden, browse. | Dead ends destroy trust. | Is there a next step? | Suggestions + clear filters |
| `SRCH-04` | Show active filters and a clear-all. | System status; control. | Can you see why results are few? | Chips + count |
| `SRCH-05` | Separate search, filter, and sort conceptually. | Mental model. | Are they distinguishable? | Search box + filter bar |
| `SRCH-06` | Rank by relevance + recency; explain why. | Scent; trust. | Is ranking legible? | Grouped results |
| `SRCH-07` | Preserve query and filters on back/refresh. | Return behavior. | Is state restored? | URL params |
| `SRCH-08` | Offer recents/saved views for repeat tasks. | Recognition; efficiency. | Is history available? | Recents list |

## Z2–Z3 — OVERLAYS (OVL)

| ID | Rule | Mechanism | Diagnostic | Default |
|---|---|---|---|---|
| `OVL-01` | Modal only for short, blocking, high-consequence decisions. | Interruption cost; context loss. | Must it block? | Inline/drawer first |
| `OVL-02` | Trap focus, Escape closes, focus returns to trigger. | Keyboard accessibility. | Does Tab escape? | Focus trap + restore |
| `OVL-03` | Scrim + click-outside for dismissible; explicit for destructive. | Predictability. | Can you dismiss safely? | Scrim for non-destructive |
| `OVL-04` | Drawer/peek for detail that should preserve list context. | Context preservation. | Does opening lose your place? | Side panel |
| `OVL-05` | Toasts are never the only channel for errors. | Signal detection; persistence. | Is the error durable? | Inline + toast |
| `OVL-06` | Don't stack modals. | Orientation collapse. | How many layers? | Max 1 |
| `OVL-07` | Destructive confirmation names the object and consequence. | Error prevention. | Does it say what will be lost? | Object + irreversible verb |
| `OVL-08` | Lock background scroll; restore position on close. | Context + motor control. | Does background move? | `overflow:hidden` |
| `OVL-09` | Mobile uses sheets for actions; full-screen for complex flows. | Reach + space. | Is it thumb-reachable? | Bottom sheet |
| `OVL-10` | Tooltip = label; popover = interactive; don't conflate. | Affordance expectation. | Can you click the tooltip? | Tooltip non-interactive |

## Z2–Z4 — FEEDBACK & STATES (FBK)

| ID | Rule | Mechanism | Diagnostic | Default |
|---|---|---|---|---|
| `FBK-01` | Acknowledge every action within 100ms. | Perceived responsiveness. | Does the click register? | Pressed/loading state |
| `FBK-02` | Skeleton for structured loads; spinner for unknown; progress for >10s. | Perceived performance + structure. | Does the placeholder match? | Skeleton |
| `FBK-03` | Optimistic UI for reversible, high-frequency actions. | Latency masking + flow. | Can it roll back? | Optimistic + undo |
| `FBK-04` | Empty state = explanation + primary action + example. | Orientation + activation. | Is there a next step? | 3-part empty |
| `FBK-05` | Error state = what, why, fix, and preserved input. | Recovery. | Can the user recover? | Inline + action |
| `FBK-06` | Success feedback proportional to consequence; don't toast every save. | Signal detection; noise. | Is the confirmation earned? | Inline check for minor |
| `FBK-07` | Determinate progress when duration is known. | Control + expectation. | Is the remaining time clear? | Bar + % |
| `FBK-08` | Use undo instead of confirmation for reversible actions. | Efficiency + safety. | Is it reversible? | Undo toast 5–10s |
| `FBK-09` | Distinguish empty from zero/loading/error/permission. | Different causes need different actions. | Which state is this? | 5 distinct states |
| `FBK-10` | Surface system status (sync, offline, saved). | Trust + change blindness. | Is the system state visible? | Persistent indicator |
| `FBK-11` | Never lose work on timeout; warn and extend. | Loss aversion. | What happens at timeout? | Warning + extend |
| `FBK-12` | Disable only with a reason; prefer validation. | Recoverability. | Can they fix it? | Explanatory validation |

## Z4 — SCREENS (SCR)

| ID | Rule | Mechanism | Diagnostic | Default |
|---|---|---|---|---|
| `SCR-01` | Every screen answers: where am I, what can I do, what matters, what happens, how do I leave. | Wayfinding + control. | 5 questions in ≤2s? | Title + action + back |
| `SCR-02` | Use a stable app shell; only the content region changes. | Spatial memory. | Does the frame move? | Sidebar + header |
| `SCR-03` | Page header = identity + primary action + secondary utilities. | Primacy; scanning. | Is the action findable? | 48–56px header |
| `SCR-04` | Cap reading width; let data width flex. | Measure vs comparison. | Prose >80ch? | 640–760 prose |
| `SCR-05` | Place the primary action where the platform expects it. | Jakob's law; Fitts. | Is it where the thumb/cursor is? | Page actions top-right in the desktop header; form submit at the end of the form; dialog primary bottom-right; mobile primary in the bottom thumb zone |
| `SCR-06` | Design all six states for every screen. | Robustness. | Are they specified? | empty/loading/error/success/partial/permission |
| `SCR-07` | Match density to the screen's job, not the brand. | Task fit. | Is this a triage or reading screen? | Dense lists, airy detail |
| `SCR-08` | Settings: two levels max; group by object; back to app visible. | Mental model + escape. | Can you get out? | Rail + sections |
| `SCR-09` | Auth: minimal chrome, one job, explicit recovery. | Focus + trust. | Is there a dead end? | Centered card |
| `SCR-10` | Detail: context + object + properties in three zones. | Context preservation. | Do you lose your place? | List / detail / panel |
| `SCR-11` | Dashboard: 3–5 decisions, not 20 metrics. | Attention + "so what". | What decision does this drive? | 3–5 KPIs |
| `SCR-12` | Marketing hero: one idea, one CTA, product evidence. | Hick + demonstration. | Two CTAs? | 1 primary |

## Z5 — FLOWS (FLOW)

| ID | Rule | Mechanism | Diagnostic | Default |
|---|---|---|---|---|
| `FLOW-01` | Minimize time-to-first-value. | Activation; goal gradient. | How long to the aha? | <5 min |
| `FLOW-02` | One decision per step; defer optional setup. | Cognitive load. | Can this be skipped? | Defer |
| `FLOW-03` | Every step has an escape (back/skip/later). | Autonomy; trust. | Is the user trapped? | Visible exit |
| `FLOW-04` | Preserve work across error, navigation, and expiry. | Loss aversion. | Is data intact? | Drafts |
| `FLOW-05` | Show progress with meaning, not false precision. | Goal gradient + honesty. | Does progress reflect reality? | Steps or checklist |
| `FLOW-06` | Design the ending (peak-end): confirm, summarize, next step. | Memory of experience. | Does it end well? | Confirmation + next |
| `FLOW-07` | Make destructive/irreversible steps recoverable or confirmed. | Error architecture. | Can it be undone? | Undo or typed confirm |
| `FLOW-08` | Optimize the 20th repetition, not just the first. | Expert efficiency. | Is there a fast path? | Shortcuts, defaults |
| `FLOW-09` | Survive interruption: resume where they left off. | Zeigarnik; context. | Can they resume? | Persist step |
| `FLOW-10` | No dead ends: every terminal state has a next action. | Recovery + momentum. | Where do they go now? | Back/home/retry |
| `FLOW-11` | Replace blank first-run with guided real work. | Learning by doing. | Is the first screen empty? | Sample/checklist |
| `FLOW-12` | Re-engagement respects consent and urgency. | Ethics; trust. | Is this wanted? | Opt-in, batched |

## Z1–Z6 — ACCESSIBILITY (A11Y)

| ID | Rule | Mechanism | Diagnostic | Default |
|---|---|---|---|---|
| `A11Y-01` | Text 4.5:1; large text/UI 3:1. | Legibility floor. | Measure. | WCAG AA |
| `A11Y-02` | Targets ≥24×24; 44×44 touch. | Motor precision. | Measure. | 24 min / 44 touch |
| `A11Y-03` | Visible focus on every interactive element. | Keyboard orientation. | Tab through. | 2px ring, 2px offset, 3:1 |
| `A11Y-04` | Full keyboard path, no traps. | Operability. | Complete task without mouse. | Logical tab order |
| `A11Y-05` | Use native semantics; ARIA only when necessary. | AT compatibility. | Is it a real button? | `<button>`, `<a>`, `<input>` |
| `A11Y-06` | Every input has a programmatic label. | Screen reader. | Is it announced? | `<label for>` |
| `A11Y-07` | Logical heading order and landmarks. | Navigation by structure. | Can you jump by heading? | h1→h6, landmarks |
| `A11Y-08` | Reflow at 320px / 400% zoom without loss. | Low vision. | Zoom to 400%. | No horizontal scroll |
| `A11Y-09` | Honor reduced motion and contrast preferences. | Vestibular/low vision. | Media queries respected? | `prefers-*` |
| `A11Y-10` | Never color-only meaning. | CVD. | Grayscale test. | Icon/text redundancy |
| `A11Y-11` | Announce errors and dynamic updates. | Screen reader. | Is the error spoken? | `aria-live` |
| `A11Y-12` | Images have alt text; decorative images are hidden. | Comprehension. | Is alt meaningful? | `alt=""` for decorative |
| `A11Y-13` | No keyboard trap; modals restore focus. | Operability. | Can you escape? | Focus management |
| `A11Y-14` | Support autofill and accessible authentication. | Cognitive/motor access. | Paste/autofill allowed? | `autocomplete` |

## Z3–Z6 — BEHAVIOR (BEH)

| ID | Rule | Mechanism | Evidence | Ethical line |
|---|---|---|---|---|
| `BEH-01` | Reduce processing cost; fluency feels like quality. | System 1 / processing fluency | A | Don't use fluency to disguise weak claims |
| `BEH-02` | Structure choices; don't delete them. | Hick's law | A lab | Preserve expert options |
| `BEH-03` | Size and place targets by frequency and risk. | Fitts's law | A | Never enlarge "accept" to steer consent |
| `BEH-04` | Externalize memory; show state and history. | Working memory / recognition | A | — |
| `BEH-05` | Absorb complexity into defaults and automation. | Tesler's law | B | Never hide complexity that informs a decision |
| `BEH-06` | Follow learned conventions for interaction grammar. | Jakob's law / transfer | B | Don't entrench a harmful convention |
| `BEH-07` | Show the next step, not the whole staircase. | Progressive disclosure | A | Don't hide frequent essentials |
| `BEH-08` | Ask for commitment after value, not before. | Progressive commitment | C | Each step must remain genuinely optional |
| `BEH-09` | Default the best option for the user. | Default effect | A | No pre-checked consent; easy reversal |
| `BEH-10` | Frame outcomes truthfully, both gain and loss. | Framing / loss aversion | A/B | No fabricated loss or urgency |
| `BEH-11` | Use real, specific, similar social proof. | Social proof | B/C | No fake counts or irrelevant crowds |
| `BEH-12` | Make progress visible toward a real goal. | Goal gradient / Zeigarnik | A/B | No fake progress or unearned head starts |
| `BEH-13` | Design endings deliberately. | Peak-end rule | B | Don't fake a good ending over a bad process |
| `BEH-14` | Support autonomy, competence, relatedness. | Self-determination theory | B | No controlling rewards for creative work |
| `BEH-15` | Diagnose behavior as motivation × ability × prompt. | Fogg / COM-B | B heuristic | Not a predictive equation |
| `BEH-16` | Flag and refuse dark patterns: obstruction, forced action, sneaking, urgency, confirmshaming. | Manipulation erodes trust | B | Symmetric cancel/exit, no roach motel |

## Z0–Z6 — CRAFT & SYSTEM (CRAFT)

| ID | Rule | Mechanism | Diagnostic | Default |
|---|---|---|---|---|
| `CRAFT-01` | Tokens, not one-off values. | Consistency + maintainability. | Any hard-coded hex/px? | Semantic tokens |
| `CRAFT-02` | One radius family by role. | Shape coherence. | Mixed radii? | 4/6/8/12/999 |
| `CRAFT-03` | Borders before shadows; one elevation level. | Low noise; figure-ground. | How many shadows? | 1 overlay shadow |
| `CRAFT-04` | Align to a grid; verify optically. | Rhythm + perceived order. | Off-grid elements? | 4/8 grid + optical nudges |
| `CRAFT-05` | Consistent icon stroke, size, and metaphor. | Recognition + coherence. | Mixed stroke weights? | 1.5–2px, 16/20/24 |
| `CRAFT-06` | One voice: sentence case, active verbs, no jargon. | Processing fluency + trust. | Does it sound like one product? | Plain, direct |
| `CRAFT-07` | Every component has a complete state inventory. | Robustness. | Which states are missing? | 12-state model |
| `CRAFT-08` | Remove one thing. | Prägnanz; noise reduction. | What can go? | Fewer elements |

---

## Conflict quick-reference

| Collision | Winner | Why |
|---|---|---|
| Density vs target size | Target size | Accessibility floor |
| Consistency vs correctness | Correctness | A bad pattern repeated is still bad |
| Discoverability vs efficiency | Both, layered | Visible path + shortcut |
| Aesthetics vs legibility | Legibility | Comprehension floor |
| Delight vs speed | Speed in critical path | Frequency × stakes |
| Choice vs paralysis | Progressive disclosure | Capability preserved |
| Feedback vs interruption | Passive first | Attention cost |
| Automation vs control | Control for irreversible | Trust asymmetry |
| Simplicity vs power | Simple surface, deep power | Progressive disclosure |
| Novelty vs familiarity | Familiar grammar, novel value | Learning cost |

---

## Evidence grades (for `BEH`)

- **A** — robust experimental evidence (replicated, often lab + field).
- **B** — good evidence but context-dependent or field-dominated.
- **C** — plausible, mixed, or largely correlational.
- **D** — weak/contested; use as a hypothesis, not a rule.

Principles graded C/D in `05-behavioral-principles.md` (ego depletion, learning styles, universal color psychology, "7±2", "users don't scroll", "3-click rule") should not be cited as law.
