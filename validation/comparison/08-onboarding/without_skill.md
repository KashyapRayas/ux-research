# First-Run Onboarding — Design Specification
**Product type:** Developer tool that connects to GitHub and deploys a preview
**Scope:** New user's first session, from landing on the app to a live preview URL they can share
**Status:** Design spec, no existing artifact — this defines the target experience

---

## 1. Context

### Who arrives, and how

Three entry paths, in roughly descending volume:

1. **Invited by a teammate.** They clicked a link in Slack or a PR comment. They already have an account (or a one-click SSO path). Their org already has the GitHub App installed. Their goal is narrow: *see the thing my teammate sent me.*
2. **Self-serve from marketing site.** Signed up with GitHub OAuth. No repos connected. Motivated but uncommitted — they are evaluating, and their patience is measured in tens of seconds, not minutes.
3. **Re-onboarding after a lapsed trial.** Comes back to a half-configured state. Must be resumable without re-explaining what they already did.

### What they believe about us

A developer arriving here has one dominant prior: *"This is going to ask me to install a GitHub App, pick a repo, and wait for a build — and then it will probably fail and I will have to read a wall of YAML."* Their defensive posture is not laziness; it's scar tissue from CI setup. Every screen before the preview is live is a screen they suspect is wasting their time.

**Design consequence:** the product's job in first-run is not to teach. It's to *retire the suspicion* as fast as possible. Onboarding is a trust instrument, not a tutorial.

### The one job

> Get from "I have a GitHub account" to "here is a URL I can paste to someone" in under two minutes, with zero reading, and with a state I can leave and return to.

Everything below is in service of that sentence. Anything that doesn't move a user toward a live URL is a candidate for removal.

### Success criteria

| Signal | Target | Why it matters |
|---|---|---|
| Time to first preview URL (p50) | < 90s from signup click | Below the "am I wasting my time" threshold |
| OAuth → repo selected | > 85% | The App-install step is the largest drop-off |
| Repo selected → deploy started | > 95% | If this drops, the config step is over-asking |
| Deploy started → preview live | > 90% | Failure here is a product bug, not an onboarding bug — but onboarding must own the recovery UX |
| 7-day return after first preview | > 40% | Proxy for "the preview was actually useful" |
| Support contacts during first run | < 2% of new users | Proxy for "we explained too little or failed silently" |

---

## 2. Design principles

1. **One decision per screen.** Not one *field* — one *decision*. Connection and permission are two decisions and get two screens. Framework detection is not a decision at all and gets none.
2. **Show the machine working.** After the last click, the user must never face a static "Setting up…" — a real, timestamped build log is the single highest-value element in the flow. Legible progress converts doubt into patience.
3. **Default to the user's most likely answer, and make the default honest.** Pre-select the repo they most recently pushed to. Do not pre-select a repo we can't build.
4. **Never make the user re-supply what GitHub already told us.** Repo name, branch, framework — all inferred. Ask only for what is genuinely unknowable.
5. **Failure is a first-class screen, not a toast.** A failed first deploy is a common, expected outcome. It gets a designed page with a cause, a fix, and a log excerpt.
6. **Escape hatches are visible, not hidden.** "Skip for now," "Use a demo repo," and "I'll do this later" are legitimate paths. A user who leaves with intent to return beats a user who bounces.
7. **The user is never trapped.** No modal without a close. No step that can't be backed out of. No permission request without a plain-language reason next to the button.

---

## 3. Flow

### Happy path (self-serve, GitHub account, org install permitted)

```
[0] Signup / OAuth intro          — single CTA, 1 sentence of what happens next
[1] GitHub authorization (OAuth)  — system dialog (GitHub-owned UI)
[2] Install GitHub App            — our screen, framing + repo scope choice
[3] Pick a repository             — searchable list, smart default, framework inference shown inline
[4] Confirm & deploy              — the only "review" screen; shows inferred settings, "Deploy preview" CTA
[5] Live build                    — streaming log, progress, cancel
[6a] Success: preview live        — URL, open, copy, share, "what next"
[6b] Failure: deploy failed       — cause, fix, log, retry, "ask for help"
```

