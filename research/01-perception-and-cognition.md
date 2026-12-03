# Layer 0 — Perception and Cognition

**The machinery under every interface.**

An interface is not read; it is parsed. Before a user knows what a screen *means*, the visual system has ranked its elements by salience, grouped them into objects, assigned figure and ground, and predicted what will move. Most of what designers call "polish" is this layer working correctly. Most of what they call "confusing" is this layer working correctly on the wrong stimulus.

This layer is deliberately pre-semantic. It does not care whether the product is a tax tool or a video editor. It cares about luminance, distance, chunk count, and milliseconds. That is why it transfers across domains — and why it can be audited without users, by degrading the stimulus until only perception remains.

**Evidence tags:** `[ESTABLISHED]` replicated peer-reviewed finding; `[ROBUST]` converging evidence and strong practice consensus; `[FOLKLORE]` popular but unsupported or misapplied (see the ledger at the end).

This layer supplies the mechanisms behind the Z0 rules in `10-principle-registry.md` (`PERC-*`, `GEST-*`, `COLOR-*`, `TYPE-*`, `SPACE-*`, `MOTION-*`, `COG-*`). When principles collide, the framework's order applies: **safety > comprehension > efficiency > consistency > delight**. Perception explains *why* a rule exists; it does not override accessibility or comprehension.

## How to use this layer: four tests, six questions

Run every screen through four filters. Each removes a channel the designer may be leaning on.

| Test | Removes | Reveals |
|---|---|---|
| **Squint / 6–8px blur** | Fine text, 1px borders | Luminance mass, rank, whether the primary action survives |
| **Grayscale** | Hue | Whether color is doing work luminance should do |
| **200 ms flash** | Reading and reconstruction | First-pass salience |
| **320 px width** | Horizontal space | Grouping collapse and truncation |

Then ask: (1) What are the first three things I see, and is that the intended order? (2) How many distinct levels of emphasis exist? (3) What groups here, and by what cue? (4) What must the user hold in memory between screens? (5) What changed, and would someone looking elsewhere notice? (6) What does the user see in the first 100 ms after acting?

Every principle below recurs at four scales: **atomic** (a single control), **composite** (a component cluster such as a form or toolbar), **page** (a whole screen), and **flow** (a sequence of screens). The quick-reference table maps each principle to its characteristic manifestation at each scale.

---

## 1. Visual hierarchy: the salience race

### 1.1 Pre-attentive processing

**Mechanism.** The visual system extracts luminance, color, orientation, size, motion, and depth in parallel before attention is allocated. Treisman and Gelade (1980) showed that a target defined by one feature "pops out" regardless of distractor count, while a conjunction of features requires serial search. Itti and Koch (1998) formalized the resulting bottom-up saliency map. The first 200–500 ms are governed by feature contrast, not labels or logic; Lindgaard et al. (2006) found stable visual-appeal judgments at 50 ms exposure, before content is read. `[ESTABLISHED]`

**Numbers.** Design for a 200–500 ms first pass. One dominant element per viewport region; one primary action per screen; at most one secondary accent. Pop-out is *relative*: three saturated colors or three shadows cancel one another.

**Fails when.** A gradient CTA, a colored badge, a promo banner, and a red notification dot compete at once. LLMs do this because each element is generated locally, with no global salience budget.

**Ask.** *Squint: what are the first three things I see, in order?*

### 1.2 The ranking channels

**Mechanism.** Capture strength runs roughly: **motion > luminance contrast > size > isolation/whitespace > saturation > weight > position > decoration**. Position matters mainly through reading order and is easily overridden by contrast. `[ROBUST]`

