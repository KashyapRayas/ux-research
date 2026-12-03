# Reference Teardowns — Linear, Vercel, and the "Premium Product UI" Dialect

> Source: live captures via Mobbin MCP (Linear web + iOS, Vercel web, developer marketing sites, Linear onboarding flow). Measurements are logical-pixel approximations normalized to a 1440px web viewport; treat them as ranges, not exact brand specs.
>
> Purpose: extract the *decision rules* behind interfaces that read as precise, calm, and fast — so they can be encoded as principles rather than copied as skins.

---

## 0. Why these references matter

Linear and Vercel are not "beautiful" in the decorative sense. They are beautiful because almost every pixel is doing an informational job:

- One accent color, used sparingly enough that it still means something.
- Borders instead of shadows; one elevation level instead of five.
- Metadata is de-emphasized to the edge of legibility, so primary content wins without shouting.
- Density is high, but rhythm is strict — 4px base, consistent row heights, aligned columns.
- Interaction is keyboard-first; the mouse is an accelerator, not a requirement.
- States are designed: hover, focus, selected, empty, loading, error, permission-denied.

This is a **low-noise, high-signal** dialect. It is the right default for professional tools, dashboards, and any product where the user's content — not the chrome — should be the hero.

---

## 1. Linear — application shell

**Observed structure**

| Region | Approx. size | Contents |
|---|---|---|
| Left sidebar | 220–240px, fixed | Workspace switcher, search, new-issue icon; nav groups: Inbox / My issues; Workspace (Projects, Views, More); Teams (Issues, Projects, Views); Try (Import, Invite, Initiatives, Cycles, GitHub). Footer: What's new. |
| Main header | 48–56px | Scope title + view tabs (All issues / Active / Backlog) + filter, display, overflow icons. |
| Content | fluid, full-bleed rows | Grouped list; no max-width — density is the point. |
| Optional right panel | 280–320px | Properties, milestones, progress. |

**Why it works**

1. **Persistent orientation.** The sidebar answers "where am I?" before the content answers "what is this?" — wayfinding precedes content. Group labels (`Workspace`, `Your teams`, `Try`) are 11px uppercase-ish muted, creating *common region* without boxes.
2. **A stable frame around volatile content.** The shell never moves; only the middle pane changes. This is the spatial equivalent of a fixed header — it offloads re-orientation cost on every navigation.
3. **Three-level hierarchy in the nav**: workspace → team → view. This is a *hierarchical* navigation model, not a flat menu, so it scales past 7 items without Hick's-law paralysis.
4. **Progressive disclosure of nav.** `More` hides 5+ secondary destinations. `Try` separates onboarding/exploration from daily work. The nav is not a sitemap; it is a prioritized itinerary.
5. **The sidebar is quiet.** Low contrast icons, no background fills except the active row. Active state = subtle lighter surface + brighter text, not a saturated block. This keeps the accent color available for status.
6. **Bottom anchor.** "What's new" sits at the bottom — low-priority, time-sensitive information gets the lowest-attention slot, not the top.

**Numbers to steal**

- Sidebar: 220–240px; collapse below ~1100px viewport; icon rail 48–56px.
- Nav row: 28–32px height; 8px horizontal padding; 12–13px label.
- Section label: 11px, muted ~45% opacity, 16px top margin.
- Active row: 6px radius, surface +1 step lighter, text +1 step brighter.
- Header: 48–56px; title 13–14px medium; tabs 12–13px.
- Content gutter: 16–24px; row height 32–36px (comfortable) / 28px (compact).

**Failure modes this avoids**

- Icon-only rail with no labels → recognition failure.
- More than ~7 top-level nav items with equal weight → no priority.
- Active state using the brand accent → accent loses semantic meaning.
- Sidebar with cards, shadows, and multiple background colors → chrome competes with content.

**Diagnostic**

> Squint at the screen. Can you still tell where you are, what the page is, and what the primary object is? If the sidebar and the content have equal visual weight, the hierarchy is wrong.

---

## 2. Linear — list / index screen

**Observed anatomy**

