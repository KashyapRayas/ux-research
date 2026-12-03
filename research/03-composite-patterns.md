# Layer 2 — Composite Patterns

Composites are where atoms become grammar. A button is a decision; a form is a conversation; a table is an argument about what matters. Failures here are rarely bad components — they are bad **models**: navigation that mirrors the org chart, forms ordered by database schema, dashboards that answer no question.

Each pattern defines job, psychology, numbers, variants, failure modes (human and LLM), and a diagnostic; the bar is dense product UI (Linear, Vercel, Stripe, GitHub, Notion).

**Job picks the pattern**; every composite must answer *where am I, what can I do, what happens if I act?*

---

## 1. Navigation Models & Wayfinding

### Job
Answer "where am I, where can I go, how do I get back" in 2s.

### Structure
Hierarchical when containment is real (tree + breadcrumbs). Hub-and-spoke for unrelated tools; flat under seven peers. Matrix (project × status) is saved views over one list, never a menu. Every model needs global + local regions, a "you are here" marker, and deep links and Back restoring object, view, tab, filter, and sort.

### Psychology
Users follow **information scent**, not click count. NN/g finds the three-click rule false: label quality predicts success, depth does not [1][2]. **Cognitive maps** explain why stable placement beats reorganization. **Jakob's Law** says match conventions first.

### Numbers
5–7 top-level destinations; ≤3 visible sidebar levels; labels of 1–3 concrete nouns. Active state differs by shape and weight, not hue alone. Two nav bands maximum; nav survives 1024px without horizontal scroll.

### Variants
Tree + breadcrumbs (Linear, Notion); hub grid for 6–12 tools; flat top bar for consumer; saved views for matrix access; broad catalogues use a mega-menu — 960–1200px panel, 3–5 grouped columns, 6–10 links each, opening on click or 300–500ms hover intent.

### Failure Modes
**Human:** org-chart nav, clever labels, duplicate destinations, decorative breadcrumbs.
**LLM:** five levels for simple CRUD, "Home" catch-alls, duplicate sidebar and top bar, cites the three-click rule as law, forgets URL state.

### Diagnostic
First-click test below ~80% means broken scent. Deep-link a nested object and reload — if the view is lost, it is not addressable.

---

## 2. Global Chrome: Top Bar, Sidebar & Rail

### Job
Hold identity, global reach, and stable local navigation at the screen edge.

### Structure
One 48–56px top bar: workspace left, search center, help/notifications/avatar right, border-bottom, sticky. A 240–280px sidebar with 11px group labels and 28–36px items. A 48–64px icon rail with tooltips when collapsed.

### Psychology
**Spatial constancy** builds a cognitive map and eliminates search. **Fitts's Law** favors edges. **Gestalt proximity** groups, **serial position** makes first/last items memorable, and **primacy** puts identity top-left.

### Numbers
Top bar 48–56px (64 marketing, never 80+ in data UI). Sidebar 240–280px — Linear ships 244px [20]. Item 28–32 dense / 36–40 comfortable; icon 16px; indent 12–16px per level, max 3; 8px item gap, 24–32px group gap.

### Variants
Marketing header (taller, CTA); app header (workspace switcher, search); docs header (version + search); checkout/auth with no global nav. Sidebar as tree, flat sections, icon rail, or hover-expand.

### Failure Modes
**Human:** three chrome bands (bar + tabs + crumbs), 90px header, settings in a scrolling footer, color-only active state, 320px sidebar.
**LLM:** sidebar and top nav duplicating destinations, 14px labels everywhere, create action in the footer, no collapsed tooltips.

### Diagnostic
Cover content: in three seconds, name product, section, account? At 1280 and 1024px, is every destination reachable without horizontal scroll?

---

## 3. Tabs, Breadcrumbs & In-Page Anchors

### Job
Tabs switch peer views of one object; breadcrumbs show the path up; anchors jump within a document.

### Structure
Tabs under the page title: 36–40px, underline/pill active, URL-addressable, never sequential steps. Breadcrumbs above it: 12–13px, current page plain text. Anchors as a sticky sub-nav or right-rail TOC with scroll-spy.

### Psychology
Tabs exploit **common region** and position, making switching lateral rather than a journey. Breadcrumbs support **upward navigation** after deep-link entry, when there is no history to go "back" to [3]. Anchors exploit **spatial memory**, reducing **extraneous load**.

### Numbers
5–7 tabs max, overflow to "More"; labels 13–14px. 3–5 crumbs, truncating the middle but never the current page. Anchor offset 80–96px for sticky headers; scroll-spy at ~20% intersection.

### Variants
Tabs for peer views; segmented control for 2–4 exclusive filters (not nav); breadcrumbs for 3+ levels; anchors for docs, long settings, legal pages.