**Numbers.** Size steps below 10–15% are not reliably perceived; use ≥1.25× for a rank change. A 400→600/700 weight jump at UI sizes is worth roughly 15 Lc of contrast (APCA's estimate), so weight is a real hierarchy lever that costs no layout space. Light-mode ladder: primary 15–18:1, secondary 9–12:1, tertiary 5.5–7:1, quaternary/disabled 3–4.5:1. One maximum-contrast element per screen.

**Fails when.** Five grays at 4.5–6:1 produce no rank. Every heading is bold *and* colored *and* larger. Hierarchy is built only from size, producing giant headings over 12px body.

**Ask.** *Which single element has the highest contrast, and is it the primary task?*

### 1.3 Isolation and Von Restorff

**Mechanism.** Von Restorff (1933) showed that an item made distinct from a homogeneous list is recalled better. Modern accounts treat this as *relational* distinctiveness: the isolate must differ from a uniform background. The effect is robust but not automatic, and it concerns attention and memory, not importance. `[ESTABLISHED]`

**Numbers.** One isolate per group; two to three per section is the practical ceiling before the isolates form a new pattern. Isolation can come from *removing*: a 32px gap does the work of a red badge, more cheaply.

**Fails when.** "Make the CTA red" is applied when three other red elements exist. Every important sentence is bold, which is the same as bolding none.

**Ask.** *How many visually unique elements are here, and which is the intended isolate?*

### 1.4 Hierarchy that survives degradation

**Mechanism.** Blur removes high spatial frequency, leaving the luminance envelope; grayscale removes hue; a 200 ms flash removes reading. Hierarchy that survives all three is carried by the channels the visual system actually prioritizes. `[ROBUST]`

**Numbers.** 6–8px blur, full desaturation, 200 ms exposure, 320px width. Pass: ≤3 emphasis levels visible, primary action identifiable, group boundaries visible without borders, no tie for first.

**Fails when.** Rank lives in 1px borders and 11px labels and vanishes at blur; rank depends on equal-luminance hue differences.

**Ask.** *After blur and grayscale, what is the one thing to do here?* Two answers means zero.

---

## 2. Gestalt grouping: how the eye builds objects

Grouping precedes identification. You perceive *groups* before *things*, computed from geometry rather than labels. Strength order, roughly: **common region / uniform connectedness > proximity > similarity > continuity > closure**. `[ESTABLISHED]` (Wagemans et al., 2012.)

### 2.1 Proximity and the 1.5× rule

**Mechanism.** Kubovy and Wagemans (1995) quantified proximity with dot lattices: grouping strength decays exponentially with relative distance, and once one spacing exceeds another by more than about **1.5×**, observers almost never group along the wider spacing. Proximity also overrides similarity. `[ESTABLISHED]`

**Numbers.** Intra : inter group gap ≥ **1 : 1.5**, ideally 1 : 2–3. Label-to-field 4–8px; field-to-next-field 16–24px; within-card 12–16px; between cards 24–32px; between sections 48–96px. Preserve ratios at breakpoints, not absolute pixels.

**Fails when.** Labels sit equidistant between two fields ("label limbo"). Everything is `gap-4` because that is the framework default. Card padding equals card gap, so the grid becomes a texture of equal intervals.

**Ask.** *Is the label closer to its own field than to the previous one — by at least 1.5×?*

### 2.2 Similarity, common region, uniform connectedness

**Mechanism.** Similarity groups shared features; a shared enclosing boundary (common region) is stronger than proximity; a continuous region or line (uniform connectedness) is stronger still. `[ESTABLISHED]`

**Numbers.** Container padding must be *smaller* than the gap between containers, or container and spacing tell different stories. Do not stack four grouping cues (border + shadow + tint + big gap) at different scales; when they disagree, the user sees noise.

**Fails when.** "Box soup": every section is a card, so nothing is a group. Removing borders would collapse the page.

**Ask.** *If I remove every border and shadow, does this still group correctly?*

### 2.3 Continuity, closure, figure–ground, Prägnanz

**Mechanism.** The visual system prefers the simplest interpretation that fits the contour (Prägnanz, Wertheimer 1923), completes partial shapes, and assigns figure versus ground. Shared edges create implied continuity: the eye follows an alignment line even when none is drawn. `[ESTABLISHED]`

**Numbers.** Two to four distinct alignment x-positions per column. A 1px misalignment is visible on a shared edge; 4px is obvious. Do not mix centered and left-aligned text in one stack. In dark mode, keep surface steps distinct or figure–ground becomes ambiguous.

**Fails when.** "Close enough" alignment (13px vs 16px) creates a visible stagger. Translucent stacked panels leave the user unsure what is on top.

**Ask.** *Trace the vertical alignment lines. How many distinct left edges exist?*

### 2.4 Common fate

**Mechanism.** Elements that move together are perceived as one group. In interfaces this governs transitions: a panel and its contents that animate separately read as unrelated. `[ESTABLISHED]`

**Numbers.** Stagger ≤30 ms per item; shared transform origin; one or two moving objects per transition.

**Fails when.** Every element fades in with its own delay, so content "assembles" and the interface feels slower than it is.

**Ask.** *During the transition, do related elements move as one object?*

---

## 3. Color: luminance first, hue second

### 3.1 The luminance channel carries structure

**Mechanism.** Luminance carries form, edge, and contrast; hue is a lower-acuity channel. Simultaneous contrast shifts a color's appearance with its surround, and color constancy means the same hex reads differently on white and near-black. Build hierarchy in luminance; use hue for identity and semantics. `[ESTABLISHED]`

**Numbers.** Emphasis ladders should be lightness steps. Light mode: 15–18 / 9–12 / 5.5–7 / 3–4.5:1. Dark mode: ~13–15 / ~7 / ~4.5:1. Two hues at the same L* read as one mass at a glance.

**Fails when.** "Blue-gray on gray-blue" looks deliberate in Figma and muddy on a laptop. Colored text on a colored surface at equal luminance is unreadable regardless of hue contrast.

**Ask.** *Grayscale the screen. How many levels of emphasis remain?*

### 3.2 Simultaneous contrast and chromostereopsis

**Mechanism.** Chromostereopsis is the illusion that saturated colors sit at different depths, caused by transverse chromatic aberration: short and long wavelengths focus at slightly different retinal positions, and the brain reads the disparity as depth. Red-on-blue is the classic case; it is stronger on dark backgrounds, varies by observer, and is exaggerated by some corrective lenses. Saturated blue on black also produces the largest accommodative lag in reading studies (~0.6 D). `[ESTABLISHED]`

**Numbers.** Avoid adjacent saturated red/blue, especially as text on dark. Keep chroma of large surfaces low. Reserve blue for fills, icons, and large shapes; do not set body text in saturated blue on black.

**Fails when.** A neon gradient sits on near-black; `#FF0000` error text sits on `#000`; blue links sit on black.

**Ask.** *Are two saturated hues of similar luminance adjacent? Separate or desaturate one.*

### 3.3 Semantic color systems

**Mechanism.** Color meaning is learned and cultural: red is danger in Western finance but up/positive in Chinese markets. Semantic tokens work because they are consistent *within a product*, not because hues are innate. WCAG 1.4.1 requires that color not be the only carrier of meaning. `[ESTABLISHED]`

**Numbers.** Four to six roles (danger, success, warning, info, neutral, brand), each with base, subtle background, border, and text-on-subtle variants, all contrast-checked. Every status needs icon + label + color.

**Fails when.** Red/green alone encodes pass/fail — about 8% of men and 0.5% of women have some color vision deficiency, most commonly red-green. Brand color doubles as error.

**Ask.** *Turn off color: can every status still be read? Does red mean danger or brand here?*

### 3.4 Dark mode physics

**Mechanism.** Light text on dark produces halation (irradiation), worse for viewers with astigmatism. Pure `#000` maximizes it, leaves no darker surface for elevation, and causes OLED black smear on scroll. Shadows are invisible on dark, so elevation must come from lightness. `[ROBUST]`

**Numbers.** Base `#121212`–`#1A1A1A` (Material 2's canonical value is `#121212`). Elevation +3–5% lightness per level, or white at ~5/8/11/12% overlay. Desaturate accents ~10–20% and raise lightness; do not reuse light-mode hexes. Body text ~87–90% white, not `#FFF`. Borders ~10–15% white. Avoid `#000`/`#FFF` at 21:1.

**Fails when.** `bg-black text-white` is treated as dark mode. Light tokens are inverted mechanically. Cards rely on shadows. Disabled text lands at 2:1.

**Ask.** *Does elevation read without shadows? Is the base surface pure black — and if so, why?*

### 3.5 WCAG 2.2 versus APCA

**Mechanism.** The WCAG 2 ratio `(L1+0.05)/(L2+0.05)` is perceptually non-uniform, polarity-blind, and the `+0.05` inflates dark-mode ratios. APCA models polarity, size, and weight and returns a signed Lc. WCAG 2.2 is normative; APCA is the better perceptual model but is not normative and WCAG 3's algorithm is undecided. Use both: WCAG for conformance, APCA for perception. `[ESTABLISHED]`

**Numbers.** AA: 4.5:1 normal, 3:1 large (≥24px or ≥18.66px bold), 3:1 non-text (1.4.11). AAA: 7:1 / 4.5:1. APCA light-background equivalents: Lc 60 ≈ 4.5:1, 45 ≈ 3:1, 75 ≈ 7:1; body typically Lc 75–90. WCAG 2.2 adds 2.5.8 target size (24×24 AA); 2.5.5 sets 44×44 at AAA; also new are 2.4.11 focus not obscured, 2.5.7 dragging, 3.2.6 consistent help, and 3.3.7 redundant entry.

**Fails when.** A pair passes 4.5:1 but is 11px thin — APCA would reject it. 4.5:1 is treated as good design rather than a floor. An LLM claims compliance without computing.

**Ask.** *What is the ratio at this size and weight — and does the dark-mode token still pass?*

---

## 4. Typography: legibility, then readability, then rank

### 4.1 Legibility versus readability

**Mechanism.** Legibility is whether glyphs can be distinguished; readability is whether reading can be sustained. Product UI needs legibility plus rapid scanning; long-form needs readability. `[ESTABLISHED]`

**Numbers.** UI body 14–16px (16 default; 14 acceptable in dense UI with high x-height). Line-height 1.4–1.6 for UI, 1.5–1.65 for prose. x-height ~65–70% of the em. Avoid below 12px except metadata; never for primary content. Tighter leading for short lines and headings, looser for long measures and tall x-heights. If the family has an optical-size axis (`opsz`), use it: it adjusts stroke contrast and spacing for the rendered size.

**Fails when.** 12px gray body is used to "look dense." 18px body in a data table wastes space. Paragraphs get 1.2 leading.

**Ask.** *At 100% zoom, is body ≥14px with ≥1.4 leading?*

### 4.2 Measure

**Mechanism.** Reading proceeds by saccades of roughly 7–9 characters and fixations of 200–250 ms. At line end the eye makes a return sweep and must find the next line's start. Too long and it lands on the wrong line; too short and the rhythm breaks. `[ESTABLISHED]`

**Numbers.** 45–75 characters per line, 66 ideal (Bringhurst); 40–50 for multi-column. Cap UI prose at 65–70ch. Longer lines need more leading; the better fix is a shorter line.

**Fails when.** Full-width paragraphs at 1200px run 150+ characters. Centered long paragraphs make the return sweep unpredictable.

**Ask.** *Is the longest body line under 80 characters?*

### 4.3 Type scales, and hierarchy without size

**Mechanism.** A modular scale (base × ratio^n) produces consistent rank and ends 22-vs-23 arguments. But size is expensive in dense UI: weight and luminance create hierarchy at zero spatial cost, which is why Linear/Vercel-class interfaces lean on 400/500/600 and gray steps. `[ROBUST]`

**Numbers.** 1.125–1.2 for dense product UI; 1.2 as a safe app default; 1.25 general web; 1.333 editorial. Five to eight steps. Adjacent steps ≥10–15% apart. At most three weights. Size = structural rank; weight = emphasis within rank; color = de-emphasis.

**Fails when.** Six sizes at 14/15/16/17/18/20. Every heading is larger, bolder, *and* colored. 700 everywhere.

**Ask.** *Are adjacent sizes at least 10% apart — and how many rely on weight alone?*

### 4.4 Numerals, truncation, optical alignment, pairing

**Mechanism.** Tabular figures give every digit the same advance width, so columns do not shift as values change; proportional figures read better in prose. Optical alignment compensates for the fact that the eye judges mass and ink, not bounding boxes. Truncation is a lossy compression of identity, so it must preserve the segment that distinguishes one item from another. `[ROBUST]`

**Numbers.** Tabular numerals (`font-variant-numeric: tabular-nums`) for tables, counters, timers, prices; proportional for prose. Middle-truncate paths and filenames so the extension survives; never truncate an action's primary label; reserve space for the longest state to prevent layout shift. Optical: 1–2px overhang for circles, 6–8px icon-to-label gap, align text baselines rather than boxes. Two families maximum; one with a wide weight range is usually better.

**Fails when.** Numbers jitter in a live table. "Delete workspace…" becomes "Delete wor…". Icons centered by bounding box look low.

**Ask.** *Do numbers change width as they update? What is lost when this truncates?*

---

## 5. Spacing and layout geometry

### 5.1 The grid

**Mechanism.** A constrained scale reduces decisions and creates rhythm. Eight divides cleanly at 1.5×, 2×, and 3× device pixel ratios; five becomes 7.5 at 1.5×. `[ROBUST]`

**Numbers.** 4pt base, 8pt preferred for layout. Scale 4/8/12/16/24/32/48/64/96. Control heights 28/32/36/40/44. Icons 16/20/24. Targets 44×44 (Apple), 48dp (Material), 24×24 CSS px minimum (WCAG 2.5.8 AA). Fitts's law explains why size and distance trade off: `MT = a + b·log2(2D/W)`, so a target at a screen edge or corner has effectively infinite width and is cheap to acquire; a small target in the middle of a dense toolbar is expensive. Respect safe areas — notch, home indicator, browser chrome — and do not put primary actions under a fixed header or in the bottom 34px on iOS.

**Fails when.** Arbitrary 13/18/22px values accumulate. Type is forced onto the 8px grid and line-height breaks.

**Ask.** *How many spacing values in this component are not multiples of 4?*

### 5.2 Optical versus mathematical alignment

**Mechanism.** The eye judges alignment by ink, not bounding boxes. A circle inscribed in a square looks smaller; text with side bearings looks indented; a glyph's visual center sits above its geometric center. `[ESTABLISHED]`

**Numbers.** 1–2px overhang for round shapes; 6–8px icon-label gap; 0.5–1px nudges for icon-only buttons; align to cap-height or optical center.

**Fails when.** Perfectly centered icons look low. Badges with equal padding look top-heavy.

**Ask.** *Squint at the row: does it look centered, regardless of the numbers?*

### 5.3 Whitespace and density modes

**Mechanism.** Whitespace encodes grouping and rank; more space raises status. Density is both a task property (scanning vs reading) and a user preference; expert tools skew dense. `[ROBUST]`

**Numbers.** Compact 32px rows / 12px padding; default 40 / 16; comfortable 48 / 24. Section padding 2–4× component padding. Proximity ratio ≥1.5.

**Fails when.** `p-6` on everything flattens hierarchy. Empty space fills the viewport rather than grouping. Consumer spacing is applied to data tables.

**Ask.** *Does the primary element get more space than secondary ones?*

### 5.4 Corner radius and shape semantics

**Mechanism.** Curvature carries affect: Bar and Neta (2006) found curved objects liked more and sharp-angled objects liked less; follow-up work (2007) tied the effect to threat ratings and amygdala activation. Radius is also learned brand semantics: precision tools use small radii, consumer apps large ones. Consistency by role matters more than the value. `[ESTABLISHED]` / `[ROBUST]`

**Numbers.** 0–2px technical; 4–6px product-UI default; 8–12px cards and modals; 999px pills and avatars only. Nested radius: child = parent − padding.

**Fails when.** 16px radius on a 28px button makes an accidental pill. Nested cards share a radius, producing a "double corner."

**Ask.** *Is radius consistent by role, and does nesting subtract padding?*

---

## 6. Motion and time perception

### 6.1 The three clocks

**Mechanism.** Perceived performance is thresholded. Doherty and Thadani's 1982 IBM study found productivity rose when response fell below ~400 ms — a productivity finding, not a neural law. Nielsen's limits come from human factors: 0.1 s for direct manipulation, 1 s for flow, 10 s for attention. `[ESTABLISHED]` for 0.1/1/10; `[ROBUST]` for Doherty as a target.

**Numbers.** Feedback within 100 ms. Optimistic UI beyond ~400 ms. Spinner/skeleton only after ~300–500 ms to avoid flicker. Progress for >1 s, mandatory >10 s with cancel. Never leave an action unacknowledged.

**Fails when.** A spinner flashes for 80 ms. A 2 s modal shows nothing. Fake progress jumps backwards.

**Ask.** *What does the user see in the first 100 ms after acting?*

### 6.2 Duration, distance, easing

**Mechanism.** Larger elements and longer travel need more time, but past ~400–500 ms most transitions feel sluggish. Attention latches onto arrival and releases departure quickly, so exit should be faster. `[ROBUST]`

**Numbers.** Micro 100–150 ms; small components 150–200; menus 200–250 in / 150 out; modals and drawers 300–400 in / 200 out; full-screen 400–500. Desktop slightly faster than mobile; wearables ~30% shorter. Enter with ease-out, exit with ease-in, move with ease-in-out. Linear only for opacity, color, progress.

**Fails when.** 600 ms page transitions. Tooltip and modal share a duration. Exit is slower than entry. Bounce appears in a productivity tool.

**Ask.** *Does duration scale with distance, and is exit faster than entry?*

### 6.3 Motion as causal explanation

**Mechanism.** Motion is the strongest grouping cue and the cheapest way to explain where something came from or went. A shared-element transition preserves object identity; a crossfade says "different object." `[ROBUST]`

**Numbers.** Shared-element 250–400 ms; stagger 20–30 ms; one or two moving objects.

**Fails when.** Parallax, hover wobble, and micro-bounces add latency and no information. Every list item animates in.

**Ask.** *What does this animation explain that a static change would not?*

### 6.4 Reduced motion

**Mechanism.** Large-area motion, parallax, zoom, and spin can trigger nausea and dizziness in people with vestibular disorders. `prefers-reduced-motion` is a user setting. `[ESTABLISHED]`

**Numbers.** Replace transform/parallax/zoom with opacity ≤150 ms or instant. Never autoplay large background video.

**Fails when.** The media query disables a decorative float while the 500 ms full-screen slide remains.

**Ask.** *With reduced motion on, is any large-area movement still present?*

---

## 7. Attention: what gets seen, and what gets missed

### 7.1 Change and inattentional blindness

**Mechanism.** Perception is not a recording; attention gates awareness. Simons and Chabris (1999) found roughly half of viewers missed a person in a gorilla suit crossing a basketball game while counting passes; a later replication found 83% of expert radiologists missed a gorilla inserted into a CT scan. Change blindness is the same failure for changes without a transient: a value can update in place, even while fixated, and go unseen. Under stress or time pressure, attention *tunnels*: peripheral status, warnings, and navigation effectively disappear. `[ESTABLISHED]`

**Numbers.** Toast 4–8 s for information, persistent for errors. Highlight a changed row for 1–2 s. Move focus to new content. Never auto-dismiss an error the user must act on.

**Fails when.** Background saves are silent. A value updates with no animation. An error appears above the fold while the user is at the bottom.

**Ask.** *If the user is looking at the wrong part of the screen, how would they know this changed?*

### 7.2 Scanning patterns and the fold

**Mechanism.** Users scan for information scent. The F-pattern is what happens to *unformatted* text: fixations cluster top-left because no stronger cue exists. It is a failure mode, not a reading law; the layer-cake pattern — reading headings — is the efficient scan when structure exists. Gutenberg and Z-pattern diagrams are layout heuristics with little controlled evidence; the Z fits sparse pages because it passes over most elements, not because eyes follow it. `[ESTABLISHED]` / `[FOLKLORE]`

**Numbers.** NN/g's 2018 eyetracking: 57% of page-viewing time above the fold, 74% in the first two screenfuls, 42% in the top 20% of the page. Attention drops sharply at the fold, but people scroll when scent is good. The real failure is a *false floor* — a design that looks complete when content continues.

**Fails when.** A 100vh hero with no content hint. A wall of text triggers F-scanning and the right side goes unread. A critical CTA sits below a decorative image.

**Ask.** *At the fold, is there a hint that content continues? Are there headings every 2–4 paragraphs?*

### 7.3 Banner blindness and attention residue

**Mechanism.** Banner blindness is learned ad-avoidance that generalizes to anything ad-shaped; NN/g documented it in 1997, replicated it in 2007 and 2018, and found adjacency to ads poisons nearby content. Attention residue (Leroy, 2009) is persisting cognition about a prior task that degrades the next one. `[ESTABLISHED]`

**Numbers.** Avoid ad-shaped units for important UI. At most one modal interrupt per session. Do not interrupt a flow with a newsletter prompt. Preserve entered context across steps.

**Fails when.** The most important feature is placed in a gradient banner and ignored. An onboarding modal fires on first load.

**Ask.** *Would a user's ad filter classify this as an ad? What did they just leave, and does this screen acknowledge it?*

---

## 8. Cognitive load: the working-memory budget

### 8.1 Four chunks, not seven

**Mechanism.** Miller's 1956 "seven plus or minus two" was a rhetorical estimate dependent on rehearsal and chunking. Cowan's 2001 reanalysis, controlling for rehearsal, puts pure working-memory capacity near **four chunks** (3–5). Cognitive load theory separates intrinsic load (task complexity) from extraneous load (presentation); since 2019, germane load is the allocation of resources to intrinsic load, not a third additive source. `[ESTABLISHED]`

**Numbers.** ≤4 items per decision group before chunking; ≤5–7 options per menu before grouping or search; ≤3 hierarchy levels per form step. Do **not** use 7±2 as a menu limit — it is a memory-span finding misapplied to choice.

**Fails when.** "7±2 menu items" is cited as law. A dashboard has 20 equal-weight widgets. Sixty toggles sit ungrouped.

**Ask.** *How many independent chunks must be held to complete this step?*

### 8.2 Recognition, chunking, progressive disclosure

**Mechanism.** Recognition is cheaper than recall; externalizing state reduces load; chunking increases effective capacity. Progressive disclosure defers rare options to a secondary layer and improves learnability and error rate, provided the split is right and the hidden layer is discoverable. `[ESTABLISHED]` / `[ROBUST]`

**Numbers.** Persistent labels, recent items, inline examples, defaults. Chunk 12 fields into 3 groups of 4 (NN/g). Two disclosure levels maximum; beyond that, usability drops. The split should be ~80/20. Name the hidden content ("Shipping and tax options"), never "Advanced."

**Fails when.** Placeholder-as-label disappears on typing and forces recall. A wizard hides earlier answers. "Advanced" is a junk drawer.

**Ask.** *What must the user remember from the previous screen? Is the hidden content named?*

### 8.3 Hick's law and choice

**Mechanism.** Hick (1952) and Hyman (1953): choice reaction time grows logarithmically with equiprobable alternatives, `RT = a + b·log2(n+1)`. But real menus are not random-choice tasks; familiarity, grouping, and visual search dominate. Choice overload is not robust either: a meta-analysis of 50 experiments (N = 5,036) found a mean effect near zero, with high variance. `[ESTABLISHED]` / `[FOLKLORE]` for the strong claim.

**Numbers.** Optimize grouping and distinctness, not raw count. 3–5 primary nav items; group above ~7; search above ~10–12; defaults remove decisions. Hick's cost per *doubling* is small next to the cost of a badly labeled option.

**Fails when.** Hick's law is used to delete options users need. The "3-click rule" is invoked. Navigation is hidden to "reduce choices."

**Ask.** *Are the options distinguishable and grouped, or merely few?*

### 8.4 Tesler's law and decision fatigue

**Mechanism.** Complexity is conserved; the only question is who absorbs it — user, designer, or system. Strong decision-fatigue claims (the Danziger parole study, ego depletion) are contested and poorly replicated; the defensible claim is that repeated micro-decisions accumulate cost. `[ROBUST]` / `[FOLKLORE]` for the strong version.

**Numbers.** Absorb complexity with defaults, auto-detection, remembered preferences, bulk actions, and undo instead of confirmation. Reserve confirmation for destructive or irreversible actions.

**Fails when.** Every action asks "Are you sure?" Timezone is requested manually. Users must choose a plan before seeing value.

**Ask.** *Who is paying this complexity cost — and could a default pay it instead?*

---

## 9. Signal detection, Weber's law, and feedback

### 9.1 Signal detection

**Mechanism.** Detection depends on sensitivity (d′) and criterion (bias). Interface design sets the criterion by making feedback loud or quiet. False alarms train users to ignore; misses destroy trust. The question is not "is there a message?" but "is signal strength matched to the cost of a miss?" `[ESTABLISHED]`

**Numbers.** Errors: persistent, high contrast, icon + text, near the cause and repeated at the action. Success can be quiet. Confirmations proportional to consequence. Never toast-only for a failed save.

**Fails when.** A failed-save toast disappears in 3 s. Every autosave fires a success toast. Warning and error look identical.

**Ask.** *What happens if the user misses this? Is the strength matched to that cost?*

### 9.2 Weber's law and the JND

**Mechanism.** The just-noticeable difference is a constant proportion of the baseline, `ΔI/I = k`. For brightness, k ≈ 0.08 — about an 8% change. Discriminability depends on relative, not absolute, change, and on perceived lightness rather than hex values. `[ESTABLISHED]`

**Numbers.** Hover/pressed states need ≥8–10% relative luminance shift, often one step in a 10-step surface scale. 5% white on `#000` is a larger perceptual step than 5% on `#888`. Non-text contrast ≥3:1. Focus rings 2px with 2px offset, ≥3:1 against both neighbors.

**Fails when.** Hover is invisible on a low-quality display. `#EEE` on `#FFF` is called a card. Focus only changes hue.

**Ask.** *Squint at the two states: can you tell which is hovered, pressed, or selected?*

### 9.3 Feedback timing

**Mechanism.** Feedback is a signal that the action registered; its timing follows the 0.1/1/10 s limits, and the control's state must remain legible throughout the wait. `[ROBUST]`

**Numbers.** Press feedback <100 ms; state change 100–200 ms; optimistic update and reconcile; never leave a control indeterminate >1 s without a progress signal. Disable-and-spin is usually worse than optimistic UI with rollback.

**Fails when.** A button does nothing until the network returns. A loading state shifts layout. A disabled button gives no reason.

**Ask.** *Is the control's state legible at every moment, including during the wait?*

---

## Folklore ledger

| Claim | Status | What is actually true |
|---|---|---|
| "Menus should have 7±2 items" | **Myth** | 7±2 is a memory-span estimate, not a choice limit; Cowan puts pure capacity near 4 chunks; choice depends on grouping, distinctness, and Hick's law. |
| "Users don't scroll" | **Myth** | False since the late 1990s. 57% of viewing time is above the fold, but people scroll with good scent; the real risk is a false floor. |
| "Everything important must be above the fold" | **Over-correction** | The fold matters, but long pages work when the top promises more and signposts exist. |
| "The F-pattern is how people read" | **Misread** | It is what unformatted text produces. Layer-cake scanning of headings is efficient; formatting prevents the F. |
| "Z-pattern / Gutenberg diagram is proven" | **Folklore** | Layout heuristics with little controlled evidence; the Z fits sparse pages because it passes over most elements. |
| "Red means urgency universally" | **Myth** | Color meaning is learned and cultural (red is up in Chinese finance). Use redundant, product-consistent semantics. |
| "Pure black and white is maximum contrast, so best" | **Myth** | 21:1 causes halation, especially with astigmatism, and kills elevation range. Use near-black surfaces and off-white text. |
| "4.5:1 means accessible" | **Half-truth** | A floor for normal text at default size/weight; ignores polarity and thin 11px type. Pair WCAG with APCA. |
| "More choices always cause overload" | **Not robust** | Meta-analysis of 50 experiments found a mean effect near zero; moderators matter. |
| "The 3-click rule" | **Myth** | No evidence of a three-click threshold; information scent and interaction cost matter more. |
| "The golden ratio gives the best type scale" | **Folklore** | No perceptual evidence that φ is optimal; ratios trade step count against contrast. |

---

## Quick reference

| # | Principle | Atomic → composite → page → flow | Key numbers | Characteristic failure | Diagnostic |
|---|---|---|---|---|---|
| 1 | Pre-attentive salience | Control salience → toolbar scan → page focal point → step orientation | 200–500 ms; one dominant element per region | Four competing pop-outs cancel | What are the first three things I see? |
| 2 | Channel strength | Button rank → card rank → section rank → progress emphasis | ≥1.25× size steps; one max-contrast element | Hierarchy on decoration or hue alone | Which element has the highest contrast? |
| 3 | Von Restorff | Badge → card → CTA → milestone | 1 isolate per group; ≤2–3 per section | Everything important is bold | How many unique elements are here? |
| 4 | Degradation tests | Icon legibility → component grouping → page hierarchy → flow clarity | 6–8px blur; 200 ms; 320px | Hierarchy vanishes without color | What survives squinting? |
| 5 | Proximity | Label–field gap → form groups → section rhythm → step grouping | Inter : intra ≥1.5×, ideally 2–3× | `gap-4` everywhere; label limbo | Is the label closer to its own field? |
| 6 | Common region | Input border → card → panel → wizard container | Container padding < container gap | Box soup; borders do all the work | Does it group without borders? |
| 7 | Continuity / Prägnanz | Icon alignment → row alignment → column grid → persistent chrome | 2–4 alignment x-positions; 1px visible | Mixed alignment; centered + left stacks | How many left edges exist? |
| 8 | Common fate | Press state → menu open → panel transition → route transition | Stagger ≤30 ms; 1–2 moving objects | Every element animates separately | Do related elements move as one? |
| 9 | Luminance hierarchy | Text tiers → card surfaces → page zones → mode switch | 15–18 / 9–12 / 5.5–7 / 3–4.5:1 | Equal-L* colors read as one mass | How many levels survive grayscale? |
| 10 | Chromostereopsis | Icon tint → gradient surface → hero → light/dark parity | Avoid saturated red/blue adjacency on dark | Neon gradient on near-black | Are saturated equal-luminance hues adjacent? |
| 11 | Semantic color | Status dot → alert → banner → audit trail | 4–6 roles; icon + label + color | Red/green alone; brand color as error | Can status be read without color? |
| 12 | Dark-mode physics | Border → card → modal → theme switch | Base `#121212`–`#1A1A1A`; +3–5% lightness; text ~87–90% white | `bg-black text-white`; reused tokens | Does elevation read without shadows? |
| 13 | Contrast standards | Label → body → hero → cross-screen consistency | AA 4.5 / 3 / 3:1; APCA Lc ~60 / 45 / 75 | Passing 4.5:1 with 11px thin type | What is the ratio at this size and weight? |
| 14 | Legibility / readability | Caption → body → headings → long-form | UI 14–16px; leading 1.4–1.6 | 12px gray body; 1.2 leading | Is body ≥14px and ≥1.4 leading? |
| 15 | Measure | Tooltip → card copy → article → docs | 45–75 cpl, 66 ideal; cap 65–70ch | 150-character lines | Is the longest line under 80 characters? |
| 16 | Type scale | Label → component → page → design system | 1.125–1.2 dense; 1.25 default; steps ≥10–15% | Six indistinguishable sizes | Are adjacent steps perceptibly different? |
| 17 | Numerals / truncation | Counter → table column → dashboard → live updates | `tabular-nums`; middle-truncate paths | Jittering numbers; "Delete wor…" | What is lost when this truncates? |
| 18 | Spacing grid | Padding → component height → layout → breakpoints | 4/8/12/16/24/32/48/64/96; targets 24/44/48 | Arbitrary 13/18/22px values | How many values are not multiples of 4? |
| 19 | Optical alignment | Icon → button → row → nav | 1–2px overhang; 6–8px icon gap | Icons look low; text looks indented | Does it *look* centered? |
| 20 | Density / whitespace | Control padding → row height → page density → density mode | 32/40/48px row modes; section 2–4× | Uniform `p-6`; viewport-filling gaps | Does the primary element get more space? |
| 21 | Corner radius | Input → card → modal → brand system | 0–2 / 4–6 / 8–12 / 999; child = parent − padding | Accidental pills; double corners | Is radius consistent by role? |
| 22 | Response thresholds | Press → menu → navigation → long task | 100 ms / 1 s / 10 s; Doherty ~400 ms | Spinner flicker; dead button | What happens in the first 100 ms? |
| 23 | Motion duration | State layer → popover → modal → route | 100–150 / 200–300 / 300–500 ms; ease-out in | 600 ms transitions; linear movement | Does duration match distance? |
| 24 | Causal motion | Toggle → menu → card–detail → flow continuity | 250–400 ms; stagger 20–30 ms | Decorative parallax and bounce | What does the motion explain? |
| 25 | Reduced motion | Hover → menu → page → full flow | Opacity ≤150 ms or instant | Only decorative motion disabled | Is large-area motion gone? |
| 26 | Change blindness | Inline validation → row update → toast → multi-step save | Toast 4–8 s; highlight 1–2 s; persistent errors | Silent saves; off-screen errors | How would they notice this changed? |
| 27 | Scanning / fold | Label → card → page → funnel | 57% above fold; 74% in two screenfuls | False floor; wall of text | Is there a hint that content continues? |
| 28 | Banner blindness | Badge → inline promo → hero → onboarding | ≤1 modal interrupt per session | Important feature styled as a promo | Would this be filtered as an ad? |
| 29 | Working memory | Field → form step → page → flow | ≤4 per group; ≤3 levels per step | 20 equal-weight widgets; 60 toggles | How many chunks must be held? |
| 30 | Recognition / disclosure | Label → field group → settings → wizard | 3 groups of 4; 2 levels; ~80/20 split | Placeholder-as-label; "Advanced" junk drawer | What must be remembered? |
| 31 | Hick's law | Toggle → menu → nav → plan choice | 3–5 primary nav; group >7; search >10–12 | Deleting needed options | Are options distinct and grouped? |
| 32 | Tesler's law | Default → smart field → settings → onboarding | Defaults, auto-detect, undo over confirm | Confirmation on every action | Who pays this complexity? |
| 33 | Signal detection | Validation → toast → error page → destructive action | Persistent errors; proportional success | 3 s error toast; success spam | What if they miss it? |
| 34 | Weber's law | Hover → selected → elevated → focus | ≥8–10% relative luminance change; 3:1 non-text | Invisible hover; `#EEE` on `#FFF` | Can you see the state change? |

---

## Citations

**Perception and attention**

- Treisman, A. M., & Gelade, G. (1980). A feature-integration theory of attention. *Cognitive Psychology*, 12(1), 97–136. https://doi.org/10.1016/0010-0285(80)90005-5
- Itti, L., & Koch, C. (1998). A model of saliency-based visual attention for rapid scene analysis. *IEEE TPAMI*, 20(11), 1254–1259. https://doi.org/10.1109/34.730558
- Lindgaard, G., Fernandes, G., Dudek, C., & Brown, J. (2006). Attention web designers: You have 50 milliseconds to make a good first impression! *Behaviour & Information Technology*, 25(2), 115–126. https://doi.org/10.1080/01449290500330448
- Simons, D. J., & Chabris, C. F. (1999). Gorillas in our midst. *Perception*, 28(9), 1059–1074. https://doi.org/10.1068/p281059
- Simons, D. J., & Levin, D. T. (1998). Failure to detect changes to people during a real-world interaction. *Psychonomic Bulletin & Review*, 5(4), 644–649. https://doi.org/10.3758/BF03208840
- Leroy, S. (2009). Why is it so hard to do my work? *Organizational Behavior and Human Decision Processes*, 109(2), 168–181. https://doi.org/10.1016/j.obhdp.2009.04.002

**Gestalt and grouping**

- Wagemans, J., Elder, J. H., Kubovy, M., Palmer, S. E., Peterson, M. A., Singh, M., & von der Heydt, R. (2012). A century of Gestalt psychology in visual perception: I. *Psychological Bulletin*, 138(6), 1172–1217. https://doi.org/10.1037/a0029333
- Kubovy, M., & Wagemans, J. (1995). Grouping by proximity and multistability in dot lattices. *Psychological Science*, 6(4), 225–234. https://doi.org/10.1111/j.1467-9280.1995.tb00597.x
- Harley, A. (2020). Proximity principle in visual design. Nielsen Norman Group. https://www.nngroup.com/articles/gestalt-proximity
- von Restorff, H. (1933). Über die Wirkung von Bereichsbildungen im Spurenfeld. *Psychologische Forschung*, 18, 299–342. Modern review: https://pubmed.ncbi.nlm.nih.gov/24203592/

**Color and contrast**

- W3C. (2024). *Web Content Accessibility Guidelines (WCAG) 2.2*. https://www.w3.org/TR/WCAG22/
- W3C WAI. Understanding SC 2.5.8: Target Size (Minimum). https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum
- Somers, A. APCA model. W3C Silver Task Force wiki. https://www.w3.org/WAI/GL/task-forces/silver/wiki/User:Myndex/APCA_model
- Material Design. Dark theme. https://m2.material.io/design/color/dark-theme.html
- Buie, E. (2011). Chromostereopsis in user experience design. http://luminanze.com/writings/chromostereopsis_in_ux_design.html
- Kitaoka, A. (2015). Chromostereopsis. *Encyclopedia of Color Science and Technology*. https://www.psy.ritsumei.ac.jp/akitaoka/Kitaoka2015_ReferenceWorkEntry_Chromostereopsis.pdf
- Wong, B. (2011). Points of view: Color blindness. *Nature Methods*, 8(6), 441. https://doi.org/10.1038/nmeth.1618
- Chaparro, A., & Chaparro, M. (2017). Applications of color in design for color-deficient users. *Ergonomics in Design*, 25(1), 23–30. https://doi.org/10.1177/1064804616635382

**Typography**

- Bringhurst, R. (2012). *The Elements of Typographic Style* (4th ed.). Hartley & Marks. Measure guidance: http://webtypography.net/2.1.2
- Rayner, K. (1998). Eye movements in reading and information processing: 20 years of research. *Psychological Bulletin*, 124(3), 372–422. https://doi.org/10.1037/0033-2909.124.3.372
- Google Fonts. Exploring x-height and the em square. https://fonts.google.com/knowledge/choosing_type/exploring_x_height_the_em_square
- Imperavi. Modular scale. *User Interface Typography*. https://www.imperavi.com/books/ui-typography/principles/modular-scale/

**Layout, spacing, shape**

- Android Developers. Grids and units. https://developer.android.com/design/ui/mobile/guides/layout-and-content/grids-and-units
- Bar, M., & Neta, M. (2006). Humans prefer curved visual objects. *Psychological Science*, 17(8), 645–648. https://doi.org/10.1111/j.1467-9280.2006.01759.x
- Bar, M., & Neta, M. (2007). Visual elements of subjective preference modulate amygdala activation. *Neuropsychologia*, 45(10), 2191–2200. https://doi.org/10.1016/j.neuropsychologia.2007.03.008

**Time, motion, performance**

- Doherty, W. J., & Thadani, A. J. (1982). The economic value of rapid response time. IBM. Summary: https://www.ux-guidelines.com/doherty-threshold.html
- Nielsen, J. (1993). Response times: The 3 important limits. NN/g. https://www.nngroup.com/articles/response-times-3-important-limits/
- Nielsen, J. (2009). Powers of 10: Time scales in user experience. NN/g. https://www.nngroup.com/articles/powers-of-10-time-scales-in-ux/
- Material Design 3. Easing and duration. https://m3.material.io/m3/pages/motion-easing-and-duration/applying-easing-and-duration

**Attention and scanning**

- Nielsen, J. (2007). Banner blindness: The original eyetracking research. NN/g. https://www.nngroup.com/articles/banner-blindness-original-eyetracking
- Pernice, K. (2019). Banner blindness revisited. NN/g. https://www.nngroup.com/articles/banner-blindness-old-and-new-findings
- Nielsen, J. (2018). Scrolling and attention. NN/g. https://www.nngroup.com/articles/scrolling-and-attention/
- Pernice, K. (2017). F-shaped pattern of reading: Misunderstood, but still relevant. NN/g. https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/
- Nielsen, J. (2019). Text scanning patterns: Eyetracking evidence. NN/g. https://www.nngroup.com/articles/text-scanning-patterns-eyetracking/
- Lidwell, W., Holden, K., & Butler, J. *Universal Principles of Design* (Gutenberg entry notes little empirical evidence). https://www.oreilly.com/library/view/the-pocket-universal/9781627883665/xhtml/ch064.html

**Cognition and choice**

- Miller, G. A. (1956). The magical number seven, plus or minus two. *Psychological Review*, 63(2), 81–97. https://doi.org/10.1037/h0043158
- Cowan, N. (2001). The magical number 4 in short-term memory. *Behavioral and Brain Sciences*, 24(1), 87–114. https://doi.org/10.1017/S0140525X01003922
- Cowan, N. (2010). The magical mystery four. *Current Directions in Psychological Science*, 19(1), 51–57. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2864034/
- Sweller, J., van Merriënboer, J. J. G., & Paas, F. (2019). Cognitive architecture and instructional design: 20 years later. *Educational Psychology Review*, 31(2), 261–292. https://doi.org/10.1007/s10648-019-09465-5
- Hick, W. E. (1952). On the rate of gain of information. *Quarterly Journal of Experimental Psychology*, 4(1), 11–26. https://doi.org/10.1080/17470215208416600
- Hyman, R. (1953). Stimulus information as a determinant of reaction time. *Journal of Experimental Psychology*, 45(3), 188–196. https://doi.org/10.1037/h0056940
- Fitts, P. M. (1954). The information capacity of the human motor system. *Journal of Experimental Psychology*, 47(6), 381–391. https://doi.org/10.1037/h0055392
- Scheibehenne, B., Greifeneder, R., & Todd, P. M. (2010). Can there ever be too many options? *Journal of Consumer Research*, 37(3), 409–425. https://doi.org/10.1086/651235
- Nielsen, J. (2006). Progressive disclosure. NN/g. https://www.nngroup.com/articles/progressive-disclosure/
- Tesler, L. Law of conservation of complexity. https://lawsofux.com/teslers-law
- Green, D. M., & Swets, J. A. (1966). *Signal Detection Theory and Psychophysics*. Wiley. Overview: https://wixtedlab.ucsd.edu/publications/wixted2019/The_Forgotten_History_of_Signal_Detection_Theory.pdf
