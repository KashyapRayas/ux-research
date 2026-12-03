# First-Run Onboarding — GitHub → Preview Deploy

**Mode:** Generate · **Zoom:** Z5 (flow), with Z0–Z4 decisions specified · **Domain:** interaction, content, state, accessibility

---

## 1. Job & context

### The job

A developer has just signed up because they want one thing: **their repository, built and live at a URL they can paste into Slack.** They are not looking for a product tour. They are evaluating, they have done this in four other tools, and they will abandon at the first sign that the product is slower, pushier, or less competent than they are.

| | |
|---|---|
| **User** | Developer / tech lead. High domain expertise, zero product expertise. Arrives from a landing page, a docs page, or a CLI error message. Desktop-first (85% assumption); mobile use is real but secondary (checking a build, forwarding a link). |
| **Job to be done** | *Deploy my repo to a shareable preview URL and confirm the pipeline works.* |
| **Success looks like** | A live URL for their own commit, opened or copied, in under ~3 minutes including build. |
| **Frequency** | Once per workspace; then again for every new project. The flow must be efficient on the 20th run, not just the first. |
| **Stakes** | Reversible (a preview is disposable), but three real costs: **trust** (granting repo access), **a public artifact** (a URL exists), and **build minutes** (a metered resource). |
| **Emotional state** | Impatient, skeptical, mildly wary of the OAuth screen. Low commitment. Allergic to marketing voice. |

**Placeholders used throughout:** product **Harbor** (a deploy tool), workspace **acme**, user **Kash** (`@kash`).

### Constraints and assumptions

- **Platform:** responsive web app, pointer + keyboard first, touch supported. No native app.
- **Auth:** account is created by GitHub OAuth — there is no email/password path, and no separate "sign up."
- **GitHub integration:** a GitHub App install (not a broad OAuth scope), so repository access is selected by the user on GitHub's own surface.
- **Build:** server-side, asynchronous, 40 s–4 min typical. Cannot be compressed by interface work.
- **Design system:** dense professional dialect — one accent, borders before shadows, 4px grid, 13–14px UI type, dark and light themes following OS preference.
- **What this spec cannot verify:** real OAuth redirect behaviour, GitHub org policy enforcement, true build timings, and final contrast ratios before the palette is fixed. Those are labelled **Verify** where they matter.

### Structural decision that shapes everything else

**Onboarding is not a separate mode. It is the first run of the normal "New project" flow.**

There is no `first-run` code path, no throwaway wizard, no coach marks over a disabled app. The same four screens create project #1 and project #20. The only differences are copy volume (explainers on run 1, terse labels afterwards) and the success state on the project page. This is what makes the flow worth designing: it is the product's most repeated path, not a one-time costume.

---

## 2. Flow map

```
S0  Sign in with GitHub            (existing, out of scope — reused as-is)
     │
     ▼
S1  Connect                        "Deploy your first preview"
     │  └─[denied / cancelled]──▶ S1 error state ──▶ retry
     │  └─[already installed]────────────────────────┐
     ▼                                                │
   GitHub App install  (external, GitHub-hosted)      │
     │  └─[back without installing]──▶ S1 recovery    │
     ▼                                                ▼
S2  Repository  ◀─────────────────────────────────────┘
     │  ├─[org policy blocks app]──▶ row-level permission state
     │  ├─[app sees no repos]─────▶ empty state + "Manage access"
     │  └─[partial API failure]───▶ group-level retry, page still usable
     ▼
S3  Configure                      branch · name · framework (all defaulted)
     │  └─[back]──▶ S2 with search term and scroll preserved
     ▼
S4  Preview  (building)
     │  ├─[cancel]──▶ cancelled + retry (no modal)
     │  ├─[build failure]──▶ diagnosis + retry / settings / other branch
     │  ├─[infra failure]──▶ "not your repository" + retry + status
     │  └─[user leaves]──▶ build continues; project page shows status
     ▼
S5  Project page, first-run state   preview URL · deploy history · next steps
     │
     └─[dismiss success strip]──▶ normal project page (the shell is now stable)
```

**Branch points the design must own:** OAuth denied · app already installed · app installed with zero repos · org policy block · wrong GitHub account · no detectable framework · monorepo root missing · build failure · infra failure · cancel · timeout · offline · session expiry · user leaves mid-build · returning user who never finished S3.

---

## 3. Screen structure

### Shared frame (S1–S4)

```
┌──────────────────────────────────────────────────────────────────────┐
│ ▲ Harbor    ● Connect ── ○ Repository ── ○ Configure ── ○ Preview    │ 48px
│                                            Docs   ?   (KS)          │
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│                    content column, 640px, top 80                     │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```