### Failure Modes
**Human:** tabs for a linear flow, crumbs repeating the sidebar, reload-on-tab losing state, nine tabs, anchors hidden under the header.
**LLM:** tabs as wizard steps, crumbs on a two-level app, non-addressable tabs, one tab per column, missing `aria-selected` and arrow keys.

### Diagnostic
Deep-link the third tab and reload — does it restore? Switch tabs, press Back — did it move one tab or leave the page?

---

## 4. Command Palette & Keyboard-First Systems

### Job
Collapse navigation depth and action discovery into one field for users who know, or half-know, what they want.

### Structure
A centered 640px dialog ~12vh down with a 44px input and grouped results — Recent, Navigate, Actions, Settings, People. Rows show icon, label, context, shortcut; footer shows ↑↓/↵/Esc. Fuzzy matching, synonyms, typo tolerance. One global shortcut registry: 10–20 core bindings, single keys outside inputs, ⌘/Ctrl globally, hints in menus and palette rows, "?" cheat sheet; never override browser or AT keys.

### Psychology
Converts **recall into cued recall**: a word, not a menu path. Supports **automaticity** for experts and stays discoverable via a visible trigger and hints. **Progressive disclosure** keeps shortcuts invisible until relevant. **Recents** exploit availability; **Hick's Law** is contained by the query; **Fitts's Law** is bypassed by keyboard.

### Numbers
640px wide, max-height 360–450px, 12vh top offset [28]. Input 44px, rows 36–44px, 8–12 results with ≤5 per group. Open <100ms; local query <30ms; network debounce 100–200ms.

### Variants
Quick switcher (objects); nav + actions (Linear); command-only (VS Code); AI mode; contextual palette scoped to the object. Keyboard variants: single-key + palette, VS Code chords/scopes, configurable keymaps.

### Failure Modes
**Human:** palette as sole nav, no recents, 200 unranked items, destructive commands unconfirmed, prefix-only matching.
**LLM:** no arrow/Enter or `role="dialog"`, no focus trap/restore, equal rank, uses the palette to paper over bad IA, hides the trigger, no shortcut hints or cheat sheet.

### Diagnostic
Mouse unplugged: reach a setting three levels deep in <10s? Esc — focus returns? Misspelling — does the right command surface?

---

## 5. Form Layout & Labeling

### Job
Collect accurate data with the fewest decisions and lowest error rate.

### Structure
Single column: label above, help text below, control, inline error slot. `fieldset`/`legend` for shared meaning. Two columns only for pairs read as one unit (city/state/ZIP, card/expiry/CVC). One primary action.

### Psychology
**Reading gravity** — one vertical path — reduces saccades and skipped fields. **Proximity** binds label to field; labels above survive autofill, zoom, and mobile keyboards, which is why Baymard favors them [11]. Multi-column breaks **tab order** and causes wrong label-to-input association [12].

### Numbers
Column 600–700px with a ~640px cap [29]; 16px mobile input; label 13–14px; label–field 6–8px; field–field 16–24px; section–section 32–48px; control 40–48px; 50–75ch.

### Variants
Settings (sectioned, 640–720px); checkout (single column + 320–380px summary); auth (360–400px, SSO first); inline edit (Enter saves, Esc cancels).

### Failure Modes
**Human:** placeholder-as-label, three-column "compact," left labels beside short fields, asterisks without a legend, 1200px fields, "Submit."
**LLM:** multi-column because it looks designed, floating labels everywhere, full-width desktop fields, fields "for completeness," "Submit."

### Diagnostic
At 200% zoom with autofill, can you still match labels to fields? More than one horizontal eye-direction change per screen is suspect.

---

## 6. Validation, Errors & Required Logic

### Job
Prevent invalid input where possible; on failure, enable recovery without blame or lost work.

### Structure
Format validates on **blur**, required fields on **submit**. An error is a red border plus icon plus specific message below — one signal set, not three. Long forms get a top summary with anchors; focus the first invalid field; preserve all input.

### Psychology
**Forgiveness** and **feedback** are core heuristics. Keystroke validation punishes an unfinished thought and flags valid-in-progress values, so NN/g recommends waiting until the user has finished the field [7]. **Loss aversion** makes cleared input feel like theft; generic errors produce **learned helplessness**.

### Numbers
Blur for format, submit for presence; re-validate on input only after the first error. Message 12–13px, 4–8px below, specific ("Use at least 8 characters"). Summary ≤5 linked errors; async checks debounce 400–600ms; contrast ≥4.5:1.

### Variants
Async availability (username, slug); password strength with requirements pre-typing; soft warning vs hard block; server errors mapped to fields with a form-level fallback.