Seven surfaces, five that require a click. Median path: OAuth dialog → Install → Select → Deploy → wait.

### Alternate entries

- **Invited / already installed:** lands at [3] directly, with an org banner. Never sees [0]–[2].
- **Demo path:** a persistent "Explore with a sample repo" text link on [3]. Routes to a pre-provisioned repo owned by us. Full flow [4]→[6] unchanged, so they still learn the shape and still get a real URL.
- **Resume:** any abandoned state re-enters at the last incomplete step with a one-line "Picking up where you left off" note, dismissible.
- **Deploy from PR (later session):** out of scope here, but the App installation must request the PR permissions now so we don't re-prompt later.

### What we do NOT ask

- Framework/build command/output directory — inferred from repo contents, shown as an editable summary on [4] behind a "Change" disclosure.
- Environment variables — offered only after the first preview, not before. Empty env creates a false sense of incompleteness.
- Team name, project name, "workspace" — derived from the GitHub org or repo.

---

## 4. Screen structure

Conventions used below: `H1` = the screen's single headline; `SUB` = one supporting line, max 2 lines; `PRIMARY` = the one filled button; `SECONDARY` = text/outline link.

### [0] Signup intro

A near-empty screen. Deliberately so.

- **Layout:** centered column, max-width 480px, vertically centered above the fold. Small product mark top-left of the column. No nav, no footer links except legal.
- **H1:** "Deploy your first preview."
- **SUB:** "Connect GitHub, pick a repo, get a shareable URL. About two minutes."
- **PRIMARY:** "Continue with GitHub" (GitHub mark, 20px, left-aligned icon + centered label)
- **SECONDARY:** "Use a sample repo instead" → demo path
- **Micro-copy below button:** "We'll ask which repositories to access on the next step. You can change this anytime." — this line exists specifically to pre-empt the install-screen fear. It is worth its vertical space.
- **Footer:** Terms · Privacy · Status, 12px, muted.

No email field. No password. No "how did you hear about us."

**Why this is a whole screen:** the first screen sets the contract. A single CTA and an explicit time estimate is the strongest available signal that we respect their attention. Adding a value-prop carousel here would be the single most expensive mistake in the flow.

### [1] GitHub OAuth

GitHub-owned dialog. We control only the pre/post framing. No design work beyond: on return, do not flash a blank screen — hold the [0] layout with the button in a loading state and the label changed to "Authorizing…" for the ~1.5s round trip.

### [2] Install GitHub App

We own the framing screen; GitHub owns the permission dialog.

- **Layout:** same centered column. Above the H1, a compact step indicator — three dots or "Step 2 of 4" — present but quiet (12px, muted). Present because this is the first moment the user may feel the flow is longer than advertised; showing the remaining count is honest and reduces abandonment more than hiding it.
- **H1:** "Give us access to your repositories."
- **SUB:** "Install the [Product] GitHub App on the account or org you want to deploy from. You choose which repos — all, or just a few."
- **Scope choice presented as two radio cards** (not a dropdown):
  - "All repositories" — *Recommended. Add new repos later without coming back here.*
  - "Only select repositories" — *You'll pick them in GitHub's dialog.*
- **PRIMARY:** "Install on GitHub" → opens GitHub's install page in the same tab (not a popup — popups get blocked and popups feel like tracking).
- **SECONDARY:** "I've already installed it" → attempts a permission re-check, routes to [3] on success.
- **Right-hand (desktop only) explainer panel:** "What we can and can't do" — a three-row list with check/cross icons: *Read your code · Post commit statuses and PR comments · ✗ Change your code · ✗ Access other orgs.* This panel is the highest-leverage trust element in the entire flow. It directly answers the question the user is silently asking while staring at a permissions page.

**Return state:** GitHub redirects back. Show a brief "Connected to `acme/*`" confirmation (single line, checkmark, auto-advance in ~800ms). Do not stop and celebrate; move.