- **Top bar 48px**, one border-bottom, no shadow. Left: mark + progress. Right: **Docs** (external link), **?** (opens troubleshooting docs, not chat), account menu (name, switch account, sign out).
- **Progress:** four 12px labels with 16px separators. Current = primary text + 6px accent dot; complete = muted + check glyph; future = muted at reduced contrast. **Status, not navigation** — no hover, no pointer, no click. The only back path is the explicit link on S3. Reason: a clickable stepper invites accidental abandonment mid-build.
- **No sidebar** in S1–S4. The shell appears on S5, where it contains exactly one object — the project just created — so its arrival is explained by content rather than decoration, and it happens on a route change (no within-page layout shift).
- **Content column 640px**, left-aligned within the column, not centred on the viewport. One alignment spine for the whole flow.

### S1 — Connect

```
Deploy your first preview                                    28 / 500
Connect GitHub, choose a repository, and get a shareable
URL. Usually under two minutes.                              14 / 1.6

┌──────────────────────────────────────────────────────────┐
│  [GH]   Connect GitHub                              40px │  ← only filled
└──────────────────────────────────────────────────────────┘

We read your code to build it. We never write to your
repositories.  ⌄ What we can access                          12 / muted

   ┌ expanded on request ─────────────────────────────────┐
   │ Read       Repository contents, package manifests,    │
   │            commit metadata                            │
   │ Write      Nothing                                    │
   │ Webhooks   Push events, so previews rebuild on commit │
   └───────────────────────────────────────────────────────┘

Trouble connecting?  See troubleshooting →                   12 / muted
```

- **One dominant element:** the OAuth button. Nothing competes — no feature list, no video, no social proof, no logo wall.
- **Trust copy is adjacent, not below the fold**, and the disclosure expands inline (no modal). Three concrete rows beat a paragraph, and naming *webhooks* pre-empts the "why does it need that?" objection.
- **Recovery is visible:** "Trouble connecting?" handles enterprise blocks, popup blockers, and wrong-account before they become support tickets.

### S2 — Repository

```
Choose a repository                                          24 / 500
We'll use its default branch. You can change it next.        14 / muted

[⌕  Search repositories                          ]  [All owners ▾]   40px
18 repositories · most recent first                          12 / muted

Recent
  🔒 acme/web-app          Next.js      2h ago              →
  🔒 acme/api              Node         3d ago              →
  📖 kash/scratch          —            1mo ago             →

All repositories
  🔒 acme/design-system    Storybook    2mo ago             →
  🔒 acme/legacy-monorepo  —            Blocked by acme     ⚠
  …
  [ Show all 214 ]
```

```
row: 44px · 16 lead icon · owner muted / name primary · 8 gap
     16 ← framework pill (20px, 11px label) · right: relative time · chevron
     hairline between rows, full-bleed hover (+1 surface), no card
```

- **Rows are links**, not buttons and not a selection model. Choosing a repo navigates to S3, which means middle-click, open-in-new-tab, browser Back, and deep links all work for free, and each row has exactly one job. Back from S3 returns to the same query, owner filter, and scroll position.
- **Two groups only:** *Recent* (up to 5, by pushed-at) then *All repositories* (first 15) with an explicit "Show all N." Resting tab order stays under ~20 stops; the full list is opt-in. Search replaces both groups with a flat ranked result set.
- **Framework pill is best-effort information, not a promise.** Low-confidence detection reads "Best guess" on S3, never "Detected."
- **The blocked row stays visible.** Hiding repos the app cannot see would make the list lie about the account. It shows a lock, the reason, and **Request access**.
- **Owner filter** matters for anyone in more than one org; it is a native select at ≤7 owners, searchable above that.

### S3 — Configure

```
← Choose a different repository

Review and deploy                                            24 / 500
Nothing here is required — we've filled it in.                14 / muted

Repository                                                   13 / muted
acme/web-app  [Private]                          Change →    14

Branch
[ main ▾ ]                                                   40px
a1b2c3d · Fix nav overflow · 2h ago                          12 / mono muted

Project name
[ web-app                                          ]         40px
Preview: web-app.preview.harbor.app                          12 / muted

Framework
Next.js   [Detected]                             Change →    14

⌄ Advanced — root directory, build command, output directory, Node version

┌───────────────────────────────┐
│  Deploy preview          40px │   ← only filled
└───────────────────────────────┘
Uses 1 build minute. You can cancel while it runs.           12 / muted
```

- **Stacked labels above values**, single column, 24px between fields — no left-label column, which is how label-to-field association breaks at zoom and with long repo names.
- **The step asks no required question in the common case.** It exists to make the deploy *predictable*, not to collect data: which branch, which URL, which framework. That is what prevents the most expensive failure (a confidently wrong build).
- **The branch row shows the commit it will build.** A branch name alone does not confirm you are deploying what you think you are.
- **The URL is computed live** as the name changes, so the public artifact is never a surprise.
- **Advanced is named for its contents**, not "Advanced" alone. Root directory is the fix for the single most common first-build failure, so it is one disclosure away — not buried in project settings.