### Failure Modes
**Human:** validating while typing, clearing fields, "Oops!", scroll-to-top without focus, everything red, inconsistent required markers, disabled submit with no reason.
**LLM:** keystroke validation because it is easy, cute over actionable copy, inconsistent markers, no summary, missing `aria-invalid`/`aria-describedby`.

### Diagnostic
Submit empty: is the first error visible, focused, specific, and all input preserved? Type one character — are you scolded before finishing?

---

## 7. Multi-Step Flows, Wizards & Save-and-Resume

### Job
Complete a long, order-dependent task without losing state or overloading working memory.

### Structure
3–6 labeled steps positioned ("2 of 4"), one topic each. Back/Next plus "Save and exit" beyond ~5 minutes. Review only if it adds a decision. Autosave a draft and offer resume.

### Psychology
**Chunking** lowers working-memory load; **goal gradient** makes visible progress increase effort; **Zeigarnik** makes unfinished flows memorable, so resume works; **endowed progress** (pre-completed step one) increases completion. "One thing per page" is right when each thing is a **decision**, not a field.

### Numbers
3–6 steps, labels 2–4 words, 5–9 fields per step (a one-field step is suspect). Autosave 500–1000ms, persisted server-side. Back never loses data; resume within 30 days; review only for irreversible or high-cost actions.

### Variants
Linear (setup, KYC), branching (eligibility, tax), hub-and-spoke (settings rail), single long form with anchors when <~15 fields and order-independent.

### Failure Modes
**Human:** nine steps for six fields, no save, Back wipes, unlabeled progress, review repeats everything, optional fields block Next.
**LLM:** wizard to seem thorough, progress without labels, no draft persistence, blocks forward on optional data, duplicate review step.

### Diagnostic
Close the tab mid-flow and reopen — resume at the exact step with exact data? If navigation chrome takes longer than the fields, collapse the steps.

---

## 8. Checkout & Signup

### Job
Checkout converts intent into a completed order with minimum friction and maximum trust; signup commits only what first value requires.

### Structure
Checkout: contact, shipping, payment, and review as collapsible sections on one page with a persistent summary; express wallets on top; guest checkout visible. Signup: email or SSO first, deferring name, company, and role until after the first meaningful action.

### Psychology
**Trust** is the currency: security cues, recognized payment marks, a visible summary. **Loss aversion** makes a lost cart feel like a loss. **Default effect** makes pre-selected shipping sticky; use it honestly. **Cognitive load** is the tax: Baymard benchmarks ~5.1 steps and ~11.3 fields, with complexity driving abandonment [15].

### Numbers
Target <3 steps and ≤11 fields. Summary 320–380px, sticky desktop, collapsible mobile. One primary CTA per stage. Guest checkout above account creation; SSO above email; password min 8; autocomplete tokens on every field; no fake countdowns.

### Variants
One-page vs accordion (accordion with many sections); wallet-first; B2B quote/PO; trial without card vs paid; progressive signup after first save/share.

### Failure Modes
**Human:** forced account, 20 fields, costs revealed last, duplicate review, disabled pay with no reason, requiring phone, confirm-email.
**LLM:** adds confirm-email/phone "for completeness," buries guest checkout, invents a four-step wizard, trust badges in the footer, account before price.

### Diagnostic
Count steps and fields; delete anything not required to fulfill the order. One-handed mobile: can you pay without reaching the top? Is price visible at every step?

---

## 9. Data Display: Tables, Cards & Charts

### Job
Compare many records across shared attributes, then sort, filter, select, and act without losing context; choose cards or charts when the content is heterogeneous or quantitative.

### Structure
Table toolbar: search, filter, view, density, primary action. Sortable header, optional checkbox column, sticky first column and header. Hover reveals secondary actions; primary stays visible. Footer: count, page size, pagination; bulk bar only on selection, stating scope ("3 selected"). Cards for heterogeneous objects; lists for homogeneous scanning; charts for trend, comparison, distribution, or correlation; KPI blocks for one value + delta + baseline + sparkline.

### Psychology
Tables win when records share attributes; cards when they do not. **Preattentive processing** lets alignment and one accent reveal outliers before reading. **Reading gravity** and common alignment make columns comparable; right-aligned tabular numerals align on the decimal. **Common region** binds a row. **Anchoring** makes a delta meaningless without a baseline; **change blindness** means silent refresh goes unnoticed.

### Numbers
Rows 24/32/40/48/64px — Carbon defaults to 40, with 32 dense and 48 comfortable [16]. Header matches. Cell padding 8–12px, 16px first/last. 5–7 visible columns. Checkbox 16px; row action 24px with 32–44px hit area. Cards 280–360px; 12-column grid, 16–24px gutters; 5–7 chart series max; sparkline 80–120 × 24–32px.