**Permission-denied state:** if the user backs out of GitHub's dialog, land back on [2] with an inline, non-red notice above the button: "No repositories were shared. You can try again, or explore with a sample repo." — offering the demo path here converts a hard bounce into a session.

### [3] Pick a repository

The densest screen in the flow, and the one that must feel fastest.

- **Layout:** two columns on desktop (list 60% / context 40%), single column on mobile.
- **H1:** "Pick a repository."
- **SUB:** omitted — the H1 is self-evident. Replacing a subtitle with a search field is a net gain in speed.
- **Toolbar:** search input (autofocus), filter chips: `All` · `Recently pushed` · `Has framework`. Sort default: last push, descending.
- **List item anatomy** (height ~64px):
  - Left: 20px repo glyph or org avatar (16px) + repo name in 15px medium, `org/name` with org muted.
  - Row 2: relative last-push ("pushed 2 days ago") · private/public badge · **inferred framework chip** ("Next.js", "Vite", "Django", "Static") in a muted pill.
  - Right: chevron on hover/focus only.
  - **Unbuildable repos** (empty repo, no recognized manifest, archived): present but visually de-emphasized, with the reason on row 2 in place of the framework chip ("No build detected"). Selecting one is allowed and routes to a manual-config variant of [4]. Hiding them causes "where's my repo?" support tickets; disabling them without explanation is worse.
  - **Smart default:** the most recently pushed buildable repo gets a subtle left accent bar and a "Suggested" pill. Not auto-selected — pre-selecting causes accidental deploys of the wrong repo, which is a worse failure than one extra click.
- **Right panel (desktop):** preview of what we'll do — "We detected **Next.js**. Build: `next build`. Output: `.next`. Node 20." with a "Change" link. This panel doubles as the mental model for [4], letting [4] be a pure confirmation. On mobile, this collapses to a two-line summary under the search bar after selection.
- **Pagination:** "Load more" button, not infinite scroll (keyboard and screen-reader friendliness; also avoids the "it keeps loading forever" feeling for orgs with 800 repos).
- **Footer actions:** PRIMARY "Continue" (disabled until selection; never a silent disabled state — the helper text above it reads "Select a repository to continue").

**Empty states:**
- *App installed, zero repos visible:* "We can't see any repositories. This usually means the App was installed on a different org, or access is limited to repos you don't have." PRIMARY: "Manage access on GitHub" · SECONDARY: "Use a sample repo."
- *Search no results:* "No repositories match `query`." + "Clear search" link, plus a standing "Can't find it? Check App access →".

### [4] Confirm & deploy

The only screen that shows settings, and it must look like a receipt, not a form.

- **H1:** "Ready to deploy `org/repo`."
- **Summary card** (bordered, not shadowed), rows in a definition list:
  - Branch — `main` (dropdown, all branches, default = repo default branch)
  - Framework — `Next.js` (detected)
  - Build command — `next build`
  - Output directory — `.next`
  - Environment — `Production` (only option; we do not offer staging on first run)
- **A single "Edit settings" disclosure** reveals build command + output dir + a Node version select. Collapsed by default. The 90% never open it; the 10% who need it find it immediately because it's the only affordance on the card that isn't a value.
- **PRIMARY:** "Deploy preview"
- **SECONDARY:** "Back"
- **Small print:** "First build usually takes 40–90 seconds." Setting a time expectation here is what buys patience on the next screen. Under-promise: say 40–90 and let a 35s build feel fast.

No "advanced" section. No env vars, no build cache toggle, no concurrency setting. Those live in project settings post-deploy.

### [5] Live build

This screen decides whether the user trusts the product. Treat it as a product surface, not a spinner.