### S4 — Preview (building)

```
Building your preview                                        24 / 500
acme/web-app · main · a1b2c3d                                        

◐  Install dependencies                                   0:24
   ✓ Queued            1s
   ✓ Clone repository  6s
   ● Install dependencies
   ○ Build
   ○ Upload
   ○ Assign preview URL

┌ Build log ──────────────────────────────────── View full ↗ ┐
│ 12:04:01  Installing dependencies…                          │
│ 12:04:02  added 412 packages in 18s                         │
│ 12:04:19  > next build                                      │
│ ▌                                                           │
└─────────────────────────────────────────────────────────────┘

You can leave this page — the build continues.                12 / muted
[Cancel build]                    ☐ Email me when it's ready
```

```
stage row: 28px · 16 icon · 13 label · right-aligned duration
log: 720×240 · code surface · mono 12/1.6 · 4.5:1 · max 12 lines
```

- **Progress is by stage, never a percentage.** A build has no honest denominator; a bar that jumps backwards is worse than a checklist that advances.
- **The log is evidence, not decoration.** It answers "is it actually doing something?" — the real anxiety during a 90-second wait.
- **Escapes are safe, not coercive.** Cancel is a ghost action (reversible: retry). Leaving is explicitly endorsed, because the build is server-side.
- **No fake urgency, no confetti, no countdown.**

### S4-fail — the state that decides the memory

```
⚠ Build failed at Install dependencies                       0:41
  The build couldn't find package.json in the repository root.
  If this is a monorepo, set a root directory.               14

  [Retry build]   [Change settings]   [View full log]   [Use another branch]

  ┌ last 8 lines, ending at the error ┐
```

- **Diagnosis before actions.** Stage, plain cause, and the likely fix in the user's own vocabulary.
- **Retry is primary**, because most failures are transient or a one-character config fix.
- **"Change settings" returns to S3 with every value intact.**
- **Infra failure reads differently:** "Our build runner stopped. Nothing is wrong with your repository." — blame the system, name what is safe, offer retry and a status link.

### S5 — Project page, first-run state

```
┌ 240 ─────────┬──────────────────────────────────────────────────────┐
│ acme      ⌄  │  acme / web-app                     Visit ↗    ⋯      │
│              │                                                      │
│ PROJECTS     │  ┌ Preview ready ──────────────────────── 2m ago ─┐  │
│ ● web-app    │  │ web-app.preview.harbor.app            [Copy]   │  │
│              │  │ [ Open preview ↗ ]                             │  │
│              │  │ main · a1b2c3d · built in 1m 12s               │  │
│              │  │ Auto-deploy is on for main.  Settings →        │  │
│              │  └────────────────────────────────────────────────┘  │
│              │                                                      │
│              │  Deployments                                    3    │
│              │  ● a1b2c3d   main   Ready   2m ago        Logs →    │
│              │                                                      │
│              │  Next steps                                    ✕    │
│              │  Add a custom domain →                               │
│              │  Set environment variables →                         │
│              │                                                      │
│ ⚙ Settings   │                                                      │
└──────────────┴──────────────────────────────────────────────────────┘
```

- **The reward is the product, populated — not a congratulations page.** A separate "You're all set!" screen would be a dead end that delays the URL by one click and teaches nothing.
- **The URL is the headline.** 16px mono, selectable, with a 32px copy control (44px hit area) that changes its own label to "Copied" for 2 s and announces politely.
- **Auto-deploy is stated in one line**, because the actual product value is the loop, not this one build. The first preview is the aha; the second push is the proof.
- **"Next steps" is two links, not a checklist.** A two-item checklist with progress is ceremony; these are optional destinations, not activation tasks. Dismissible, never re-shown.
- **Deploy history starts at one row**, so the page is not empty below the fold and the system's model (deploys are objects) is visible immediately.

---

## 4. Step-by-step behaviour & copy

### S1 — Connect

| | |
|---|---|
| **Enter** | Focus moves to the H1 on route entry; the screen is announced once. |
| **Click "Connect GitHub"** | Button enters loading (width locked, 14px spinner, `aria-busy`), then the browser leaves for GitHub. Nothing else on screen changes. |
| **Return, granted** | If the app is not installed → GitHub install screen. If installed → S2, repositories already loading. |
| **Return, denied/cancelled** | S1 with an inline alert above the button: **"GitHub access wasn't granted. Nothing was changed."** + Retry. No blame, no modal, no dead end. |
| **Already installed, returning user** | S1 is skipped entirely. |
| **Offline** | Button disabled with a visible reason: "You're offline. Reconnect to connect GitHub." |

**Copy rules:** second person, active, no "supercharge," no "seamless," no exclamation marks. The sub-line states the *shape* of the flow (three things, ~2 minutes) so the user can decide whether to start now.

### S2 — Repository

