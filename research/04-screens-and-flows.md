# Layer 3–4: Screens and Flows

Layer 1–2 governs perception and components. This layer governs **composition**: how one screen allocates attention, and how a sequence manages memory, trust, and momentum.

**A screen is an argument about priority.** It answers three questions in the first fixation, in order: *Where am I? What matters here? What do I do next?* If hierarchy answers brand before purpose, or navigation before task, it is misarguing.

**A flow is judged at its end and at its worst moment.** Peak–end means confirmation and error states carry disproportionate weight in memory ([NN/g](https://www.nngroup.com/articles/peak-end-rule/)). A checkout smooth for five steps and hostile at decline is remembered as hostile.

### The universal state model

| State | Question | Default treatment |
|---|---|---|
| Loading | Is it working? | Skeleton matching final geometry |
| Empty (first-use) | What belongs here? | Teach the space; one create/import action |
| Empty (no results) | Why is it empty? | Echo query; clear-filter or spelling fix |
| Partial | What is missing? | Render what exists; mark gaps inline |
| Error | What failed, is my work safe? | One cause, one action, preserved input |
| Success | Did it commit? | Specific confirmation, next step, undo |
| Permission/offline | Why can't I? | Name the boundary; request access or cached view |

Most screens are designed in success and shipped with six untranslated edge states.

**Coordinate system:** 8pt grid; 12–14px UI body, 20–24px page title, 28–36px record title, 44–64px marketing headline; 44×44pt / 48×48dp targets; forms 560–640px, reading 680–760px, dense app 1200–1440px, prose 60–75ch. Timing: 0.1s instant, 1s flow preserved, 10s attention limit ([NN/g](https://www.nngroup.com/articles/response-times-3-important-limits/)).

---

## Screen-structure quick reference

| Screen | Job on arrival | Skeleton and proportions | Primary action | Signature failure |
|---|---|---|---|---|
| Landing | "Is this for me?" | Nav 64 → hero 560–700 → proof → features → pricing → CTA → footer | Start trial | Clever copy, no proof |
| App shell | Orient and resume | Sidebar 240–260 → topbar 48–56 → content 1200–1440 | Resume last item | Chrome competes with content |
| List | Find and act on many | Header 64 → toolbar 48 → thead 36 → rows 40–44 → footer 56 | Create/open | Empty state says "No data" |
| Detail | Understand one record | Breadcrumb 32 → header 96–120 → tabs 40 → main 65% + side 35% | Advance status | Actions in overflow |
| Settings | Change safely | Nav 200–240 → content 640–720 → danger last | Save | Save scope ambiguous |
| Auth | Get in or back in | Card 380–440 → ≤3 fields → one method per screen | Continue | Recovery dead end |
| Onboarding | Reach first value | 3–5 steps → first artifact → checklist 3–5 | Create real thing | Tour before value |
| Checkout | Pay without surprises | Form 55–60% + summary 40–45%; 3–4 steps | Pay | Costs appear late |
| Dashboard | Assess state in <10s | 3–5 KPIs → chart 60% + list 40% | Drill into anomaly | 12 equal cards |
| Search | Find or confirm absence | Query bar → facets 200–240 → results 60–70% | Open result | No-results dead end |
| Error | Recover | Block ≤560 → one action → escape | Retry/home | "Something went wrong" |
| Paywall | Decide to pay | Context → value → 3 plans → FAQ | Upgrade | No close; fake urgency |
| Notifications | Triage change | Panel 360–400; rows 56–64; grouped by day | Open/mark read | Firehose |
| Editor | Create | Top 44–48 → canvas 720–840 → panels 280–320 | Type | Chrome > content |
| Mobile shell | Act one-handed | Status 47–59 → nav 44–56 → content → tab 49 + inset 34 | Bottom action | Primary top-right |

---

## Marketing / landing page

### Job

A skeptical visitor, one back-button from leaving, is answering: *Is this for me? Does it work? What does it cost? What next?* Low patience, low trust. Let them qualify fast, then take one step.

### Structure

Nav 64–72px: logo left, 4–6 links, sign-in text, one CTA. Hero in the first 560–700px: left-aligned headline 44–64px (≤10 words), subhead 18–20px (≤25 words, ≤60ch), two CTAs, and a real product artifact. Proof strip below: 5–7 logos or one hard metric. Then 3–4 features, objections (security, migration, integrations, price), pricing, final CTA, footer. The page is one argument: *promise → proof → mechanism → objection → price → action.*

### Psychology

The five-second test is the instrument: a stranger must name what it is, who it is for, and what to do next ([NN/g](https://www.nngroup.com/videos/5-second-usability-test/)). Scanning is F-shaped, so the first words of each line carry meaning ([NN/g](https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/)). Social proof matters most where claims are least verifiable, so logos sit near the hero and testimonials near price ([NN/g](https://www.nngroup.com/articles/social-proof-ux/)).

### Numbers

Users spend ~**57% of viewing time above the fold**, **74% in the first two screenfuls** ([NN/g](https://www.nngroup.com/articles/scrolling-and-attention/)). Target LCP <2.5s; 1s→3s load is associated with 32% higher bounce ([NN/g](https://www.nngroup.com/articles/homepage-design-principles/)). One primary CTA, repeated three times.

### States

Referrer-personalized hero; reduced motion; consent that never covers the hero; no-JS fallback; poster image on slow connections.

### Failure modes

Clever headline; carousel hiding the argument; features with no outcome; "Learn more" as primary CTA; popup before value; fake scarcity; dark hero that hides the product; mobile CTA below the fold.

### Diagnostic

After five seconds: what is this, who is it for, what next? Can you identify the product from a hero screenshot?

---

## App shell / authenticated home

### Job

The returning user arrives with a task in mind and low tolerance for re-orientation: *Where am I, what changed, how do I resume?* The shell is a map.

### Structure

Sidebar 240–260px (Linear uses 244): workspace switcher, 5–8 destinations, collections, footer with help/settings/avatar. Collapses to a 48–56px rail, state persisted. Topbar 48–56px: breadcrumb/title left; search, notifications, avatar right — one bar, not three. Content fluid but capped: tables 1200–1440, reading 680–760, forms 560–640; gutters 24–32. Page header 64–96px: title 20–24, metadata 12–13, actions right, tabs below.

Three layers: **map, status, task.**

### Psychology

Spatial constancy turns navigation from recall into recognition; an item that never moves becomes muscle memory. Common region makes the sidebar one object; one accent for the active item exploits Von Restorff. Fitts favours full-height nav targets ([NN/g](https://www.nngroup.com/articles/fitts-law/)); Hick caps primary nav ([Laws of UX](https://lawsofux.com/hicks-law/)). The command palette lets visible chrome stay small because every action is one keystroke away.

### Numbers

5–8 nav items; 240–260px sidebar; 48–56px topbar; 24–32px gutter; 1200–1440px cap. Active state visible without hover.

### States

Skeleton shell preserving geometry; no workspace; role-limited nav; offline banner; saved/saving/failed sync; session-expired interstitial.

### Failure modes

Double navigation — sidebar, tabs, and breadcrumbs all claiming location; twelve equal-weight items; no active state; content stretched to 2560px; three-row topbar; full reload per navigation.

### Diagnostic

Can a user point to their location in two seconds? Name their three most-used destinations? Does chrome recede behind content?

---

## List / index screen

### Job

The user scans a set to find, compare, select, or bulk-act. The screen must answer *how many, which ones, what can I do* at a glance.

### Structure

Header 64px: title + count, primary create, view controls. Toolbar 48px: search, filter chips, sort, table/board toggle. Table: sticky header 36–40px; checkbox 40px; name first; 3–5 metadata columns; rows 40–44px; hover reveals actions plus kebab. Bulk bar replaces the toolbar on selection, with count and Clear. Footer 56px: count, page size, pagination.

**Column vs card:** table when comparing ≥3 attributes and keyboard efficiency matters; cards when items are heterogeneous or visual.

### Psychology

Scanning is vertical and pre-attentive: status colour and avatar are read before text. Hick caps facets at 5–7. Serial position gives first and last rows disproportionate attention. Progressive disclosure moves depth to a side panel. Bulk actions demand selection visibility.

### Numbers

20–50 rows/page; 40–44px dense, 48px comfortable; 7 columns before scroll or detail; 5 filter chips before "More"; selection count always visible; page sizes 20/50/100.

### States

First-use empty; no-results (echo query + clear); filtered-empty; skeleton rows; partial metadata; error retry preserving filters; selection-empty; permission; offline cache.

### Failure modes

"No data"; filters reset on back; bulk actions with no affordance; pagination returns to top; cards for comparable records; row click and checkbox competing.

### Diagnostic

Can the user answer how many, which ones, what changed without opening a row? Are filters shareable by URL? Does the empty state name its cause?

---

## Detail / record screen

### Job

The user has chosen one object and needs to understand it, verify its state, and act — often anxiously before something destructive. Answer *what is this, what state, who owns it, what happened, what can I do*, in that order.

### Structure

Breadcrumb 32px. Header 96–120px: title 24–32 inline-editable; metadata 12–13; primary action right; secondary in overflow. Tabs 40px only for ≥3 parallel views; cap at five. Body: main 60–70%, side 30–40% (320–360px, sticky). Activity at bottom or its own tab. Destructive actions separated, last, text-danger until confirmation.

### Psychology

Primacy puts title and status at the top of the scan; a title below the fold means the page has no subject. Serial position matters for tabs: default first, least-used last. Zeigarnik makes "Blocked" or "Awaiting review" the most memorable element.

### Numbers

Title 24–32px; side 320–360px; ≤5 tabs; 20–50 activity items; autosave 500–800ms; conflict check within 2s of focus.

### States

Skeleton with header geometry; not-found; permission; tombstone with restore; "edited by Sam 2m ago"; saving/saved/failed; read-only; preserved comment draft.

### Failure modes

Title buried under metadata; primary action in overflow; delete beside save; no dirty state; tabs hiding the deciding information; no back path but the browser.

### Diagnostic

Can a stranger state what this is, its status, owner, and next action in five seconds? Is destruction proportional to blast radius and reversible?

---

## Settings / account screen

### Job

A rare, deliberate visit with one fact to change. Risk-averse: mistakes are costly, success is invisible. Make *find it, understand scope, change it, know it saved* trivial.

### Structure

Two levels, never three: secondary nav 200–240px grouped Personal (Profile, Notifications, Security) and Workspace (General, Members, Billing, Integrations), Danger last. Content 640–720px: section title, one line of consequence, fields; labels above, single column. Auto-save for single toggles with inline "Saved"; sticky bar for multi-field and irreversible changes, naming scope. Danger zone after a rule, with typed confirmation.

### Psychology

Status quo bias means defaults are the real product; the default must be safe. Loss aversion makes destructive items feel larger; separate them physically. Recognition over recall: show the current value. A flat list of thirty is an architecture failure.

### Numbers

Two levels; ≤7 items per group; labels above or a 160–200px column; inputs 320–400px; 64px sticky save bar; ≥48px separation before danger.

### States

Loading; role read-only; saving; saved; validation; pending email verification; SSO-locked fields; typed-confirm modal; success toast with undo.

### Failure modes

Flat thirty-item list; save scope unclear; no save confirmation; delete next to profile; policy-locked fields shown editable; a modal for every toggle.

### Diagnostic

Find "change billing email" in 15 seconds? Is save scope unambiguous? Is destruction physically separated?

---

## Auth: sign in, sign up, SSO, magic link, reset, MFA

### Job

Get in — or back in after failure. Impatient on the happy path, anxious on recovery. Minimize decisions; make recovery feel finite.

### Structure

Centered card 380–440px, one column, logo, H1 24–28, one line of context. SSO first when the domain implies it; email/password or magic link second; social after a divider. One method per screen: email → continue → password or link. Sign-up ≤3 fields, rules before typing, no confirm-password. MFA its own step with "Use a recovery code." Reset: request → neutral confirmation → token → new password → signed in.

### Psychology

Hick governs the first screen: each method adds decision time. Error specificity conflicts with enumeration: security requires uniform messages for invalid credentials and registration ([OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)). Be specific about *the fix*, generic about *account existence* ([OWASP WSTG](https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/03-Identity_Management_Testing/04-Testing_for_Account_Enumeration_and_Guessable_User_Account)).

### Numbers

Card 400px; fields 44–48px; first field <1s; signup ≤3 fields; magic link 15 min; OTP 6 digits; lockout after 5–10 attempts with a stated wait; 8–12 char minimum plus breach check.

### States

Idle; validating; invalid credentials; locked/rate-limited; unverified; SSO redirect; expired/reused link; MFA required/failed; success; offline.

### Failure modes

"Invalid email or password" with no next step; social login below the fold; rules revealed after submit; reset with no address echoed; MFA with no recovery; sign-in and sign-up indistinguishable.

### Diagnostic

Can a locked-out user recover without support? Does every error name the next action? Is the page helpful without confirming account existence?

---

## Onboarding

### Job

Not to learn the product — to *get one real thing done and see it was worth it*. Hopeful but fragile; commitment is low. Compress time-to-value; do not deliver a tour.

### Structure

3–5 steps: welcome (value prop + one CTA) → 2–3 personalization questions → workspace/import → first artifact. Skip always visible. Home checklist 3–5 items, dismissible, progress indicator, one item pre-completed. The first artifact is real, not a video.

### Psychology

Zeigarnik: an unfinished checklist pulls at attention; three items outperform ten ([NN/g](https://www.nngroup.com/videos/zeigarnik-effect/)). Goal-gradient accelerates near completion, so front-load easy wins and never let the bar sit at 10%. The IKEA effect makes users value what they built, so personalization is investment, not data collection.

### Numbers

≤5 steps; ≤90s to first value; checklist 3–5; one pre-completed. Vendor benchmarks put average B2B activation near 37.5% and report that 98% of users who never hit a value milestone churn within two weeks ([benchmark](https://www.digitalapplied.com/blog/customer-onboarding-time-to-value-2026-saas-metrics-framework); industry blog data, evidence grade C: directional, not a law). Activation is the smallest behaviour predicting month-3 retention ([Lenny's](https://www.lennysnewsletter.com/p/how-to-determine-your-activation)).

### States

Skipped; resumed; sample data; invited member (shorter path); import running/failed; partial setup; checklist complete.

### Failure modes

Tour before value; ten-step wizard collecting unused fields; mandatory company size; no skip; checklist blocked on an admin-only item; sample data polluting the workspace; ending on an empty dashboard.

### Diagnostic

When does the user first see their own work? Can they skip and still succeed? Is every checklist item tied to activation?

---

## Checkout / payment

### Job

The user has decided to buy and wants no surprises, loss, or embarrassment. High anxiety: money, privacy, time. Make the total predictable, the path short, failure recoverable.

### Structure

Desktop: form 55–60% left, sticky summary 40–45% right. Mobile: one column, summary collapsible, total always visible. 3–4 named steps: cart → contact/shipping → payment → review → confirmation. Express pay at top with "or pay with card" divider. Guest checkout the most prominent option, not a text link ([Baymard](https://baymard.com/research-articles/make-guest-checkout-prominent)). One column, labels above, autocomplete, card fields formatted like the card. Trust row by the pay button.

### Psychology

Loss aversion dominates: a cost appearing at step four feels like bait-and-switch, which is why 40% of non-browsing abandonment is attributed to extra costs ([Baymard](https://baymard.com/blog/cart-abandonment-rate)). Peak–end means confirmation must be specific, calm, complete: order number, delivery estimate, receipt, next step.

### Numbers

Abandonment **70.22%**; ideal **7–8 fields** (12–14 elements) versus average **14.88 fields / 23.48 elements**; 20–60% reduction usually possible; better design associated with **35.26%** conversion lift ([Baymard](https://baymard.com/blog/cart-abandonment-rate)). Other causes: 19% distrust of card data, 18% forced account, 17% length.

### States

Empty cart; calculating tax/shipping; invalid address; declined; 3-D Secure; processing (block double submit); success; partial fulfilment; offline; expired session with cart preserved.

### Failure modes

Costs at the last step; forced account; guest hidden as a link; expired card with no alternative; autocomplete choosing the wrong country; summary covering the pay button; keyboard hiding the CTA; decline clearing the form.

### Diagnostic

Is the total visible before payment? Can a guest buy in under eight fields? Does a decline preserve every value and name the fix?

---

## Dashboard / overview

### Job

Answer three questions in under ten seconds: *Is everything OK? What needs me? What changed?* Glanceability, not completeness.

### Structure

Header: title, time range, refresh timestamp, one action. KPI row 3–5 tiles: value 28–36px, label 12–13, delta vs previous period, sparkline. Primary chart 60–65% width, one question per chart, labeled axes. Secondary module 35–40%: short list of items needing attention, each linking to a record. 5–7 modules total.

### Psychology

Glanceability depends on pre-attentive attributes: position, length, and colour read before labels. Primacy puts the key KPI top-left; chunking caps the row at 3–5. Serial position makes first and last modules memorable, so "needs attention" leads.

### Numbers

3–5 KPIs; 5–7 modules; chart 240–320px; default 7 or 30 days with "vs previous period"; freshness timestamp; skeleton <1s; stale badge after 5 minutes.

### States

No data with a connect path; partial data (one source down); stale with last-updated; per-module loading; module error with retry, never whole-page; permission; empty range.

### Failure modes

Twelve equal cards; vanity metrics with no decision; no time context; chart junk; no drill-down; one failed query blanks everything; "real-time" on five-minute-old data.

### Diagnostic

Good/bad/unknown in five seconds? Does every number answer "versus what"? KPI to records in one click?

---

## Search results

### Job

Find a known item or confirm it does not exist. Goal-directed and impatient; one failed query is forgiven, three are not. Return a confident answer; make refinement cheap.

### Structure

Persistent query bar, query intact and editable. Result count and latency ("38 results in 0.2s"). Facets 200–240px (5–7) with counts; mobile filter chips plus sheet. Results 60–70%: highlighted title, snippet with match context, metadata, path. 10–20 per page, visible sort. Pagination or Load More — not infinite scroll ([NN/g](https://www.nngroup.com/articles/infinite-scrolling-tips/)).

### Psychology

Information scent decides whether a result looks worth opening: title, snippet, and path must predict the destination. Hick caps facets; one highlight colour is enough. No-results is a teaching moment: restate query, correct spelling, suggest broader terms ([NN/g](https://www.nngroup.com/articles/search-no-results-serp/); [Baymard](https://baymard.com/research-articles/no-results-page)).

### Numbers

10–20 results; 5–7 facets; <300ms perceived latency (skeleton after 300ms, spinner after 1s); top 3 above the fold; zero results must offer two recovery paths.

### States

Idle with recents; typing with suggestions; loading; results; zero; typo corrected; partial index; error retry; permission-filtered ("3 hidden").

### Failure modes

No query echo and no escape; facets without counts; filters that do not affect results; highlighting everything; recency ranking for a relevance task; query lost on back.

### Diagnostic

Do the first three results plausibly contain the answer? One-click typo recovery? Do facets show counts and reflect the query?

---

## Error pages: 404, 500, offline, permission denied

### Job

The user hit a wall and needs: *what happened, is my work safe, what now.* Frustration plus anxiety about lost effort. Restore control; do not be charming.

### Structure

Block ≤560px: status code quiet and small; H1 plain language 28–32; one sentence of cause; one primary recovery. 404 gets search + popular destinations. 500 gets retry + status page + support ID. 403 explains the boundary with Request access / Switch account. Offline shows cached content and retries on reconnect. Preserve drafts locally and say so.

### Psychology

Peak–end makes recovery the memory: a fast, specific recovery beats an uneventful success. Loss aversion means the first reassurance is about the user's work, not system status. Locus of control requires one clear action. Tone matches severity.

### Numbers

One primary action; render <1s; 3 retries with backoff; status link always available; copyable support ID.

### States

404; 403; 500; 503; offline; timeout; rate limit; maintenance.

### Failure modes

"Something went wrong" with no cause; humour during data loss; 404 with no search or home; 403 implying fault; form clears on failure; offline that looks like a crash.

### Diagnostic

Cause in plain language? Work demonstrably preserved? One obvious next action and one escape?

---

## Paywall / upgrade

### Job

The user hit a limit and must decide whether to pay. Guarded and price-sensitive; an ambush converts to resentment, not revenue. Make value concrete, price legible, exit as easy as entry.

### Structure

Trigger context first ("You've used 3 of 3 free projects"). Value tied to their usage, not a generic list. Three plans, middle recommended, annual/monthly toggle with saving in currency. Comparison ≤7 differentiating rows, rest collapsed. FAQ for billing, cancellation, data. Soft gate = inline card or panel; hard gate = modal with visible close.

### Psychology

Anchoring makes the top tier a reference, but a decoy is a dark pattern. Loss aversion should be honest: show what they keep, not what they lose. Free must remain legitimate and unstigmatized. Avoid confirmshaming, roach motels, fake countdowns, hidden cancellation ([NN/g](https://www.nngroup.com/articles/deceptive-patterns/)).

### Numbers

3 plans; 1 recommended; ≤7 comparison rows; 2 clicks trigger→payment; close always visible; cancellation ≤3 clicks from settings; trial reminder before charge.

### States

Trial active/ending/expired; limit reached; payment failed with grace; downgrade; regional pricing; seat proration; success with immediate unlock.

### Failure modes

No close; free tier hidden; countdown resetting on reload; "No thanks, I like losing money"; forty-row table; price after a sales form; cancellation by email.

### Diagnostic

Can the user state what they get, the cost, and what happens to their data in ten seconds? Is closing as easy as opening?

---

## Notifications center and activity feed

### Job

Separate *what changed* from *what needs me*. Interrupt-driven and easily overwhelmed. Triage: fast scan, clear unread, path to the object.

### Structure

Bell → panel 360–400px, or full page at volume. Tabs All / Unread / Mentions. Grouped by day, then object or thread; item = avatar, verb, object, timestamp, unread dot; row 56–64px. Mark all read at top, preferences at bottom. Record activity: chronological, filterable, composer on top.

### Psychology

The badge is external memory, converting prospective memory into a visible cue. Zeigarnik makes unread pull at attention — useful at three, harmful at three hundred. Habituation is the failure: a feed containing everything trains the user to ignore everything.

### Numbers

Panel 360–400px; 20–50 items; group by day; badge caps at 99+; digest default, not per-event email; real-time only for mentions and assignments.

### States

All caught up (positive empty); unread; loading; error retry; permission-filtered; new item arriving without moving the scroll anchor.

### Failure modes

Firehose with no grouping; badge never clears; read/unread ambiguous; destructive actions in the feed; duplicate email and push; no object link; only 24 hours, no archive.

### Diagnostic

Does the top item deserve an interrupt? Clear in one action? Is "changed" separable from "needs me"?

---

## Editor / canvas / workspace

### Job

Creating or changing content; the tool should disappear. Flow state — absorbed, protective of work, interruption-sensitive. Maximum canvas, minimum chrome, absolute save clarity.

### Structure

Top bar 44–48px: back, inline title, save state, share, overflow. Canvas full-bleed; text measure 60–75ch; documents 720–840px. Left pages/outline 240px, right properties 280–320px collapsible, floating toolbar at selection, status bar 28–32px. Focus mode hides everything but the canvas; ⌘K carries every hidden action.

### Psychology

Flow requires high signal-to-chrome and zero save ambiguity. Fitts puts formatting at the selection, not the screen top. Progressive disclosure moves properties on demand. Loss aversion makes "Saving… / Saved" the most important words on screen.

### Numbers

Top bar 44–48px; panels 280–320px; measure 60–75ch; autosave 500–1000ms; conflict check 2s; focus mode removes ≥80% of chrome; every action keyboard-reachable.

### States

Saved/saving/offline/failed; empty doc with one prompt; read-only; presence; comment mode; version history; conflict with restore; crash-recovered draft.

### Failure modes

Chrome larger than content; save ambiguity; five open inspectors; modal for every insert; no keyboard path; silent overwrite; toolbar over the text being edited.

### Diagnostic

Can the user write for 60 seconds without chrome competing? Is save state visible and truthful? Previous version in under 30 seconds?

---

## Mobile-specific: tab bar, sheets, thumb zones, safe areas, gestures

### Job

One-handed, interrupted, moving. Distracted and impatient; mis-taps are costly. Put the primary action in thumb reach and make back predictable.

### Structure

Status/safe area 47–59px → nav 44–56px → content → tab bar 49px + home indicator 34px. Tab bar 3–5 destinations ([Apple HIG](https://developer.apple.com/design/human-interface-guidelines/tab-bars); [Material 3](https://m3.material.io/components/navigation-bar/guidelines)), icon + label, one active, never actions. Sheets at ~50% and ~90%, drag-dismiss, scrim, safe-area padding; for filters and context, not primary navigation ([Material](https://m3.material.io/components/bottom-sheets)). Primary actions in the bottom third; destructive rare actions at top. Respect notch, home indicator, keyboard. Back restores scroll and tab state.

### Psychology

Thumb-zone economics: roughly **49% hold a phone one-handed**, ~**75% use a thumb-dominant grip** ([Smashing](https://www.smashingmagazine.com/2016/09/the-thumb-zone-designing-for-mobile-users/); [Hoober](https://www.uxmatters.com/mt/archives/2017/03/design-for-fingers-touch-and-people-part-1.php)). Fitts sets the floor at 44×44pt / 48×48dp. Every gesture needs an affordance and a fallback; back is a contract.

### Numbers

3–5 tabs; 44×44pt / 48×48dp; 16px margins; 49pt tab bar + 34pt inset; detents 50/90%; keyboard must not cover the focused field or CTA; title truncation ~30 chars.

### States

Offline; backgrounded/restored; permission prompts with pre-rationale; low power; Dynamic Type 200%; dark mode; rotation; call/SMS interruption.

### Failure modes

Six tabs; primary action top-right; tab bar vanishing on push; undismissable sheet; keyboard over submit; back jumping to the wrong tab; undiscoverable swipe; content under the notch.

### Diagnostic

Core task with one thumb, no grip shift? Back always expected, state restored? Primary action above the keyboard?

---

# Flows

A flow is a sequence of *commitments*. Each step asks for attention, data, money, or trust, and must return more than it takes.

## First run → activation

### Job

Reach the first moment of real value before initial motivation decays. Remove every step that does not cause that moment.

### Structure

Sign-up ≤3 fields → verify only if required → 2–3 personalization questions → workspace/import → first real artifact → aha → checklist/home. Budget: under 90 seconds self-serve; under 5 minutes with data import.

### Psychology

Motivation peaks at sign-up and decays; every non-essential step taxes a depreciating asset. Zeigarnik and goal-gradient pull through a short checklist. The IKEA effect overvalues the first artifact. Commitment makes the first success predict the second.

### Numbers

≤5 steps; ≤3 signup fields; ≤90s; checklist 3–5; ~37.5% average activation and ~98% two-week churn without value per vendor benchmarks ([benchmark](https://www.digitalapplied.com/blog/customer-onboarding-time-to-value-2026-saas-metrics-framework); evidence grade C).

### States

Skipped; resumed; invited teammate; import running/failed; partial profile; activated vs not.

### Failure modes

Verification wall before value; wizard longer than the task; personalization that changes nothing; empty home after onboarding; checklist of admin-only actions.

### Diagnostic

Median signup→activation time? Percentage reaching it? Which step has the biggest drop-off, and is it value-bearing?

---

## Core create / edit / delete loop

### Job

Make a change and see it stick. Make commitment feel instant, reversible, safe.

### Structure

Trigger → compose inline or in a panel (never a full page for small edits) → optimistic commit → inline/toast confirmation → undo 5–10s or version history. **Thresholds:** reversible + low blast → optimistic + undo. Reversible + shared → optimistic + scoped toast. Irreversible + low blast → confirm dialog. Irreversible + high blast → type/hold-to-confirm with impact summary.

### Psychology

0.1s makes manipulation feel causal; optimistic UI is its technical expression. Loss aversion makes undo more valuable than confirmation. Peak–end means the last state — saved, undone, restored — is the memory. Hick argues against four-button dialogs: one destructive action plus Cancel.

### Numbers

Optimistic render <100ms; undo 5–10s ([toast guidance](https://subux.pro/glossary/toast-notification)); autosave 500–1000ms; confirmation only above the blast threshold; 30-day restore where feasible.

### States

Pending; committed; failed with retry and preserved input; conflicted; undone; permanently deleted; restored.

### Failure modes

Spinner on every keystroke; confirm dialog for renaming; no undo for delete; toast gone before it is read; silent cascade; optimistic update never reconciled.

### Diagnostic

Does the change appear before the network? Can the last destructive action be undone? Is confirmation proportional to blast radius?

---

## Search → act

### Job

Act on a found target without losing place. Preserve context across query, selection, action, return.

### Structure

Intent → query with suggestions → refine → select → preview/open → act → return to the *same* results, scroll, and filters.

### Psychology

Information scent drives each step; a weak title breaks the chain. Recognition keeps query and filters visible. The return path is where flows fail: losing the result set forces reconstruction of the entire mental context.

### Numbers

<300ms perceived; 10–20 results; filters in URL; scroll restoration within one frame; back restores query, filters, page.

### States

No results; typo corrected; partial index; permission-filtered; result deleted between search and open (tombstone + back).

### Failure modes

Opening a result replaces the list; back returns to page 1 with filters cleared; action succeeds but the list does not reflect it; stale result opens a 404.

### Diagnostic

After acting, can the user return exactly? Does the list reflect the action? Is the query still in the box?

---

## Invite / collaboration

### Job

Bring another person to the right object with the right scope, without a security mistake. Make the invitation legible and the boundary obvious.

### Structure

Invite entry (email, link, domain) → role with a one-line capability summary → optional message → send → pending → acceptance → first shared object. Link sharing: scope (anyone/domain/people), permission (view/comment/edit), expiry.

### Psychology

Trust is the constraint: the inviter must know what the invitee will see. Recognition means showing capabilities, not just role names. Loss aversion makes "anyone with the link" feel dangerous unless scope is explicit. A personal message raises acceptance through reciprocity.

### Numbers

≤2 steps to send; ≤4 role names; one-line capability summary; pending invites with resend/revoke; 7–30 day link expiry; acceptance lands on the object.

### States

Pending; accepted; expired; revoked; wrong account; domain mismatch; seat limit; external guest restricted.

### Failure modes

Role names with no explanation; link silently grants edit; invite lands on a generic dashboard; no pending-invite list; seat limit discovered at acceptance.

### Diagnostic

Can the inviter state what the invitee can do? Is scope visible at send? Does acceptance land on the object?

---

## Upgrade

### Job

Decide whether a real limit is worth paying for. Make the decision easy and the transaction unsurprising.

### Structure

Trigger (limit or locked feature) → value tied to usage → plan comparison → billing period → payment → confirmation → immediate unlock. Sales-led: trigger → talk to sales → qualification → proposal.

### Psychology

Anchoring, loss aversion, and endowment apply, but honesty is the constraint: the limit must be recognizably real. Peak–end makes the unlock the memory — show the new capability working, not just a receipt. Friction proportional to commitment.

### Numbers

2 clicks trigger→payment; 3 plans; 1 recommended; ≤7 rows; unlock <1s after payment; proration shown before confirm; cancellation ≤3 clicks.

### States

Trial; limit reached; processing; 3-D Secure; failed with grace; downgrade at period end; seat change; regional pricing.

### Failure modes

Arbitrary, unexplained limit; plan grid needing a spreadsheet; payment succeeds but feature stays locked; silent trial conversion; downgrade loses data.

### Diagnostic

Does the trigger explain the limit in the user's terms? Can plans be compared without a second tab? Does the product unlock immediately?

---

## Support / help

### Job

Stuck; wants resolution, not a docs tour. Route to the fastest truthful answer, then to a human with context.

### Structure

Entry (widget, docs, error page) → search → article or inline answer → "Did this solve it?" → contact form prefilled with plan, browser, URL, error ID → response → resolution → follow-up.

### Psychology

The user arrives frustrated; validate the problem, don't sell. Recognition surfaces likely articles based on the current page. Peak–end makes the resolution message the memory. Friction in contacting support reads as avoidance.

### Numbers

≤3 suggested articles; response-time expectation stated; ≤4 contact fields, mostly prefilled; first response <24h for paid; "Was this helpful?" on every article.

### States

No articles; outdated article; submitted; waiting; resolved; reopened; outage banner.

### Failure modes

Chatbot that cannot escalate; contact hidden behind three menus; asking for known information; no ticket ID; docs search returning marketing pages.

### Diagnostic

Can a stuck user reach a human in under 60 seconds? Is context carried automatically? Does resolution confirm the fix?

---

## Recovery from error or payment failure

### Job

Something failed; the user needs to know whether money, data, or work is safe, and what to do. Diagnose, preserve, offer an alternate path.

### Structure

Failure → plain diagnosis → preserved state → primary retry → alternate method → confirmation → follow-up. Payments: dunning with grace period, not immediate lockout.

### Psychology

Loss aversion dominates: the first message is about what is *not* lost. Locus of control needs a specific action, not "try later." Peak–end makes recovery confirmation matter more than the original failure. Blame the system or the bank, never the user.

### Numbers

3 retries with exponential backoff; input preserved 24h; 3–7 day grace on failed renewal; alternate method within 2 clicks; support ID on every failure.

### States

Transient; declined; 3-D Secure abandoned; expired session; duplicate charge; partial fulfilment; recovered; escalated.

### Failure modes

"Payment failed" with no reason; form clears; immediate downgrade on first failure; no alternate method; retry double-charges; support requires re-explaining everything.

### Diagnostic

Does the first sentence say what is safe? Is the reason specific enough to act on? Is there a second path?

---

## Returning-user re-engagement

### Job

Decide whether to come back. Restore context and offer one next action; do not replay onboarding.

### Structure

Trigger (email, push, badge) → landing with restored context ("3 issues assigned to you") → one primary action → back into the core loop. Never restart onboarding; never a generic dashboard.

### Psychology

Recognition over recall: the user forgot the interface, not the goal. Zeigarnik makes unresolved items the strongest hook. Loss aversion works if truthful ("your draft is still here"). A tutorial replay says "beginner" and erodes trust.

### Numbers

One primary action; context restored <1s; digest capped daily/weekly; one-click unsubscribe; re-entry lands on the object, not home.

### States

Dormant 7 days; 30 days; trial expired; payment failed; team changed; object deleted; welcome-back variant.

### Failure modes

Generic "We miss you"; replayed onboarding; dead link to a deleted object; badge never clears; discount before the user remembers the value.

### Diagnostic

Does re-entry prove the product remembered the work? Exactly one next action? Would a user who forgot the UI feel competent in five seconds?

---

## Citations

- NN/g, *F-Shaped Pattern of Reading on the Web.* https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/
- NN/g, *Homepage Design: 5 Fundamental Principles.* https://www.nngroup.com/articles/homepage-design-principles/
- NN/g, *Scrolling and Attention.* https://www.nngroup.com/articles/scrolling-and-attention/
- NN/g, *5-Second Usability Test.* https://www.nngroup.com/videos/5-second-usability-test/
- NN/g, *Trustworthiness in Web Design.* https://www.nngroup.com/articles/trustworthy-design/
- NN/g, *Social Proof in the User Experience.* https://www.nngroup.com/articles/social-proof-ux/
- NN/g, *Response Times: The 3 Important Limits.* https://www.nngroup.com/articles/response-times-3-important-limits/
- NN/g, *3 Guidelines for Search Engine "No Results" Pages.* https://www.nngroup.com/articles/search-no-results-serp/
- NN/g, *Infinite Scrolling: When to Use It, When to Avoid It.* https://www.nngroup.com/articles/infinite-scrolling-tips/
- NN/g, *Fitts's Law and Its Applications in UX.* https://www.nngroup.com/articles/fitts-law/
- NN/g, *The Peak–End Rule.* https://www.nngroup.com/articles/peak-end-rule/
- NN/g, *Deceptive Patterns in UX.* https://www.nngroup.com/articles/deceptive-patterns/
- NN/g, *How to Use the Zeigarnik Effect in UX.* https://www.nngroup.com/videos/zeigarnik-effect/
- NN/g, *Designing Empty States in Complex Applications.* https://www.nngroup.com/articles/empty-state-interface-design/
- NN/g, *Progressive Disclosure.* https://www.nngroup.com/articles/progressive-disclosure/
- NN/g, *Error-Message Guidelines.* https://www.nngroup.com/articles/error-message-guidelines/
- Baymard, *Cart Abandonment Rate: 50 Statistics (2026).* https://baymard.com/blog/cart-abandonment-rate
- Baymard, *Checkout Optimization: Minimize Form Fields.* https://baymard.com/research-articles/checkout-flow-average-form-fields
- Baymard, *Make "Guest Checkout" the Most Prominent Option.* https://baymard.com/research-articles/make-guest-checkout-prominent
- Baymard, *Field Label UX: Labels Above the Field.* https://baymard.com/research-articles/mobile-form-usability-label-position
- Baymard, *Usability Testing of Inline Form Validation.* https://baymard.com/research-articles/inline-form-validation
- Baymard, *Search UX: "No Results" Pages.* https://baymard.com/research-articles/no-results-page
- Apple, *HIG: Tab Bars.* https://developer.apple.com/design/human-interface-guidelines/tab-bars
- Material Design 3, *Navigation bar.* https://m3.material.io/components/navigation-bar/guidelines
- Material Design 3, *Bottom sheets.* https://m3.material.io/components/bottom-sheets
- Laws of UX, *Hick's Law.* https://lawsofux.com/hicks-law/
- Smashing, *The Thumb Zone.* https://www.smashingmagazine.com/2016/09/the-thumb-zone-designing-for-mobile-users/
- Hoober, *Design for Fingers, Touch, and People.* https://www.uxmatters.com/mt/archives/2017/03/design-for-fingers-touch-and-people-part-1.php
- OWASP, *Authentication Cheat Sheet.* https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html
- OWASP WSTG, *Testing for Account Enumeration.* https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/03-Identity_Management_Testing/04-Testing_for_Account_Enumeration_and_Guessable_User_Account
- *Linear, an Opinionated Issue Tracker.* https://interfacelineage.com/linear-keyboard-first-multiplayer
- *Time to Value: 2026 SaaS Onboarding Metrics.* https://www.digitalapplied.com/blog/customer-onboarding-time-to-value-2026-saas-metrics-framework
- Lenny's Newsletter, *How to determine your activation metric.* https://www.lennysnewsletter.com/p/how-to-determine-your-activation