- **Layout:** full-width, log-dominant. Header strip with repo name, branch, and a status pill (Building · Queued · Failed · Ready).
- **Progress:** a determinate-feeling progress bar driven by *stage count*, not time: Clone → Install → Build → Upload → Ready. Five stages, labeled, each turning from muted to filled. Never a fake percentage that jumps backward.
- **Log:** monospace, 12px, streaming, auto-scroll with a "pause autoscroll" affordance the moment the user scrolls up (nothing is more irritating than fighting a log). Timestamps muted. ANSI color mapped: dim for info, amber for warnings, red for errors. Truncate to last 500 lines with "Show full log" link.
- **Reassurance line** under the log header, changing per stage: "Installing dependencies (this is usually the slowest step)." — one sentence of narration converts a wall of npm output into a comprehensible process.
- **Escape hatches:** "Cancel build" (text button, right-aligned in header, confirm inline — no modal). "You can leave this page; we'll email you when it's ready" with an email field pre-filled and a "Notify me" — *this is critical for slow builds and converts a waiting user into a free one.*
- **No confetti, no celebration, no mascot.** A developer tool earning trust does not throw a party at stage 2.

### [6a] Success — preview live

- **H1:** "Your preview is live."
- **Hero element:** the URL in a monospace, selectable, bordered field with a "Copy" button that confirms in place ("Copied", 1.5s). Above it, a green dot + "Deployed in 47s".
- **PRIMARY:** "Open preview" (opens new tab, `rel="noopener"`).
- **SECONDARY:** "Share" (copies URL with a short message) · "View build log"
- **Contextual next steps** — three compact rows, each a link, chosen because they're the actual next jobs-to-be-done:
  - "Connect a custom domain"
  - "Deploy on every pull request" (offers to enable PR previews — the single highest-retention action available here)
  - "Invite a teammate"
- **Small print:** "This preview is temporary. It stays live until the next deploy or 30 days of inactivity." — set the durability expectation now; it prevents the "my preview disappeared" support ticket later.
- **No product tour. No tooltip spotlight sequence.** The user just did the thing; overlay tours at this moment interrupt the only moment they're motivated to explore.

### [6b] Failure — deploy failed

Designed with the same care as success. Most first deploys of real repos fail at least once.

- **H1:** "The build failed."
- **Sub-line:** plain-language cause, derived from log parsing where possible, generic where not: "`npm install` couldn't find a lockfile and took longer than 10 minutes." Never show only a raw error code as the headline.
- **Two-column on desktop:** left = *what happened* (2–3 sentences, no jargon) + *how to fix* (numbered, concrete, referencing the file/line where known); right = last 40 lines of log around the error, with the failing line highlighted, and "Show full log."
- **Actions:** PRIMARY "Retry build" (same settings). SECONDARY "Edit build settings" · "Change repository" · "Get help" (links to docs for the detected framework, prefilled with repo + error class).
- **Tone:** declarative, no apology, no "Oops!" — the user's code may genuinely be at fault and we should neither blame nor grovel. "The build failed" is the right register.
- **Telemetry note:** capture the error class and framework; this screen is the highest-value feedback loop in the flow.

---

## 5. Copy direction

**Voice:** a competent colleague, not a product. Short declaratives. Second person. No exclamation marks anywhere in the flow. No "Let's" (it implies shared work the user is doing alone). No emoji.

| Do | Don't |
|---|---|
| "Pick a repository." | "Let's get you set up! 🚀" |
| "You choose which repos — all, or just a few." | "Grant us the necessary permissions to proceed." |
| "We detected Next.js." | "Framework auto-detection complete ✓" |
| "The build failed." | "Oops! Something went wrong." |
| "First build usually takes 40–90 seconds." | "Hang tight while we work our magic." |
| "This preview is temporary." | "Your preview will live forever at…" |

**Specific rules**
- Button labels are verbs and predict the outcome: "Install on GitHub," "Deploy preview," "Open preview" — not "Continue," "Next," "Submit."
- Every permission ask has a one-line reason in plain language adjacent to it, naming what we read and what we never touch.
- Error copy never attributes blame and never uses "simply" or "just."
- Numbers beat adjectives: "47s," "40–90 seconds," "5 stages." Never "fast," "quick," "instant."
- No feature names before the user has seen the feature. If the UI says "Environments," it explains it in the same breath.

---

## 6. States