| | |
|---|---|
| **Enter** | Search field is focused and the repo fetch starts. The count line is a polite live region: "18 repositories." |
| **Typing** | 200ms debounce, server-side search. Result count updates politely; rows are not announced one by one. |
| **Enter in search** | Opens the first result (fast path for people who know what they want). |
| **Selecting a row** | Normal navigation to S3. No spinner, no intermediate state — the repo data is already in hand. |
| **Loading** | 8 skeleton rows at 44px with the exact row geometry (icon, name bar, meta bar). No spinner. |
| **No results** | Echoes the query, **Clear search**, and: "Only repositories you granted access to appear here. **Manage access** · Signed in as @kash — **switch account**." |
| **No repositories at all** | "Harbor can only see the repositories you selected during install." + **Manage repository access** + **Reinstall**. |
| **Partial failure** | The failing owner's group shows "Couldn't load repositories from acme-inc · **Retry**"; other groups still work. |
| **Org policy block** | Row is present but not navigable; lock icon, "Blocked by acme's policy," **Request access** (opens GitHub org settings in a new tab). |
| **Error** | "Couldn't load repositories. Check your connection and try again." + Retry + "Open GitHub." |

### S3 — Configure

| | |
|---|---|
| **Enter** | Values are prefilled from the repo. Deploy is enabled immediately — never a disabled primary waiting on untouched fields. |
| **Project name** | Derived from the repo name, slugified. Validated on blur: 1–44 chars, lowercase letters/digits/hyphens, starts with a letter, unique in workspace. Errors appear below the field, clear on the next keystroke, and preserve the input. |
| **Name taken** | "`web-app` is already used in acme. Try `web-app-2`." with **Use suggestion** — an action, not just a message. |
| **URL preview** | Updates as you type (300ms debounce) with a small checking / available / taken indicator next to it. |
| **Branch** | Native select under 7 branches, searchable list above. Changing it updates the commit line under the field. |
| **Framework** | Auto-detected. High confidence → "Detected"; low → "Best guess"; "Other" reveals build command and output directory in Advanced and focuses the first empty one. |
| **Deploy** | Button locks width, shows "Deploying…", `aria-busy`, prevents double submit, then routes to S4. |
| **Back** | Returns to S2 with query, filter, and scroll restored. Draft values are kept for 24 h. |
| **Session expiry on submit** | "Your session expired. Your settings are saved." → sign in → return to S3, values intact. |

### S4 — Building

| | |
|---|---|
| **Enter** | `role="status"` announces "Build started." Focus moves to the H1. Auto-scroll on the log begins at the latest line. |
| **Status changes** | Each stage transition is announced politely ("Installing dependencies"). The log is **not** a live region — announcing every line would be unusable. |
| **Scrolling up in the log** | Auto-scroll pauses; a "Jump to latest" pill appears. Returning to the bottom resumes it. |
| **Cancel** | Immediate (no confirmation): the stage list collapses to "Build cancelled," with **Retry**. A toast confirms; it is not the only channel. |
| **Build failure** | `role="alert"`, focus moves to the error heading, last 8 log lines shown, retry/settings/branch actions offered. |
| **Infra failure** | Distinct copy and a status-page link. Retry offered without implying the repo is at fault. |
| **>2 min** | "Taking longer than usual. **Check status**." |
| **>10 min** | "This build is still running." + Cancel + Contact support with the build ID prefilled. |
| **Leaving** | Allowed and stated. The project exists from the moment the build is queued, so returning to Projects shows its live status. |
| **Email opt-in** | Unchecked by default, label names the address: "Email me at kash@… when it's ready." No browser notification prompt. |

### S5 — Ready

| | |
|---|---|
| **Enter** | `role="status"` announces "Preview ready." Focus moves to the H1. The success strip is the first region. |
| **Copy** | Copies the absolute URL, label becomes "Copied," polite announcement, reverts after 2 s. Works without the Clipboard API (falls back to a selected text field). |
| **Open preview** | New tab, `rel="noopener"`. The original tab keeps the deploy context. |
| **Dismiss next steps** | Persists per project; never returns. |
| **Success strip** | Stays prominent for the session; collapses into the normal preview card after 24 h or on dismissal. |
| **Subsequent deploys** | Same page, normal state: the strip is replaced by the standard deploy list. |

---

## 5. Hierarchy & tokens

### Type

Two weights only: **400** and **500**. Titles earn rank from size, tracking, and contrast, not from a third weight.

| Role | Size / weight / leading | Tracking | Used for |
|---|---|---|---|
| Display | 28 / 500 / 1.2 | −0.02em | S1 H1 only |
| Page title | 24 / 500 / 1.25 | −0.01em | S2–S5 H1 |
| Body | 14 / 400 / 1.55 | 0 | Sub-lines, descriptions, errors |
| UI / label | 13 / 500 / 1.4 | 0 | Field labels, buttons, stage names, nav |
| Meta | 12 / 400 / 1.4 | 0 | Timestamps, counts, helper text, trust copy |
| Code | 12 / 400 mono / 1.6 | 0 | Repo paths, commits, URLs, logs |