### Variants
Read-only report, editable grid, virtualized 10k+, responsive collapse to cards below 768px, grouped/matrix for categorical dimensions; stat card, list row, bar for categorical vs line for time, heatmap, small multiples.

### Failure Modes
**Human:** 12 equal columns, left-aligned numbers, every striping/border/hover signal at once, hover-only bulk actions, eight-slice pies, dual axes, six decimals, rainbow palettes.
**LLM:** equal widths, no sticky header, selection without scope, inline edit without validation/undo, hides columns on mobile, chart types by vibe, no units or baselines.

### Diagnostic
Squint — is the outlier or max visible? Sort — does the header travel? Select three, change page — is selection preserved and scoped? Remove chart labels — can you still answer "higher or lower than what?"

---

## 10. Search & Filtering

### Job
Search finds a known item, filter narrows an unknown set, sort orders for a decision — users must tell which they are doing.

### Structure
Search input with recent, entity, and completion suggestions. Results with a count, facets left (desktop) or in a sheet (mobile), active chips above, sort control, and no-results recovery. Filters apply without reload; URL encodes query, facets, sort, page.

### Psychology
**Information scent** governs which result or facet looks promising [2]. **Recognition over recall** means showing recents and available facet values rather than demanding typed syntax. **Forgiveness** means typo tolerance, stemming, synonyms. **Hick's Law** means showing 3–5 facets, not 20.

### Numbers
Debounce 200–300ms; 6–10 suggestions; 3–5 facets collapsed with counts. Search <100ms instant, <1s tolerable, beyond 1s needs a skeleton. Filters apply <300ms; chips individually removable plus "Clear all."

### Variants
Instant search, global palette, faceted catalogue, saved views (filter + sort + columns), query syntax for power users with a visual builder as primary.

### Failure Modes
**Human:** dead-end filters, invisible active filters, prefix-only matching, sort resetting on filter, facets hidden on mobile, search silently scoped to a folder.
**LLM:** conflates search/filter, 20 facets, no no-results state, no URL state, recency-only ranking, no synonyms/typos.

### Diagnostic
Search a misspelling — do you recover? Apply three filters — can you see and remove each? Zero results — a way out besides Back? Reload — query still applied?

---

## 11. Settings & Preferences

### Job
Change configuration with confidence: right scope, understood effect, no irreversible damage.

### Structure
Left rail of groups — Account, Workspace, Members, Billing, Integrations, Security — with a 640–720px content pane. Each row: label, one-line description, right-aligned control. Group by the user's mental model, not the schema. One save model per section. Danger zone last, separated, red, far from Save.

### Psychology
**Status quo bias** makes defaults powerful; keep them safe and reversible. **Loss aversion** makes destruction feel disproportionate, so require friction (type the name, confirm scope). **Reversibility** lowers exploration cost; **proximity** keeps danger away from Save; **recognition** requires explicit scope.

### Numbers
Rail 200–240px; content 640–720px; row 48–64px; section gap 32–48px. Instant-apply for independent reversible settings; explicit save for multi-field groups; sticky save bar beyond one viewport. Danger zone separated 48–64px + rule.

### Variants
Instant-apply (theme, density, notifications); per-section save (profile, billing); page-level save (integrations); account/workspace/billing as separate groups; admin vs member views.

### Failure Modes
**Human:** mixing instant and explicit save, danger next to Save, settings in the profile dropdown, no scope labels, one 40-field page, disabled Save with no reason.
**LLM:** one long page, Save next to a toggle, danger styled normally, no scope, invented settings, no permission gating.

### Diagnostic
"Does this affect me or everyone?" — if the page cannot answer, scope is unclear. Toggle, leave, return — did it stick? Find "delete workspace" — far from Save, confirmed by name?

---

## 12. Dashboards & Overviews

### Job
Answer "what is happening, what needs attention" in under ten seconds, then route to action.

### Structure
Top row: 3–5 KPIs with value, delta, comparison period, sparkline. Second: one primary trend. Third: breakdown table or secondary charts. Time range and filters top-right. Alert strip only when actionable. Every widget links to detail.

### Psychology
**Preattentive processing** and the **F-pattern** put the key metric top-left; **serial position** makes first/last cards memorable. **Anchoring** demands a comparison period — a number alone is not information. **Change blindness** requires refresh cues; **alert fatigue** means red is for action, not existence.

### Numbers
3–5 KPIs. Cards 280–360px; 12-column grid; 16–24px gutters. Default 30 days, with presets. Always show comparison. One accent, semantic status colors only. ≤7 charts first screen; refresh timestamp visible.