| State | Surface | Treatment |
|---|---|---|
| Loading (OAuth return) | [0]/[1] | Button → "Authorizing…" with inline spinner; hold layout, no skeleton flash |
| App already installed | [2] | Skip to [3]; one-line banner "Connected to `acme`" |
| App installed, no visible repos | [3] | Purpose-built empty state + "Manage access on GitHub" |
| Repo list > 200 | [3] | Server-side search, "Load more" pagination, result count in toolbar |
| Repo unbuildable | [3] | Row de-emphasized, reason on line 2, selectable → manual config on [4] |
| No framework detected | [4] | Build command + output blank and required; helper: "We couldn't detect a framework. Set the build command below, or pick a different repo." |
| Deploy queued | [5] | "Queued — waiting for a runner" with a queue position if >30s; no progress bar until stage 1 starts |
| Deploy cancelled by user | [5] | "Build cancelled." + "Retry" + "Back to repositories" |
| Deploy failed | [6b] | Full failure page |
| Build exceeds 5 min | [5] | Inject the "email me when ready" prompt proactively; do not wait for the user to get bored |
| Network lost mid-build | [5] | Banner "Reconnecting…" with auto-retry; poll with backoff; never lose log position |
| Session expired | any | Inline re-auth on the current screen; preserve all selections; never bounce to [0] |
| Resume after abandon | any | Re-enter at last incomplete step + dismissible "Picking up where you left off" |
| Repo has no commits | [3] | Row reason "No commits yet"; selecting → [4] explains "This repo is empty. Push a commit to deploy." |
| Monorepo (multiple manifests) | [4] | "We found 3 apps in this repo" → select one; default = root or most recently changed |
| Org requires App approval | [2] | "Your org admin needs to approve this App." + "Request approval" (notifies admin) + demo path |

---

## 7. Responsive behavior

**Desktop ≥1024px** — the canonical layout above. Two-column on [2] (framing + trust panel) and [3] (list + context), two-column on [6b] (fix + log).

**Tablet 768–1023px** — right panels collapse below their primary column rather than disappearing. [2]'s trust panel becomes a bordered block under the CTA (it matters too much to drop). [3]'s context panel becomes a sticky bottom bar showing "Next.js · Continue."

**Mobile <768px** — the flow is *supported but not optimized*; developers mostly won't deploy from phones, but a shared preview link must be readable and the signup path must not break.
- Centered columns become full-bleed with 20px gutters.
- [3] list rows grow to 72px; framework chip moves to its own third line; search is sticky at top.
- [5] log becomes a fixed-height scroll region above a sticky status bar; stage list collapses to a compact horizontal stepper.
- [6a] URL field becomes full-width with the copy button inside the field (right-aligned, icon-only with accessible label).
- No horizontal scroll at any width; 44px minimum touch targets throughout.
- The GitHub OAuth and App-install steps hand off to GitHub's own responsive pages — verify the return URL works when the browser backgrounded the tab (iOS Safari especially).

**Wide ≥1440px** — cap content at 720px on single-column screens and 1100px on two-column; do not stretch. Whitespace is part of the calm.

---

## 8. Accessibility

**Contrast & color** — all body text ≥ 4.5:1, large text ≥ 3:1, UI borders ≥ 3:1. Status is never color-only: "Ready" carries a check glyph, "Failed" a cross, "Building" an animated-but-pausable indicator plus the word. The framework chips, badges, and log severity all use text or icon in addition to hue.

**Keyboard** — full path operable with keyboard alone. Logical DOM order matches visual order on every two-column screen (the right context panel must come after the primary column in source). Focus moves to the H1 on every step transition and is announced via a polite live region: "Step 3 of 4: Pick a repository." Visible focus rings at 3:1 against both surface and adjacent colors, never removed. On [3], arrow keys move through the list, Enter selects, `/` focuses search.