- Maximum four sizes per view. S1 uses three.
- Measure capped at 640px → ~65–75 characters. No centred paragraphs; only the S1 block is left-aligned within a narrow column.
- Numerals: tabular in the log timestamps, durations, and build counts.

### Space

4 / 8 / 12 / 16 / 24 / 32 / 48 / 64. Nothing off-scale.

| Relationship | Value |
|---|---|
| Label → value | 6px |
| Value → helper/error | 6px |
| Field → field | 24px |
| Section → section | 40–48px |
| Row padding (horizontal) | 12px |
| Page gutter | 24px desktop · 16px mobile |
| Content top | 80px desktop · 40px mobile |
| In-group vs between-group | 12 vs 32 (≥1:2.5) |

### Color roles (roles, not hex)

| Role | Rule |
|---|---|
| Canvas | Near-white in light, near-black in dark. Never pure #FFF/#000. |
| Surface | One step above canvas. Used for the success strip and the log. |
| Code surface | One step below surface; distinct enough to read as "machine output." |
| Border | 1px. Where it bounds an interactive control it must reach 3:1; decorative hairlines may be quieter but never carry grouping alone. |
| Text primary | Maximum contrast, one per view. |
| Text secondary | ≥4.5:1. Used for sub-lines and values. |
| Text muted | ≥4.5:1 even at 12px. Metadata here is *essential* (repo names, commits), so the usual 3:1 shortcut is refused. |
| Accent | One hue. Primary button, links, focus ring, selected tint. Never status. |
| Success / danger / warning | Dots, icons, and text only — never a full-row or full-card fill. Always with a label. |

- **Grayscale test:** the primary button, the active stage, and the failure state must all survive desaturation.
- **Status is triple-encoded:** icon + label + color. "● Ready," "⚠ Failed," "◐ Building."
- Disabled text stays ≥3:1 and always comes with a visible reason.

### Shape, elevation, motion

| Token | Value |
|---|---|
| Radius | 6px controls · 10px surfaces · 999 pills. Child = parent − padding. |
| Elevation | None at rest (border only). One shadow for popovers, drawers, and the sticky action bar. |
| Motion — micro | 120ms, hover/press |
| Motion — overlay | 180ms in / 140ms out |
| Motion — step change | 240ms fade + 8px rise |
| Motion — log | None. Lines appear; nothing animates. |
| Reduced motion | Opacity only, ≤150ms, or instant. No large-area movement anywhere. |

### Density

Comfortable, not compact: this is a reading-and-deciding flow, not a triage table. 44px rows, 40px controls, 24px gutters. The build log is the one dense surface, and it is dense because code is dense.

---

## 6. States

**Entity inventory:** 5 screens · step indicator · repo row · group header · search · owner filter · branch select · name input · framework row · primary button · ghost button · copy button · stage row · log panel · status badge · success strip · next-steps list.

### Screen-level

| State | Trigger | What the user sees | Primary action |
|---|---|---|---|
| **Default** | Normal entry | As specified per screen | Connect / choose / deploy / open |
| **Loading** | Repo fetch, branch fetch | Skeletons matching row geometry; no spinner under 300ms | — |
| **Empty (first use)** | App sees no repos | Explanation of install scope + Manage access + Reinstall | Manage access |
| **Empty (no results)** | Search misses | Query echoed, Clear search, manage access, switch account | Clear search |
| **Partial** | One owner's API fails | That group shows a retry; other groups usable | Retry |
| **Permission denied** | Org blocks the app | Row visible, locked, reason named, Request access | Request access |
| **Error** | API/network failure | Cause in plain language + Retry + Open GitHub | Retry |
| **Offline** | Connection lost | Persistent banner, actions disabled with reason, nothing lost | Retry on reconnect |
| **Success** | Preview live | URL, commit, duration, auto-deploy line | Open preview |
| **Build failed** | Build error | Stage, cause, likely fix, 8 log lines, retry | Retry build |
| **Infra failed** | Runner error | "Nothing is wrong with your repository" + status link | Retry |
| **Cancelled** | User cancels | "Build cancelled" + retry, no blame | Retry |
| **Timeout** | >10 min | Still running, cancel, support with build ID | Contact support |
| **Session expired** | Auth lapse | "Your settings are saved" + sign in + return to step | Sign in |

### Component contracts (the ones that carry risk)