### Variants
Executive (few KPIs, strong hierarchy); operational (live, dense, alert-driven); analytical (filters, export); new-account (sample data, teaching). Mobile: one KPI per card.

### Failure Modes
**Human:** 20 KPIs, no comparison, vanity metrics, red/green only, silent auto-refresh, charts for variety, alerts for non-actionable events.
**LLM:** charts because "it's a dashboard," no framing question, random ranges, pies, no empty state, equal weight, invented metrics.

### Diagnostic
"What decision does this screen support?" — no decision, delete the widget. Cover the numbers — does layout still say what matters? Change the range — do all widgets update coherently?

---

## 13. Lists, Feeds & Pagination

### Job
Scan similar items and decide what to open — without losing place in a large set.

### Structure
Item: primary line, secondary metadata (time, status, owner), optional preview, trailing actions. Group by time/status with sticky headers. Primary action always visible; secondary on hover/focus. Unread as weight + dot, not three signals. Pagination for structured sets, Load more for exploratory, infinite only for casual browsing.

### Psychology
**Scanning** dominates; the first line carries scent. **Serial position** over-rewards the top; **proximity** binds metadata; **progressive disclosure** keeps secondary actions out of the scan path. Pagination supplies **landmarks** and spatial memory ("page 3"), while infinite scroll maximizes **flow** but destroys position and scope [9].

### Numbers
Rows 56–72px (one line + meta) or 72–96px (two-line); avatar 24–32px; title 14–15px, meta 12–13px muted; hover actions 24–28px with 32–44px hit areas. Page size 25/50/100, default 25–50; load more 20–50; restore scroll on Back; virtualize >100.

### Variants
Activity feed, inbox (unread-first, triage), card grid, compact list, kanban; cursor pagination for feeds, offset for tables, hybrid load-more for accessibility.

### Failure Modes
**Human:** hover-only actions (touch dead), six metadata lines, unread + bold + dot + badge, infinite scroll in admin tables, pagination dropping filters, Back losing position.
**LLM:** feed where a table belongs, hover-only, no empty/loading, no grouping, absolute timestamps, infinite by default, pagination without count.

### Diagnostic
Scan ten items for three seconds — can you name the two that need you? Open #47, press Back — at #47 with filters? Does the URL encode page, filter, sort?

---

## 14. Modals, Sheets, Drawers & Popovers

### Job
Modal forces a decision; drawer/peek shows detail without losing the list; popover gives transient context; sheet holds mobile actions or a compact form.

### Structure
Modal: scrim, centered panel, title, body, footer (one primary + cancel), close, focus trap, Escape, focus return. Drawer: 360–480px side panel, light/no scrim. Popover: anchored, 240–320px, outside-click/Escape dismiss. Sheet: bottom-anchored, drag handle, full-width mobile.

### Psychology
Modals narrow **attention** and impose **context-switch cost**, justified only when the decision precedes everything else. Drawers preserve **context** and support comparison, which is why Linear-style peeks work. **Zeigarnik** makes an unfinished task behind a modal tense; **Fitts's Law** requires a large close target; **reversibility** means confirms state the consequence.

### Numbers
Modal 400–480px confirmation, 560–640px short form, 720px complex; max-height 90vh; padding 24px; close 32–44px. Drawer 360–480px, peek ~40–50% viewport. Popover 240–320px. Motion 150–250ms; scrim 0.4–0.6.

### Variants
Blocking modal (destructive, auth); non-blocking dialog (quick edit); drawer (filters, detail, comments); bottom sheet (mobile actions); popover (help, picker); full-screen only mobile/immersive creation.

### Failure Modes
**Human:** modal for a long form, no Escape/back, nested modals, scroll bleed, "OK/Cancel" for delete, drawer without close, clipped popover.
**LLM:** modal for everything, missing `role="dialog"`/`aria-modal`/label, no focus trap/restore, drawer covering referenced content, confirm not naming the object.

### Diagnostic
Open, press Escape — closes and focus returns? Tab twenty times — focus stays inside? Scroll behind — does it move? Does the confirm name the object and consequence?

---

## 15. Onboarding & Activation

### Job
Move a new user to first value fast, teaching only the next step, and make the product feel like theirs.

### Structure
3–5 item checklist tied to real actions, one action each, visible progress, dismissible, first item pre-completed. Empty states teach in context with one primary action and optional sample data. Setup wizard only for required configuration. Tour only for spatial orientation, ≤3 steps, skippable.

### Psychology
**Time-to-value** is the only metric that matters. **Goal gradient** accelerates completion; **endowed progress** increases follow-through; **IKEA effect** means users value what they helped build, so editable sample data beats a demo. A tour teaches UI while the user is trying to do a job; a checklist teaches the job.