**Screen readers** — step indicator is a real `<ol>` with `aria-current="step"`, not a row of divs. Repo rows are a list of buttons/links, not divs with click handlers; each row's accessible name includes org, repo, privacy, last push, and framework so the list is scannable without sighted scanning. The build log is a `role="log"` with `aria-live="polite"` and throttled announcements (announce stage changes, not every line — otherwise it becomes an unusable firehose). Decorative glyphs `aria-hidden`.

**Motion** — honor `prefers-reduced-motion`: no progress-bar shimmer, no auto-advance animation on [2]→[3] (use an instant transition and a static confirmation instead), no auto-scrolling log. Auto-advance timers pause on hover/focus and are at least 5s where used at all.

**Timing** — no step is time-limited. The "notify me when ready" path exists precisely so a slow build never forces waiting. Session-expiry re-auth preserves state rather than discarding it.

**Zoom & text** — must remain usable at 200% zoom and with text-only 200% (no fixed-height containers clipping labels; log rows use `min-height`). Copy button has both a visual confirmation and an `aria-live` announcement.

**Language** — plain-language alternatives for any log-derived error message; never present a raw stack trace as the only explanation. Reading level: aim for the error summary lines to be comprehensible to a non-native English speaker.

---

## 9. What I deliberately left out, and why

This list is the design's actual argument. Each omission is a decision, not an oversight.

1. **A product tour / spotlight walkthrough.** The flow's value is the outcome, not the UI. A tour at [6a] interrupts the moment of highest motivation and teaches surfaces the user will discover by need. Cut entirely.
2. **Email/password signup.** GitHub-only. Any second auth path doubles the state matrix and adds a verification step between the user and their first preview. If enterprise SSO is needed, it's a settings-time concern, not first-run.
3. **Environment variables at setup.** This is the single most common first-run stall: users see an empty env table, assume they must fill it, and go hunting through their repo for secrets. Env config belongs to project settings after a successful deploy, where the need is concrete.
4. **Project/workspace naming.** Derived from `org/repo`. Asking for a name is asking the user to do our information architecture for us.
5. **Framework selection as a question.** Detected and displayed, editable only on request. Asking "which framework?" in a flow that already read the `package.json` is an insult to a developer's intelligence and a common source of wrong answers.
6. **A dashboard or project list on first run.** First-run is a corridor, not a room. The user gets to their URL; the dashboard appears on the second visit, when there's more than one project to list.
7. **Team/org selection on the happy path.** Derived from the repo's owner. Only surfaced if the user has multiple installs, and then as a small inline switch on [3], not a dedicated step.
8. **Billing, plan selection, trial countdown.** Nothing in first-run should imply a paywall before value. Trial state is communicated in-app later, quietly.
9. **Progress percentages that pretend to be time-based.** Stages only. A percentage that jumps 80%→40% is worse than no percentage.
10. **Confetti, mascots, celebratory modals.** Wrong register for the audience; actively reduces trust.
11. **A "build settings" form on [4] by default.** Collapsed disclosure. 90% never open it; showing it turns a receipt into homework.
12. **Infinite scroll on the repo list.** Pagination is more accessible and less disorienting for large orgs.
13. **A separate "connect repo" step after deploy.** PR previews are offered as a post-success action, not a fifth setup screen — extending the corridor past the URL would cost conversions at the exact point we've earned them.
14. **Multi-repo onboarding.** One repo, one preview. Bulk import is a power-user need that belongs in settings once the mental model is established.
15. **Pre-selecting the suggested repository.** Tempting for speed, but an accidental deploy of the wrong repo (possibly private, possibly with real infra implications) is a far worse first session than one extra click.

---

## 10. Open questions for the team

- Should the "sample repo" path be a first-class button on [0] or a quiet text link? (Current spec: text link on [0], promoted to a button in the [3] empty state.)
- Org-approval-required is a genuine dead end for some users — do we invest in an admin-notification flow in v1, or route them to the demo and email them on approval?
- Is the 30-day inactivity expiry on previews the right number, or should the first preview be pinned permanently so the user's first success never evaporates?
- Do we show *all* repos or only those the App was scoped to? (Current spec: only scoped, with a clear "manage access" affordance — showing unscoped repos and failing on selection is worse.)