| Component | Default | Hover | Focus-visible | Active | Disabled | Loading | Error / other |
|---|---|---|---|---|---|---|---|
| **Repo row (link)** | 44px, hairline, chevron | +1 surface, full-bleed | 2px ring inset by 2px, not clipped | −1 step | Not used — blocked rows are non-links with a reason | — | Blocked: lock + reason + Request access |
| **Primary button** | Filled accent, 40px, 500 label | Accent darkened ≥10% L | 2px ring, 2px offset, 3:1 | Scale 0.99 / −1 step | Avoided; if unavoidable, reason visible | Width locked, spinner, `aria-busy`, no double submit | — |
| **Copy button** | Ghost 32px (44 hit), "Copy" | +1 surface | Ring | Pressed | — | — | Success: "Copied" for 2s + announcement |
| **Search** | 40px, icon, hidden label, placeholder | Border +1 | Border accent + ring | — | — | Inline spinner after 300ms | Error text below, input preserved |
| **Branch select** | 40px native, label above | Native | Ring | — | Only if repo has one branch: shows "main (only branch)" and stays enabled | — | Load failure: retry inline, name still editable |
| **Log panel** | Code surface, mono 12 | Scrollbar visible | Ring on the panel | — | — | Streaming tail | Failure lines in danger text + "error" token |
| **Stage row** | 28px, pending 40% muted | — | — | Active: spinner + elapsed | — | Spinner + elapsed | Failed: icon + stage name + danger text |

**Rules applied everywhere:** no hover-only affordance; no disabled primary as validation; no colour-only status; every async action acknowledges within 100ms; every error preserves input.

---

## 7. Responsive behaviour

| Width | Layout |
|---|---|
| **1440** | 640px column, 80px top offset, repo list 840px. Generous negative space — the flow should feel calm, not sparse. |
| **1024** | Same column; list fills available width minus 48px gutters. No sidebar anywhere in S1–S4, so nothing collapses. |
| **768** | Repo rows drop the framework pill; keep name, owner, time. S3 fields full width. Log 100% × 200px. |
| **320** | Column 100% − 32px. Step indicator becomes "3 of 4 · Configure" + a 4-segment 2px bar. Repo rows become two lines (name; owner · time) at 56px. Stage list keeps 28px rows. Log 160px, horizontally scrollable inside its own box (2-D content is exempt from reflow). Primary action moves to a sticky bottom bar, 48px tall, with `env(safe-area-inset-bottom)` padding. |
| **Touch / coarse pointer** | Every target ≥44×44. Row hover states become persistent selected/pressed feedback. Copy and "Jump to latest" get 44px hit areas. |
| **Keyboard / fine pointer** | 32–40px controls acceptable; focus ring always visible; full path with no mouse. |
| **Zoom 400%** | 640px column reflows to one column at 320 CSS px; nothing clips; only the log scrolls in two dimensions. |

**Mobile-specific:** the virtual keyboard must not cover the project-name field or the Deploy button (`interactive-widget=resizes-content`, scroll the field into view). Use `dvh`, not `vh`. No orientation lock.

---

## 8. Accessibility notes

**Semantics**
- One `h1` per screen; `main` landmark; the progress indicator is an ordered list with `aria-current="step"` and a text equivalent ("Step 3 of 4: Configure").
- Repo rows are real links to real URLs — no clickable divs, no `href="#"`. Blocked rows are not links and expose their reason as text, not a tooltip.
- Every input has a persistent, programmatically associated visible label. The one exception is repo search, which uses a visually hidden label plus a visible icon and placeholder — justified because the field is single-purpose and self-describing once typed. (Flagged as a deliberate deviation, not an oversight.)
- The log panel is a labelled region with `aria-live="off"`. Status changes are announced by a separate polite region that exists before messages arrive. Failures use `role="alert"`.
- `aria-busy` on the Deploy button and the repository list while fetching.

**Keyboard path**
Tab from skip link → top bar → search → rows (links, in DOM order) → show all → (S3) branch → name → framework change → deploy → (S4) cancel → email → (S5) copy → open preview.
- Search supports Enter-to-open-first-result.
- Escape closes the branch list and returns focus to the select.
- Stepper is not focusable; the only back path is the S3 "Choose a different repository" link, which is first in its content region.
- No keyboard trap. No positive tabindex. Route changes move focus to the new `h1` and update `document.title`.

**Focus**
- 2px ring, 2px offset, ≥3:1 against both adjacent colors; visible on every interactive element including inside the log panel.
- Row focus rings are inset so `overflow` never clips them.
- After cancel or failure, focus moves to the status heading, never to `body`.

**Contrast & perception**
- Body and metadata ≥4.5:1 at their rendered size (12px metadata included); UI boundaries, icons, and focus rings ≥3:1.
- Status is never colour-only. Error text carries an icon and the word "failed."
- Grayscale and 8px blur: one action per screen remains identifiable; the active stage remains identifiable by shape and position.
- Placeholder contrast meets text contrast.

**Motion & time**
- `prefers-reduced-motion`: step transitions become a ≤150ms fade; no rise; log never animates; "Jump to latest" is instant.
- No animation exceeds 5s; nothing flashes; no autoplay media anywhere in the flow.
- No time limit on any step. The build has no countdown.