### Numbers
3–5 checklist items (never >7), first pre-completed. One primary action per empty state. Sample data <5s, labeled. Tour ≤3 steps, never blocking. Activation is a product action, not login or tour completion. Self-serve under ~5 minutes.

### Variants
Checklist (default self-serve), interactive empty state, sample workspace (fastest), setup wizard (required config), contextual tips — chosen by whether the blocker is knowledge, data, or configuration.

### Failure Modes
**Human:** seven-step first-login tour, vanity checklist, can't skip, empty state with no CTA, onboarding before value, "Welcome" modal teaching nothing.
**LLM:** a tour because onboarding "needs" one, eight-item checklist, blocking UI, no sample data, celebrates actions that do not predict retention.

### Diagnostic
New account — time the first meaningful artifact. Over five minutes without sample data, shorten. "Which step predicts retention?" — if none, it is decoration.

---

## 16. Notifications & Activity

### Job
Deliver the right event on the right channel at the right urgency without stealing attention.

### Structure
In-app inbox for durable history (read/unread, filters); toast for transient confirmation of the user's own action; email for async digests and records; push only for genuinely urgent events; badges only for actionable counts. Per-category/per-channel settings; batch below urgent.

### Psychology
**Interruption cost** and **attention residue** tax the interrupted task. **Habituation** means low-value alerts train users to ignore all alerts, so alert fatigue is learned. **Loss aversion** justifies urgent security/billing notices. **Batching** preserves information while dividing interruption cost; **status quo bias** means conservative defaults.

### Numbers
Three tiers: critical/immediate (security, payment, deadline), important/digest (assignments, mentions), low/in-app only. Toast 5s + ~1s per 120 words, pause on hover/focus, errors persist [27]. Batch 5–30 min; badge only for action; quiet hours; one-click unsubscribe.

### Variants
Activity feed (durable), notification center (unread-first, grouped), digest email, real-time push, mention vs assignment vs system — chosen by urgency and whether the user must act.

### Failure Modes
**Human:** everything a red badge, email + push + in-app for one event, no granular settings, read state not syncing, notifications for events the user cannot influence.
**LLM:** toast for every action, badges for passive events, no digest, no preference model, invented urgency tiers, push for a comment.

### Diagnostic
For each notification, "what should the user do?" — nothing means noise. Above five non-critical per day, batch. Toggle a category off — does it stop across channels?

---

## 17. Collaboration & Presence

### Job
Create shared awareness and accountability — who is here, who changed what, who needs to know — without turning the UI into a crowd.

### Structure
Presence avatars stacked at the top (3–5 + overflow); live cursors with name labels and distinct colors; comments anchored to the exact object or range, resolvable; @mentions that notify; activity log of durable changes; optimistic UI with explicit conflict states.

### Psychology
**Social presence** reduces isolation; **accountability** comes from observable authorship. **Bystander effect** means "someone should review" rarely works, so assign explicitly. **Optimistic UI** exploits **feedback immediacy** and the **Doherty threshold** (<~400ms feels instant), but false success erodes trust when rollback is silent.

### Numbers
Avatars 24–28px, stack 3–5 + "+N"; cursor label 11–12px; presence heartbeat 5–15s, stale after ~30s; typing indicator 300–1000ms; optimistic rollback <2s with retry; conflict shows both versions, never silent overwrite.

### Variants
Real-time co-editing (CRDT/OT), async comments/review, presence-only, activity log only — chosen by whether the job is co-authoring, reviewing, or monitoring.

### Failure Modes
**Human:** avatar soup, unnamed cursors, silent last-write-wins, unanchored comments, optimistic delete with no undo, mentions that do not notify.
**LLM:** presence in a single-player tool, no conflict handling, optimistic writes with no failure path, mentions without notification, identity-free cursors.

### Diagnostic
Two users edit one field — what happens? Is the loser told and able to recover text? Kill the network after an optimistic delete — truth and retry?

---

## 18. AI & Chat Interfaces

### Job
Let a user delegate, verify, and stay in control — especially when the model is uncertain, slow, or wrong.

### Structure
Prompt composer (multiline, attachments, model/mode) at the bottom; conversation with streaming and an always-available stop; inline citations; per-message copy, regenerate, edit prompt, feedback; human approval before consequential writes.

### Psychology
**Calibrated trust** is the goal, not maximum trust. **Automation bias** makes users over-accept confident output; **algorithm aversion** makes them abandon after one visible error. **Transparency** (sources, uncertainty) supports verification; **control** (stop, edit, regenerate, undo) preserves agency. Streaming masks latency; a spinner without progress amplifies it.