- Page header: scope title (`AS Mobbin`), view tabs, right-side utility icons (filter, display options, more).
- Group header: status icon + label + count, 32px, sticky; `+` appears on hover at the right edge.
- Row: `[drag handle on hover] [status ring] [ID] [title] [labels] [project] [assignee] [date]`.
- Hover: row background +2–3% lighter; drag handle and checkbox fade in at the left; row actions appear at the right.
- Selection: checkbox checked, row tinted with accent at ~8% alpha; a floating bulk-action bar appears bottom-center (`6 selected · Archive · Cancel · Actions`).
- Metadata: 11–12px, muted (#8a8f98 on dark), right-aligned in a stable column rhythm.
- Hidden-items notice: "2 issues hidden by display options · Show options" — transparency plus a recovery path.

**Why it works**

1. **Rows are the unit, not cards.** For scanning a homogeneous dataset, horizontal rows maximize items per screen and align metadata into columns the eye can compare vertically. Cards would add padding and break column comparison.
2. **The left edge is the scan anchor.** Status ring, then ID, then title — the eye enters at a fixed x-position on every row. Consistency of entry point is what makes a list feel fast.
3. **Metadata recedes by contrast, not by removal.** Labels, project, assignee, and date are all present but at 11–12px and low contrast. This is *layered scanning*: title first, metadata only when needed. Removing metadata would force a detail visit; shouting it would slow the scan.
4. **Hover-revealed affordances reduce resting noise.** Checkboxes and drag handles are only useful when the pointer is on the row. Hiding them until hover keeps the resting state calm while preserving discoverability. The trade-off: they must also be reachable by keyboard and always visible on touch.
5. **Bulk actions are contextual, not permanent.** The action bar materializes only when selection is non-zero, and it states the count. This is *feedback* + *constraint*: the user always knows the scope of the action before committing.
6. **Grouping by status externalizes the workflow model.** The user doesn't have to remember states; the list teaches the pipeline (In Progress → Todo → Backlog). Group headers act as *common region* boundaries without drawing boxes.
7. **Counts on groups provide closure and progress.** `In Progress 5`, `Backlog 21` — numbers answer "how much is left?" at a glance (Zeigarnik / goal gradient).
8. **The hidden-items notice is trust design.** Silently hiding rows under a filter is a classic "where did my data go?" failure. Naming the count and offering "Show options" preserves the user's model of the system.

**Numbers**

- Row: 32–36px; title 13px; ID 11px monospace-ish muted; metadata 11–12px.
- Group header: 28–32px; label 12px medium; count 11px muted.
- Column gaps: 12–16px; trailing metadata cluster right-aligned.
- Hover tint: 3–6% white on dark / 2–4% black on light.
- Selected tint: accent at 6–10% alpha + 1px accent border optional.
- Bulk bar: 40–44px tall, centered, 12px radius, shadow, 16px inset from bottom.
- Empty group: keep the header and show a single "No issues" line — never collapse the schema.

**Failure modes**

- Cards for tabular data → vertical waste, no column comparison.
- All metadata at full contrast → the title no longer leads.
- Row actions always visible → visual noise and accidental clicks.
- Selection without a count/scope statement → destructive ambiguity.
- Filters that hide rows with no indication → lost-data panic.

---

## 3. Linear — detail / record screen

**Observed anatomy**

- Breadcrumb: `AS Mobbin › AS-35 Add dark mode toggle in user settings`, star, overflow.
- Right header utilities: `2 / 5` record navigation with up/down, copy link, subscribe, more.
- Center column: max-width ~720px. H1 title 22–24px semibold; description placeholder; formatting toolbar; sub-issues section with `0/4`; activity timeline; comment composer.
- Right properties panel: `Properties +`; Status, Priority, Assignee, Due date; then Labels, Project. Each row is label (muted) + value (bright) with an icon.
- Inline sub-issue creation expands in place with title, description, priority, assignee, date, labels, Cancel/Create.
- Destructive/irreversible actions are not adjacent to primary actions.

**Why it works**

1. **Three-pane model = context + object + attributes.** The list (context) stays visible on the left, the record occupies the center, and its properties sit on the right. The user never loses their place — a major reduction in navigation cost.
2. **Center column has a measure limit.** ~720px keeps prose readable (~70–80 characters) while the panel uses the remaining width. This is the typographic `measure` principle applied to app layout.
3. **Title is the anchor; properties are the periphery.** The eye lands on the title, then the description, then the right panel only when it needs a specific attribute. This matches the task: understand the object first, edit metadata second.
4. **Properties are inline-editable, not a separate "edit mode."** Every row is a control. This removes a mode switch and shortens the edit loop (Norman: reduce gulf of execution).
5. **Record navigation (`2 / 5`) supports serial browsing.** When reviewing a queue, the user can move next/previous without returning to the list. This is *flow preservation* — critical for triage work.
6. **Activity is chronological and low-contrast.** The timeline uses muted text and small avatars so it doesn't compete with the description; it is evidence, not headline.
7. **Comment composer is always present at the bottom of the content column**, not hidden behind a button. The cost of contributing is one click lower — reciprocity and participation.
8. **Sub-issues show progress (`0/4`)** — a built-in goal-gradient signal that makes completion tangible.

**Numbers**

- Center column: 680–760px max; 24px side padding.
- Title: 22–24px, weight 600, line-height 1.25.
- Body: 14px, line-height 1.55–1.6; muted placeholder.
- Property row: 32px; label 12px muted; value 12–13px bright.
- Right panel: 280–320px; 16px padding; 1px left border or tonal separation.
- Section spacing: 24–32px; activity item spacing 12–16px.
- Composer: min-height 80px; toolbar bottom-right; 8px radius.

**Failure modes**

- Full-page edit mode for a single field → mode-switch tax.
- Description column stretching to 1200px → unreadable measure.
- Properties in a modal → context loss.
- Destructive actions next to Save → misclick risk.
- No next/previous in a queue → constant round-trips.

---

## 4. Linear — settings

**Observed anatomy**

- `‹ Back to app` at the very top left, outside the settings frame — an escape hatch with the highest possible clarity.
- Settings sidebar ~200px: personal (Preferences, Profile, Notifications, Security & access, Connected accounts, Agent personalization), then grouped product/admin sections (Issues, Projects, Features, Administration, Your teams).
- Content column max-width ~680px, left-aligned.
- Page title 20px; section headers 13–14px medium; each setting row = label + one-line description on the left, control right-aligned.
- Rows separated by 1px hairlines; 16–20px vertical padding.
- Toggles are immediate-apply; dropdowns show current value; "Customize" opens a deeper surface.
- Theme picker previews each theme with a miniature `Aa` swatch — the option shows its effect, not just its name.

**Why it works**

1. **Settings are a separate place with a clear exit.** "Back to app" is not buried in a menu. Users fear being trapped in settings; an explicit escape reduces anxiety.
2. **Two-level IA: category sidebar + flat section list.** Settings are numerous but shallow. Grouping by object (Issues, Projects, Teams) matches the user's mental model better than grouping by verb (Create, Edit).
3. **Row pattern = label + consequence + control.** The description explains *what will happen*, not what the setting is. This is error prevention through comprehension.
4. **Immediate-apply for reversible settings, explicit save for consequential ones.** The save model follows risk: a theme toggle applies instantly; a workspace URL change needs confirmation. This is *constraint matched to reversibility*.
5. **Destructive and security settings live in their own section**, away from daily preferences. Spatial distance is a safety mechanism.
6. **Preview over prose.** Theme swatches show a mini interface, so the user evaluates the outcome rather than translating a label. Recognition over recall.
7. **Search in settings** (present in larger systems) is the escape valve for the "where is that toggle?" problem — settings IA should always be searchable past ~20 items.

**Numbers**

- Settings sidebar: 200–220px; content max 640–720px.
- Row height: 56–64px with description; 44–48px without.
- Label 13–14px medium; description 12–13px muted; control 32px.
- Section gap: 32–40px; hairline `rgba(255,255,255,0.06)` dark / `#eaeaea` light.
- Toggle: 36×20px track, 16px thumb; 44px hit area.

**Failure modes**

- Modal settings with no back path.
- Toggle without explaining consequence.
- Mixed save models on one page (some instant, some requiring Save) with no signal.
- Destructive reset adjacent to a benign toggle.
- Deep nesting beyond two levels.

---

## 5. Linear — command, search, and AI surfaces

**Observed**

- Command/search: a single input that expands into a full-width results surface with type tabs (`All / Issues / Projects / Documents`); results are grouped, each row has a type label in a left gutter, an icon, a title, and a right-aligned relative date. Rows ~40px.
- The empty search state is intentionally blank — no suggestions clutter, just the input and tabs.
- AI entry ("Ask Linear"): a large centered composer on an otherwise blank canvas; placeholder "Ask Linear…"; a `Skills` selector bottom-left; a send button bottom-right; three example cards below (Create a project / Research a topic / Draft a project update). A close `×` dismisses examples.
- The AI surface is *inside* the product shell (sidebar visible), not a separate chat app.

**Why it works**

1. **One input, many destinations.** Command palette collapses navigation, search, and actions into one learned gesture (⌘K). This is Hick's-law compression: instead of many buttons, one entry point with fuzzy recall.
2. **Type labels create a stable left gutter.** The eye can filter by kind before reading titles — pre-attentive categorization.
3. **Recency and type are the ranking signals.** Dates on the right answer "is this the one?" without opening it.
4. **AI is framed as an action surface, not a chatbot.** It sits where a command bar would; examples are verbs ("Create", "Research", "Draft"), not prompts. This reduces the blank-page problem and sets expectations of capability.
5. **The AI composer is centered and isolated**, with generous whitespace — a deliberate "mode" signal. The rest of the app recedes so the user knows they are talking to an agent, not editing a record.
6. **Skills are explicit and selectable.** Capability is visible and bounded, which builds trust better than an omnipotent-sounding prompt box.

**Numbers**

- Palette width: 560–680px; top offset ~15–20vh; input 48–56px; results 36–44px rows.
- Overlay scrim: black at 40–60% + 4–8px backdrop blur (optional).
- Type gutter: 72–88px; 11px muted.
- AI composer: 640–760px wide; 56–64px input; 16px radius; examples as 3 equal cards, 12px gap.
- Shortcut hints: 11px, `kbd` style 18–20px tall, 4px radius.

**Failure modes**

- Palette that only searches titles, not actions.
- No keyboard hint on the trigger → discoverability failure.
- AI chat bolted on as a floating bubble with no context.
- Giant gradient "AI" button that competes with the primary task.
- Examples that are nouns ("Analytics") instead of verbs ("Summarize this week").

---

## 6. Linear Mobile — small-screen translation

**Observed**

- Large title `My issues` at top-left; circular icon buttons (compose, overflow) top-right.
- Segmented control: pill container, active segment white with shadow, inactive muted text.
- Group headers: `In Progress` muted + `+`; 40–44px.
- Rows: 48–56px, two lines when metadata exists: line 1 = status ring + ID + title; line 2 = project icon + label + date + label chip; trailing avatar or `ASM-6`.
- Bottom navigation: **floating detached pill**, 16px inset from edges, ~56px tall, 5 items, active item = white rounded square. Items: Home, AI/sparkle, Star, Issues/layers, Search.
- Detail: back chevron + title, tabs, grouped by **priority** (High / Medium / Low / No priority) — a different grouping than desktop, chosen for mobile triage.
- Dark mode: near-black canvas, floating bar slightly lighter with blur; borders almost invisible.
- Empty state: blank content area with tabs still visible — the schema persists.

**Why it works**

1. **The floating tab bar sits in the thumb zone.** Bottom-anchored, inset from edges, ~56px tall — reachable with one hand. The detached pill also visually separates navigation from content, reducing mis-taps.
2. **Large title + compact actions = clear page identity.** The title is the first fixation; actions are secondary and icon-only because their meaning is conventional (compose, more).
3. **Segmented control over tabs** for 2–4 peer views: fewer pixels, clearer selected state, and it reads as a filter rather than a destination.
4. **Grouping changes with context.** Desktop groups by workflow status; mobile groups by priority. Same data, different first question: "what's next?" vs "what's most important right now?" This is *task-matched IA*, not consistency for its own sake.
5. **Rows gain a second line instead of hiding metadata.** Mobile has vertical room but not horizontal; stacking preserves information rather than truncating it.
6. **Floating nav preserves content underneath.** Content scrolls behind the translucent bar; the bar is an overlay, not a reserved strip. This maximizes usable height on small screens.
7. **Touch targets are ≥44px**, even when the icon is 20px. The visual size and the hit area are decoupled.

**Numbers**

- Tab bar: 56–64px tall; 12–16px side inset; 8–12px bottom inset; 24px icons; 44px hit areas.
- Header: 44–56px + safe area; title 28–34px (large title) or 20–24px (compact).
- Segmented control: 32–36px tall; 6–8px inner padding; active pill 4–6px radius.
- List row: 48–56px; 16px horizontal padding; 12px gap between text columns.
- Safe areas: top 44–59px, bottom 34px on notched devices.

**Failure modes**

- 5+ tabs with tiny labels and no active indicator.
- Primary actions at the top of the screen (out of thumb reach).
- Desktop table squeezed into mobile instead of re-grouped.
- Bottom bar flush to the edge with no safe-area padding.
- Hover-only affordances that never appear on touch.

---

## 7. Vercel — dashboard and project grid

**Observed**

- Left sidebar ~220px: `Find…` search trigger with ⌘K badge at top; nav (Projects, Deployments, Logs, Analytics, Speed Insights, Observability, Firewall, CDN, Environment Variables, Domains, Integrations, Storage, Flags, Agent, AI Gateway, Sandboxes, Workflows); bottom user row with plan badge; an "Action Required" alert card in the sidebar with a red icon and a single "Update Projects" link.
- Header: `All Projects` + team scope; centered `Overview` tab; right overflow.
- Content: search field, view toggle (list/grid), `Add New…` primary button with split dropdown.
- Left column: usage/billing card (`12 days remaining of Pro trial`, included credit `$10 / $20`, spend management, function invocations), alerts card ("Get alerted for anomalies…", "Upgrade to Pro"), recent previews.
- Right: 2-column project card grid. Each card: logo, name, repo, latest commit message, relative time, framework icon, status dot, `⋯` menu.
- Card menu: grouped popover with sections separated by dividers (favorite/actions, manage/transfer/settings, repository).
- Hover: subtle lift/shadow; menu appears.

**Why it works**

1. **The dashboard answers three questions in order: status, risk, action.** Usage/trial → alerts → projects. The left column is the "state of your account" rail; the right is the "state of your work." This is a deliberate reading order, not a random grid.
2. **Cards for heterogeneous objects, rows for homogeneous ones.** Projects vary in content (framework, repo, status), so cards carry the variety; issues are uniform, so rows win. This is the correct application of the card/table decision rule.
3. **Billing is visible but not dominant.** The trial card uses a neutral surface and small type; only the days-remaining and credit numbers are emphasized. Transparency without alarmism.
4. **Alert card is scoped and actionable.** One message, one link. It doesn't list ten warnings; it routes to the place where they can be handled. This avoids alert fatigue.
5. **The `⋯` menu is grouped by mental model** (this project → manage → repository), not alphabetically. Grouping by task reduces search time.
6. **Search is the first item in the sidebar.** For a system with 15+ destinations, search is the primary navigation, and the ⌘K hint teaches the shortcut.
7. **`Add New…` is a split button.** The primary action is one click; variants are one more. This is a Hick's-law compromise: default + disclosure.

**Numbers**

- Sidebar 220–240px; nav row 32px; 13px labels; 16px icons.
- Card grid: 2 columns at ≥1280px, 1 below; 16–20px gap; card padding 16–20px; radius 8–12px.
- Card title 13–14px medium; repo/meta 12px muted; commit 12px; timestamp 11–12px.
- Usage card: 16px padding; metric 18–20px semibold; label 11–12px muted.
- Popover: 200–240px wide; 8px radius; 4–6px item padding; 1px border + soft shadow.

**Failure modes**

- Dashboard as a wall of equal-weight KPI cards → no "so what".
- Billing mixed into daily work with no hierarchy → anxiety.
- Alert list with 10 items and no routing → paralysis.
- Card grid for uniform records → wasted space.
- Primary action hidden in an overflow menu.

---

## 8. Marketing heroes — the same discipline at display scale

**Observed patterns**

| Site | Structure | Type | CTA |
|---|---|---|---|
| Linear | Left-aligned H1, subtitle, one button; angled product screenshot below/right | 56–64px, tight tracking, 2 lines | Single white button |
| Shopify Editions | Centered eyebrow-less H1 in condensed display caps; subhead; small body; one doc link; glowing product frame | ~72px condensed | One ghost/outline link |
| WhatsApp Business | Left-aligned label + H1 + body; two CTAs (filled + outline); no image | ~48px, 1.15 line-height | Primary + secondary |
| Anchor | Split: text left, abstract illustration right; minimal nav | ~40px | One filled button |
| Dropbox | Split: colored heading left, body right; no image | ~40px | Text link / button |
| Frontify | Split: text left, product mockup right; floating nav pills | ~48px | One pill button |

**Why they work**

1. **One idea per hero.** Every example states a single proposition in the H1; the subhead adds mechanism, not a second proposition. This is *one-thing-per-screen* at marketing scale.
2. **One primary CTA.** Secondary actions are text links or outlines. Two equally weighted buttons split attention and reduce conversion.
3. **Left-aligned text wins for product screenshots; centered wins for pure brand statements.** Left alignment creates a natural reading path into the visual; centering works when there is no adjacent visual to connect to.
4. **The product is shown, not described.** Linear, Shopify, and Frontify place a real interface in the hero. This is *demonstration over claim* — it answers "what does it look like?" before "what does it do?"
5. **Generous negative space is the premium signal.** Sparse heroes with 40–50% empty space read as confidence; dense feature grids read as anxiety.
6. **Type does the heavy lifting.** Large scale, tight tracking, high contrast, short lines. No gradients on text, no drop shadows, no stock photography.
7. **Nav is minimal and de-emphasized** (6–7 items max; login + one primary button). The hero, not the nav, is the entry point.

**Numbers**

- H1: 48–72px; line-height 1.02–1.1; letter-spacing −0.02 to −0.04em; max 12–16 words.
- Subhead: 16–20px; line-height 1.5; max 60–70ch; muted.
- Hero vertical padding: 96–160px; content max-width 1100–1280px.
- CTA: 44–48px tall; 16–20px horizontal padding; 8px radius or full pill.
- Nav: 64–72px tall; 14px links; 24–32px gaps.

**Failure modes**

- Two competing CTAs.
- H1 that describes the category, not the outcome.
- Stock photography instead of product.
- Gradient text, glow, and 3D blobs substituting for hierarchy.
- Nav with 10 items and equal weight.

---

## 9. Linear onboarding — activation as product objects

**Observed flow (18 screens)**

1. **Welcome** — centered logo, H1 "Welcome to Linear", 2-line value prop, single primary `Get started`, 7-dot progress at bottom.
2. **Invite co-workers** — H2, one-line rationale ("Linear is meant to be used with your team"), email input, `Send Invite`, `Continue`, `I'll do this later`.
3. **"That was easy!"** — confirmation with a keyboard hint (`⌘K`), `Continue`.
4. **Create workspace** — logo/name/URL/region/size/role, full-width submit, contextual help ("This can not be changed later").
5. **Check your email** — explicit next step, the email address, `Enter code manually`, `Back to login`.
6. **Code entry** — single input, submit, back link.
7. **In-product checklist as issues** — `Welcome to Linear 🎉`, `Try 3 ways to navigate`, `Connect to Slack`, `Connect GitHub`, `Customize settings`, `Use Cycles`, `Use Projects`, `Invite teammates`, `Next steps` — all real issues assigned to the user in a Todo group.

**Why it works**

1. **One decision per screen.** Each step asks for exactly one thing. This is the form-design principle taken to flow level: never bundle invite + workspace + integrations.
2. **Progress is visible but not numeric.** Seven dots communicate "short" without the anxiety of "step 3 of 7" and the implied obligation to finish. (Dots also let the user bail without feeling like they failed.)
3. **Every step has an escape.** `I'll do this later`, `Back to login`, `Log out`. Coercion is the fastest way to lose a professional user.
4. **The "why" is one line, next to the ask.** "Linear is meant to be used with your team" justifies the invite without a paragraph.
5. **The aha moment is deferred to the product, not the tour.** The checklist is made of real issues in the real interface — the user learns the product's core object model (issue, project, cycle) by completing activation tasks. This is *learning by doing* and *transfer-appropriate processing*.
6. **The checklist uses the product's own UI.** No custom onboarding chrome, no coach marks. The user's first real screen is already populated with meaningful, completable work. This is the strongest possible empty-state strategy: replace emptiness with a guided first project.
7. **Keyboard shortcuts are taught at the moment of success** ("That was easy!" + ⌘K). Positive affect increases encoding (peak-end + emotional modulation of memory).
8. **Confirmation screens name the next step exactly.** "Check your email" + the address + a manual fallback. No ambiguity about what happens next.

**Numbers**

- Onboarding card: 320–400px wide; centered; 32–48px vertical rhythm.
- H1 28–32px; body 14px; primary button 40–44px tall, full-width in card.
- Progress dots: 6px, 8px gap; active dot 8px + accent.
- Checklist: 9 items max; each row 40–44px; one clear completion action per row.

**Failure modes**

- 5-step tour with tooltips over a disabled UI.
- Mandatory invite / mandatory integration.
- "Skip" hidden or shamed.
- Empty dashboard with a single "Create your first project" button and no guidance.
- Progress "1 of 7" with no way back.

---

## 10. The shared visual DNA (what to encode, not copy)

### Color
- **One accent**, used for primary action, selection, focus, and one semantic state. Everything else is neutral.
- Dark mode is **not inverted light mode**: canvas near-black (`#08090a`–`#0f1011`), surfaces +3–6% lightness, borders `rgba(255,255,255,0.06–0.10)`, text `#f7f8f8`, muted `#8a8f98`.
- Light mode: canvas `#fafafa`–`#fff`, borders `#eaeaea`–`#e5e5e5`, text `#0a0a0a`, muted `#666`–`#737373`.
- Semantic colors are desaturated and used as **dots, text, or 1px borders** — not full-row fills. A red row screams; a red dot informs.

### Typography
- UI base **13px** (web product), metadata **11–12px**, page title **20–24px**, marketing H1 **48–72px**.
- Weights: 400 body, 500 controls/labels, 600 titles. Avoid 700+ in UI; it flattens hierarchy by making everything loud.
- Line height: 1.4–1.6 for UI, 1.5–1.7 for prose, 1.05–1.15 for display.
- Tracking: 0 for UI; −0.01 to −0.03em for large display; +0.02–0.06em for small caps/labels.
- Numbers in tables: **tabular numerals**, right-aligned.
- Measure: 60–80ch for prose; never full-bleed paragraphs.

### Spacing
- 4px base; the working scale is 4 / 8 / 12 / 16 / 24 / 32 / 48 / 64.
- Density is a **mode**, not a fixed value: compact 28–32px rows, comfortable 36–40px, spacious 44–48px.
- Proximity ratio: gap inside a group ≤ 1/2 the gap between groups. If in-group gap is 12px, group gap should be ≥24px.

### Shape and elevation
- Radius: 4–6px controls, 8–12px cards/panels, full for pills/avatars.
- **Borders before shadows.** One soft shadow level for overlays (`0 8px 24px rgba(0,0,0,0.12)` light; `0 8px 24px rgba(0,0,0,0.5)` dark). Cards at rest: border only.
- Elevation communicates **interaction layer**, not importance. Don't stack shadows to imply hierarchy.

### Motion
- 120–160ms for micro-feedback (hover, press); 180–240ms for overlays; 240–320ms for page transitions.
- Ease-out for entrances, ease-in for exits, spring only for direct manipulation.
- Animate opacity + transform only; never animate layout properties in a list.
- Respect `prefers-reduced-motion`; replace movement with instant state change or a fade.

### Interaction
- Every interactive element has default / hover / focus-visible / active / disabled / loading states.
- Focus ring: 2px accent, 2px offset, visible on keyboard only (`:focus-visible`).
- Keyboard path for every mouse path. Shortcuts are hinted, not hidden.
- Optimistic updates for low-risk actions; undo for destructive ones; confirm only for irreversible, high-cost actions.

---

## 11. What these products refuse to do (the anti-pattern list)

1. **No decorative gradients on functional surfaces.** Gradients are reserved for brand/marketing, not buttons, cards, or headers.
2. **No more than one accent hue in the product UI.** Status colors are semantic, not decorative.
3. **No card-in-card-in-card nesting.** One surface level per logical region.
4. **No icon-only navigation without labels** (except universally understood back/close/search, and even then with `aria-label`).
5. **No placeholder-as-label.** Labels persist above the field.
6. **No full-row semantic color fills.** Use dots, text, or left borders.
7. **No modal for what can be inline.** Prefer inline edit, popover, or side panel.
8. **No hover-only information on touch.** Every hover affordance has a tap equivalent.
9. **No hidden filters.** Always show active filter count and a clear-all.
10. **No empty screen without a next action.** Empty state = explanation + primary action + secondary docs.
11. **No spinner for a skeleton-able layout.** Skeletons preserve structure and reduce perceived latency.
12. **No "Are you sure?" for reversible actions.** Use undo instead.
13. **No centered body text in app UI.** Center only for empty states and single-purpose onboarding.
14. **No 100% black text on 100% white in dark mode.** Use near-black/near-white with a tinted neutral.

---

## 12. Cross-reference map

| Observation | Governing principle | Research file |
|---|---|---|
| Sidebar groups, proximity, hairlines | Gestalt proximity / common region | 01 |
| One accent, semantic dots | Pre-attentive processing, signal detection | 01 |
| 13px UI, 11px metadata, tabular nums | Legibility, hierarchy via contrast | 01 |
| 32px rows, 4px grid | Density, rhythm, JND | 01, 02 |
| Hover-revealed actions | Progressive disclosure, noise reduction | 02, 03 |
| Bulk bar with count | Feedback, constraint, error prevention | 02, 05 |
| Group counts | Zeigarnik, goal gradient, closure | 05 |
| Three-pane detail | Context preservation, gulf of execution | 03, 05 |
| Inline property editing | Direct manipulation, reduced modes | 02, 05 |
| Command palette | Hick's law compression, recognition | 03 |
| Floating mobile tab bar | Fitts's law, thumb zone, safe area | 04, 06 |
| Onboarding as issues | Learning by doing, transfer, Zeigarnik | 04, 05 |
| Trial card transparency | Trust, loss aversion (ethical use) | 05 |
| Borders over shadows | Figure-ground, low noise | 01 |
| Single CTA heroes | Hick's law, attention | 01, 04 |

---

## 13. Citation list

- Mobbin screens (Linear web): [issue list](https://mobbin.com/screens/be6c4ee4-aa93-42b4-89b3-dcfc8386f022), [my issues](https://mobbin.com/screens/297b699f-68f4-4c12-904c-3409ea847104), [project overview](https://mobbin.com/screens/10d46768-7ef5-4140-9f5f-22a97a207759), [view editor](https://mobbin.com/screens/0ac97560-1aef-4907-a356-8c18c749437b), [backlog](https://mobbin.com/screens/018396ef-0b6d-4054-a32b-131af87b9a52)
- Mobbin screens (Linear detail): [issue detail](https://mobbin.com/screens/2e6c00de-40a7-455d-875f-0d8cb27c8270), [inline sub-issue](https://mobbin.com/screens/beb9d6b3-ec34-46d7-9332-320fcb32a338), [sub-issues](https://mobbin.com/screens/7e12afea-77c5-43b2-bbe4-89d107513b7e), [initiative activity](https://mobbin.com/screens/178f8c31-237e-4c24-a79a-3ed93b74df03)
- Mobbin screens (Linear settings): [preferences](https://mobbin.com/screens/abf277ec-d00a-4504-8cfa-54930315f0ab), [preferences general](https://mobbin.com/screens/d4e47b31-9152-40c7-a400-c6725e8de647), [theme picker](https://mobbin.com/screens/59e38375-a880-466b-8f29-b6e59358c61a), [dark preferences](https://mobbin.com/screens/066aacf7-d0bd-4e24-b9b1-e2297ed66c36), [initiatives](https://mobbin.com/screens/c968b3b2-82a5-4044-8e4a-0bec5683dec5)
- Mobbin screens (Linear search/AI): [search results](https://mobbin.com/screens/a2f96ae5-202c-4747-a959-d33d7e5c0f72), [AI composer](https://mobbin.com/screens/37054da5-16ca-474e-88a7-7d49e339d1bc), [AI examples](https://mobbin.com/screens/12fc9c16-9010-423f-9ea7-0b5a1567880e), [skills menu](https://mobbin.com/screens/91bb1f70-f2a9-4c6b-b153-522c8b6a8d62)
- Mobbin screens (Linear mobile): [my issues light](https://mobbin.com/screens/50ce5570-0d23-48b2-84c3-7b28a0e4414b), [project issues](https://mobbin.com/screens/3810be1f-d4fa-4938-ae09-d7a2651c0274), [dark](https://mobbin.com/screens/2b4047d8-3247-40db-8e3e-9e0d6b982f91), [active issues](https://mobbin.com/screens/30ebc468-06c8-46dd-9503-e197e89a1e5c)
- Mobbin screens (Vercel): [dashboard](https://mobbin.com/screens/a8d666ee-3303-4b28-9e1f-06b8dbd63cb6), [usage](https://mobbin.com/screens/8bd7da13-fd91-4197-b8c3-f49a21d026bc), [alerts](https://mobbin.com/screens/aa03d3e2-37e1-42e7-96d7-b847be86a427), [autocomplete](https://mobbin.com/screens/1950d5ad-a87a-43ed-96aa-2eacb59e2586), [card menu](https://mobbin.com/screens/e2a9b3a7-e0e6-485f-925a-2de04392aeb0)
- Mobbin flows (Linear onboarding): [flow 1](https://mobbin.com/flows/cbaf58a9-fd84-4afe-b214-e65b24484013), [flow 2](https://mobbin.com/flows/64ae582c-747c-4c77-8629-812abcbef186)
- Mobbin sections (heroes): [Shopify](https://mobbin.com/sites/sections/1a1c2145-71da-40a3-9e78-56b515a907e8), [Anchor](https://mobbin.com/sites/sections/c9310efe-b671-4cb9-8c59-0807ff33ab22), [Dropbox](https://mobbin.com/sites/sections/e66e5301-44e8-4051-a1ea-846732aaf35a), [WhatsApp](https://mobbin.com/sites/sections/76bca6f7-4d81-4187-a91a-733048ffc7b3), [Frontify](https://mobbin.com/sites/sections/67380933-75aa-40ed-b13c-617db6250c9c)