**Announcements (exact)**
- "Build started." → "Installing dependencies." → "Build failed. Build failed at install dependencies." → "Preview ready." → "Link copied."

**Tests to run before ship**
1. Complete S1→S5 with the mouse unplugged; confirm focus is visible at every stop and no ring is clipped.
2. VoiceOver: confirm the step indicator, repo count, stage changes, failure alert, and copy confirmation are spoken once each — and that the log does not flood.
3. 320×256 at 400% zoom: no two-axis page scroll, Deploy reachable above the keyboard.
4. Forced-colors mode: rows, borders, focus rings, and status glyphs remain distinguishable.
5. Reduced motion on: nothing moves except a short fade.

---

## 9. Rationale (principle IDs)

| Decision | Principles | Why it works |
|---|---|---|
| No welcome screen, no tour, no checklist gate — S1 is the first action | `FLOW-01`, `FLOW-11`, `FLOW-02`, `COG-05` | Time-to-value is the only metric. A tour teaches UI while the user is trying to do a job; the connect button teaches the job. |
| Four labelled steps, not seven dots | `FLOW-05`, `COG-02`, `COG-12` | Progress must reflect reality. Four honest stages beat a decorative dot row; labels let the user predict the remaining work. |
| Stepper is status, not navigation | `FLOW-03`, `OVL-01`, `NAV-02` | One escape per step (the explicit back link) prevents accidental abandonment mid-build while still guaranteeing autonomy. |
| Rows are links that navigate | `BTN-09`, `NAV-12`, `A11Y-05`, `COG-03` | Native semantics give keyboard, middle-click, new-tab, and Back for free; the user's choice becomes addressable. |
| Recent (5) + All (15) + search, instead of 200 rows | `COG-04`, `SRCH-08`, `COG-01` | Recognition over recall, and a short tab order. Hick governs *distinctness and grouping*, not raw count. |
| Framework auto-detected; advanced config collapsed | `COG-06`, `COG-07`, `FORM-05`, `BEH-05` | The system absorbs complexity it can infer. Defaults are safe because they are visible and changeable, not hidden. |
| Review step that asks nothing in the common case | `FORM-09`, `COG-09`, `FLOW-07` | Deploy creates a public artifact. One predictable confirmation prevents the expensive failure (wrong branch / wrong repo) at the cost of one screen. |
| Stage list, never a build percentage | `FLOW-05`, `FBK-07`, `CRAFT-06` | False precision erodes trust faster than slow progress. Stages are honest, diagnosable, and map to the failure message. |
| Log is not a live region | `A11Y-11`, `COG-14` | Announcing every line is unusable; a separate polite status channel carries meaning without noise. |
| Failure names the stage, the cause, and the likely fix | `FBK-05`, `FBK-06`, `FLOW-10`, `SCR-06` | The worst moment is remembered most. Recovery is the product's competence demo. |
| Success is the project page, not a celebration screen | `FLOW-06`, `FLOW-10`, `FBK-04`, `SCR-02` | Peak–end needs a concrete artifact and a next action, not applause. The product is the reward. |
| "Auto-deploy is on for main" on the success screen | `COG-10`, `COG-13`, `BEH-12` | The real value is the loop. Naming it converts a one-off deploy into a mental model the user can rely on. |
| Two next-step links, no persistent checklist | `CRAFT-08`, `FBK-09`, `BEH-16` | A two-item checklist with a progress bar is ceremony, and unearned progress signals are a mild dark pattern. |
| Trust copy names read/write/webhooks specifically | `BEH-11`, `BEH-10`, `CRAFT-06` | Specific, verifiable claims reduce the only real gate in the flow. Vague reassurance reads as marketing. |
| Inline, non-modal OAuth denial and build failure | `OVL-01`, `FBK-05`, `FBK-08` | The page state *is* the error; a modal adds a dismissal cost to a recovery the user already wants to make. |
| Cancel is immediate, retryable | `FBK-08`, `BTN-07`, `FLOW-07` | Reversible + low blast → act, then offer undo/retry. Confirmation here would be friction without safety. |
| Leaving mid-build is explicitly allowed | `FLOW-04`, `FLOW-09`, `FBK-11` | The build is server-side; trapping the user in a waiting room is a lie about how the system works. |
| Email opt-in unchecked, address named | `SEL-06`, `BEH-09`, `BEH-16` | Notifications are consent, not a growth lever. Naming the address makes the consequence concrete. |
| One accent, borders before shadows, 44px rows | `COLOR-01`, `CRAFT-03`, `SPACE-01` | Signal scarcity is what makes the single primary action legible at a glance. |
| 640px column, 65–75ch measure | `TYPE-04`, `FORM-11`, `SPACE-07` | Every screen here is read before it is used. Reading width is a comprehension constraint, not a style. |
| Metadata at 4.5:1 rather than 3:1 | `A11Y-01`, `COLOR-04` | Repo names, timestamps, and commits are decision inputs; de-emphasis cannot become illegibility. |
| Same flow for project #1 and project #20 | `FLOW-08`, `CRAFT-01`, `SCR-02` | Designing only the first run produces a path that is abandoned after use. The 20th run is the real test. |