### Numbers
First token <1s perceived, 20–60 tokens/s; stop always visible; 1–3 inline numbered citations per material claim, linking to the exact source. Conversation 720–800px, 60–75ch; composer max-height 200–240px then scroll. Plan → approve → execute for multi-step agents.

### Variants
Chat-only, embedded copilot, agent with plan/approve, search-with-answer (RAG), inline generation (select → transform); high ambiguity favors chat, low favors inline or a form.

### Failure Modes
**Human:** no stop, no sources, confident wrong, no prompt edit, auto-applied changes, endless spinner, chatbot where a form/table is faster.
**LLM:** chatbot in every product, streaming without stop, vague/no citations, no empty state, no approval before writes, uncertainty as fact.

### Diagnostic
Ask something unanswerable — does it say so and offer a path, or hallucinate? Stop mid-stream — clean partial output? Trace one claim to its source in <5s?

---

## 19. Cross-Cutting: Density, States, Spacing & Motion

**States.** Distinguish first-use (teach + first action), cleared (completion or re-populate), no-results (echo query + recovery), and error (what failed, retry, fallback). Skeletons mirror final layout; delay spinners 300–500ms; empty states carry a 3–7 word headline, one sentence, and one action; partial data states coverage and timestamp ("Showing 200 of 1,240 — still syncing").

| Token | Dense product UI | Comfortable | Notes |
|---|---|---|---|
| Base unit | 4px | 8px | 4/8 grid |
| Control height | 28–32px | 36–44px | 44px min touch target |
| Body text | 13–14px | 15–16px | 16px min on mobile inputs |
| Line height | 1.4 | 1.5–1.6 | 1.6 for long copy |
| Line length | 60–75ch | 50–75ch | Never full-bleed |
| Page gutter | 24px | 32–48px | Content 1200–1440px |
| Card gap | 16px | 24px | 12-column grid |
| Micro motion | 120–180ms | 150–250ms | Ease-out in, ease-in out |
| Overlay motion | 180–250ms | 200–300ms | Respect reduced motion |
| Focus ring | 2px, 2px offset | — | Never remove |
| Contrast | 4.5:1 | 3:1 large/UI | Never color alone |

Consistent spacing exploits **Gestalt proximity**; density is a trust signal for experts and a barrier for novices. Motion should explain cause and effect, and above the **Doherty threshold** (~400ms) progress must be visible.

---

## 20. Decision Table

| Pattern | Use when | Avoid when |
|---|---|---|
| Hierarchical nav + breadcrumbs | Real containment, 3+ levels | Flat peer set; <~10 destinations |
| Hub-and-spoke | Unrelated tools share a home | Constant movement between spokes |
| Flat top bar | ≤7 peers, marketing/consumer | Deep hierarchy, many objects |
| Sidebar tree | Many persistent destinations, daily use | Single-object tool; narrow mobile |
| Tabs | Peer views of one object | Sequential steps; >7 views |
| Breadcrumbs | Deep hierarchy, deep-link entry | Two-level app; substitute for local nav |
| Mega-menu | 15–40+ catalogue links | <15 links; touch-primary |
| Command palette | Expert speed, many actions, deep nav | Sole navigation; novice-first |
| Single-column form | Almost always | Never, except tight pairs |
| Multi-step wizard | Order-dependent, >15 fields, resume | <10 fields; one field per step |
| One-page checkout | Standard commerce, ≤3 sections | Many shipping/payment permutations |
| Data table | Shared attributes, comparison, bulk | Heterogeneous items; mobile browse |
| Faceted search | Large catalogue, multi-attribute | <20 items; known-item lookup |
| Settings rail | >15 settings, multiple scopes | <6 settings; one preference |
| KPI dashboard | Recurring decision, 3–5 metrics | Exploratory analysis; no owner |
| Activity feed | Monitoring/triage of events | Structured comparison; audit trail |
| Pagination | Known-item, tables, SEO, return | Casual infinite browse |
| Infinite scroll | Social/entertainment browse | Admin tables, search, footers |
| Modal | Short, blocking decision | Long forms; reference-heavy work |
| Drawer / peek | Detail without losing list context | Content wider than ~480px |
| Popover | Transient context, small menu | Forms; content needing scroll |
| Checklist onboarding | Self-serve, multi-step activation | Required config; enterprise setup |
| In-app inbox | Durable history, async work | Real-time chat; urgent incidents |
| Push | Genuinely urgent | Anything batched; engagement bait |
| Chat AI | Ambiguous, open-ended delegation | Deterministic, high-stakes tasks |
| Inline AI | Low-ambiguity transform in context | Multi-turn exploration |

---

## 21. Cross-Composite Failure Patterns

1. **Chrome accumulation.** Bar + tabs + crumbs + filter bar + bulk bar: each is locally justified, together they eat the fold.
2. **Container mismatch.** Cards for tabular data, tables for heterogeneous objects, modals for pages, chat for forms.
3. **State amnesia.** Tabs, filters, sort, scroll, selection, and drafts that do not survive reload or Back.
4. **Hover-only capability.** Actions and metadata that exist only on hover, with no focus or touch parity.
5. **False immediacy:** optimistic UI with silent rollback, spinners without progress.
6. **Signal inflation.** Every state red, every event a badge, every action a toast. Reserve emphasis for what needs action.
7. **Onboarding before value.** Tours and setup before anything useful. Route to the aha moment first.
8. **The LLM default layer:** two-column forms, modals for everything, palettes without keyboard handling, chatbots where tables belong, invented numbers.

---

## 22. References

1. NN/g, "The 3-Click Rule for Navigation Is False." https://www.nngroup.com/articles/3-click-rule/
2. NN/g, "Information Scent." https://www.nngroup.com/articles/information-scent/
3. NN/g, "Breadcrumbs: 11 Design Guidelines." https://www.nngroup.com/articles/breadcrumbs/
4. NN/g, "Mega Menus Work Well." https://www.nngroup.com/articles/mega-menus-work-well/
5. NN/g, "Modal & Nonmodal Dialogs." https://www.nngroup.com/articles/modal-nonmodal-dialog/
6. NN/g, "Progressive Disclosure." https://www.nngroup.com/articles/progressive-disclosure/
7. NN/g, "10 Guidelines for Reporting Errors in Forms." https://www.nngroup.com/articles/errors-forms-design-guidelines/
8. NN/g, "Empty States in Complex Applications." https://www.nngroup.com/articles/empty-state-interface-design/
9. NN/g, "Infinite Scrolling: When to Use It." https://www.nngroup.com/articles/infinite-scrolling-tips
10. NN/g, "Dashboards and Preattentive Attributes." https://www.nngroup.com/articles/dashboards-preattentive/
11. Baymard, "Labels Above the Field." https://baymard.com/research-articles/mobile-form-usability-label-position
12. Baymard, "Avoid Multicolumn Layouts." https://baymard.com/research-articles/avoid-multi-column-forms
13. Baymard, "Required and Optional Fields." https://baymard.com/research-articles/required-optional-form-fields
14. Baymard, "Inline Form Validation." https://baymard.com/research-articles/inline-form-validation
15. Baymard, "Checkout UX." https://baymard.com/blog/checkout-flow-ux-optimization
16. IBM Carbon, "Data Table Specifications." https://carbondesignsystem.com/building-blocks/core/components/data-table/specifications
17. IBM Carbon, "Notifications." https://www.carbondesignsystem.com/building-blocks/core/patterns/notifications
18. Linear, "How We Redesigned the Linear UI." https://linear.app/now/how-we-redesigned-the-linear-ui
19. Linear, "A Calmer Interface." https://linear.app/now/behind-the-latest-design-refresh
20. Performance.dev, "How's Linear So Fast?" (244px). https://performance.dev/how-is-linear-so-fast-a-technical-breakdown
21. Laws of UX. https://lawsofux.com/
22. Google PAIR, "People + AI Guidebook." https://pair.withgoogle.com/guidebook/
23. Google PAIR, "Explainability + Trust." https://pair.withgoogle.com/chapter/explainability-trust/
24. Stripe, "Checkout Flow Design." https://stripe.com/resources/more/checkout-flow-design-strategies-that-can-help-boost-conversion-and-customer-retention
25. Stripe, "Streamlined Checkout." https://stripe.com/resources/more/streamlined-checkout-processes-how-to-boost-conversions-with-an-easier-checkout-flow
26. Atlassian, "Modal Dialog." https://atlassian.design/components/modal-dialog
27. Maersk, "Toast." https://designsystem.maersk.com/components/toast
28. Automattic, "Commands" (640px). https://github.com/Automattic/commands
29. VC Design Standards, "Form Layout." The source link no longer resolves (checked 2026-12-03); treat the ~640px cap as practitioner convention, not a measured threshold.
30. NN/g, "Menu-Design Checklist." https://www.nngroup.com/articles/menu-design
31. NN/g, "3 Common IA Mistakes." https://www.nngroup.com/articles/3-ia-mistakes/
32. Smashing, "Better Notifications UX." https://www.smashingmagazine.com/2025/07/design-guidelines-better-notifications-ux/
33. Smashing, "Modal vs. Separate Page." https://smashingmagazine.com/2026/03/modal-separate-page-ux-decision-tree