---

## 10. What I deliberately did not do

| Omission | Why | Revisit if |
|---|---|---|
| **No product tour, coach marks, or welcome modal** | A tour teaches chrome; the flow teaches the job. Tours also block the only thing the user came to do. | Never for this flow. Contextual tips belong inside the project, after value. |
| **No team invite in the first run** | It introduces a second person's dependency and a second trust gate before the user has seen anything work. Invite is a first-class action on the project page. | Activation data shows solo users churn before sharing, and invites lift retention. |
| **No plan selection, trial card, or payment method** | Price before value converts evaluation into resentment. The free allowance covers the first deploy. | Abuse or cost data forces a limit; if so, show it as a stated quota, never a countdown. |
| **No sample/demo repository as the default** | A demo proves the product works; the user's own repo proves it works *for them*. A sample also leaves junk in the workspace. | The user has zero repos — then offer "deploy a public example" as a secondary in the empty state, clearly labelled. |
| **No URL-only import (paste a public repo)** | It doubles the permission model, the auth surface, and the build matrix for a path the core audience does not need. | A meaningful share of sign-ups have no GitHub access at all (e.g., GitLab-first teams). |
| **No persistent onboarding checklist** | Only two meaningful actions remain after the first deploy. A checklist would manufacture progress rather than track it. | The product grows 3+ genuine post-deploy setup tasks with real completion state. |
| **No build percentage** | There is no honest denominator. A jumping bar destroys trust in every later progress indicator. | The build system exposes real, monotonic work units. |
| **No environment variables, custom domains, or monorepo config in the primary path** | They are not needed for a first preview and each one is a decision the user cannot yet make well. All three are one click away afterwards. | First-build failure data shows missing env vars are a top cause. |
| **No framework-selection wizard** | One detected value with a Change control is sufficient; a framework grid is a quiz, not a decision. | Detection accuracy falls below ~85% across common stacks. |
| **No confetti, celebration animation, or sound** | Delight in the critical path costs more than it gives, and a developer tool's credibility is calm, not cute. | Never in this flow; brand moments belong in marketing. |
| **No in-app chat or support widget during onboarding** | It competes with the primary action and signals that the flow expects to fail. Docs and a troubleshooting link are enough. | Support ticket volume from S1/S2 is high enough to justify a contextual help affordance. |
| **No theme toggle in the flow** | Theme is a preference, not a decision on the path to a preview. It follows the OS and lives in Settings. | Never for this flow. |
| **No multi-repo bulk import or monorepo multi-project detection** | Each requires a configuration model that does not exist yet; guessing produces wrong builds. | Post-activation, as a project-level feature. |
| **No "skip for now" on S1** | Without GitHub there is no product to preview. A skip link would lead to a dead end dressed as autonomy. | A non-GitHub source exists (upload, GitLab, local CLI). |

**Also not solved:** billing/quotas UI, org/team roles beyond the implicit owner, build caching strategy, preview authentication for private sites, custom domains, and CLI parity. These are downstream of a working first deploy and would distract from the one job this flow serves.

---

## 11. How we'd know it works

**Activation (primary):** first preview URL **opened** — not generated, not copied — within 24 hours of sign-up.

**Retention predictor to optimise (secondary):** a **second deploy triggered by a push within 7 days.** The first preview is the aha; the push is proof that the loop was understood. If this number is low, the success screen failed to teach auto-deploy, regardless of first-preview conversion.

**Guardrails**

| Metric | Target |
|---|---|
| Median connect → deploy started | < 60 s |
| Median deploy started → preview live | < 3 min (p50), < 6 min (p90) |
| OAuth return completion (granted / started) | > 85% |
| First-build success rate | > 70% |
| S2 search usage among users with >20 repos | > 60% |
| Step drop-off | No single step > 15% |
| Keyboard-only completion (internal test) | 100% |

**Verification plan (not yet performed):** five first-time developers deploy a real repo while narrating; measure time to URL and where they hesitate. Force the OAuth-denied, org-policy, and build-failure paths with a test account. Run one screen-reader pass on S2 and S4. Check 320px with the keyboard open.

---

## 12. What I would protect

If this is built and then edited by committee, these are the parts to defend: the **absence of a tour**, the **link-based repo rows**, the **stage list instead of a percentage**, the **log that is not a live region**, the **failure state's specificity**, and the decision that **the success screen is the product, not a congratulations page**. Each one is doing structural work; removing any of them converts a competent tool into a generic onboarding flow.
