# First-Run Onboarding — Design Specification

**Product:** a developer tool that connects to GitHub and deploys a preview of a repository.
**Scope:** the first session, from landing on the app to seeing a live preview URL.
**Non-goals:** pricing, team setup, integrations marketplace, docs.

---

## 1. Context

The audience is a working engineer evaluating the tool, usually mid-task, often with a repo already open in another tab. They are not browsing; they are testing whether this thing works on *their* code. Attention budget is roughly 90 seconds and tolerance for accounts, tours, and forms is near zero.

Three consequences drive the whole design:

1. **The first preview is the pitch.** Nothing before it should be asked for unless the deploy genuinely cannot happen without it. Every extra field is a reason to leave.
2. **Trust is the scarce resource.** Connecting GitHub is the highest-anxiety moment in the flow. Engineers know what an OAuth scope means and will read the permission dialog. We must ask for the least access that works and say so in plain language *before* they see GitHub's own screen.
3. **Failure is a normal path, not an error page.** Private repos, org restrictions, SSO, monorepos, and broken builds are common on first attempt. A failed first build that is diagnosable is still a successful onboarding; a dead-end is not.

**Definition of done:** the user has a preview URL they can open, and enough context to know how to get the next one. We do not require them to understand the product.

**Success measures:** median time to first preview URL; connect→preview completion rate; first-build success rate; percentage who deploy a second time within seven days (the real signal that onboarding worked).

---

## 2. Principles

- **One decision per screen.** Each step asks for exactly one thing and makes the primary action obvious.
- **Detect, then confirm.** Infer framework, build command, output directory, and root. Show the inference as a sentence with a change link, never an empty settings form.
- **Never ask twice.** Returning users resume at the last incomplete step with prior input intact.
- **No invented progress.** Real logs, real timings, real status. No fake percentage bars.
- **Exit is always available.** A persistent "Skip for now" / close affordance, and a URL for every step so the back button and refresh behave normally.

---

## 3. Flow

Five surfaces, four of which require input. Target: **under 90 seconds** for a typical Next.js repo already installed.

| # | Surface | User action | System work |
|---|---|---|---|
| 0 | Landing | Clicks "Continue with GitHub" | Redirect to GitHub App install/authorize |
| 1 | Connect | Approves scopes, selects repo access | Returns with token, reads repo list |
| 2 | Pick repository | Searches/selects one repo | Fetches default branch, manifest files, last commit |
| 3 | Confirm | Reviews detected settings, edits if needed | — |
| 4 | Building | Waits (or leaves) | Clones, installs, builds, uploads |
| 5 | Live | Opens preview URL | Serves preview, writes commit status |

**Critical structural choices**

- **GitHub App, not a broad OAuth App**, with repository access granted per-repo where possible. The permission dialog is part of our UX; we choose the smaller ask even though it costs us a repo-preselection step.
- **No account form.** GitHub identity is the account. Email and name come from the profile; we never show a signup screen.
- **Selection happens after authorization**, so the repo picker can be a focused list rather than a checkbox matrix buried in GitHub's UI.
- **Building is a durable route, not a modal.** If the user navigates away or closes the tab, the build continues and the URL still works when they come back. Email notification is offered *after* the build starts, never before.

**Time budget by step:** 0→1 ~10s (GitHub's UI dominates), 2 ~15s, 3 ~10s, 4 ~40–90s.

---

## 4. Screen structure

### S0 — Landing

Single column, vertically centred, max 480px content width. Wordmark, one sentence on what happens, primary button "Continue with GitHub" with the GitHub mark. Below it, a single line of reassurance: "We ask for read access to one repository and permission to post deploy status. Nothing is pushed to your code."

No feature list. No logo wall. No video. One secondary text link: "How permissions work" (opens a short panel, not a new page).

### S1 — Connect (returning from GitHub)

Mostly a hand-off screen; users see it for under a second. Shows a determinate, honest step list: "GitHub connected ✓ → Reading your repositories". If authorization is slow (>3s), it becomes a status screen rather than a spinner on white.

### S2 — Pick a repository

- **Header:** "Choose a repository."
- **Search field** with typeahead, focused on load.
- **List**, sorted by most recently pushed, each row: repo name, owner, private/public badge, last-commit relative time. Keyboard-selectable, single-select.
- **Bulk affordance:** "Can't find a repo? Grant access to more repositories" → deep link back to the GitHub App settings page, returning to this screen.
- **Footer:** selected repo summary + "Continue" (disabled until selection).

Empty and restricted states are first-class (see §6).

### S3 — Confirm

The heart of the "detect, then confirm" idea. Content order:

1. **Repo line:** owner/name, default branch, last commit SHA + message.
2. **Detected settings as prose:** "Detected **Next.js**. We'll run `npm install`, then `next build`, and serve `.next`." Each editable value is an inline "Change" that expands a single field — not a full form.
3. **Advanced (collapsed):** root directory, Node version, environment variables. Env vars are *visible but empty* — presence tells the user they exist; emptiness tells them they aren't needed yet.
4. **Primary action:** "Deploy preview".
5. **Reassurance line:** "First build of a typical repo takes about a minute."

If detection confidence is low, the prose becomes a question ("We couldn't identify the framework — is this a static site?"), still with defaults filled so the user can just accept.

### S4 — Building

Split layout ≥1024px: left, a compact status stack (Cloning → Installing → Building → Uploading) with each item's elapsed time; right, a live log pane, monospaced, auto-scrolling until the user scrolls up (then it pins and shows a "Jump to latest" chip).

Above the fold on all sizes: repo name, branch, commit, and a plain-language line that updates — "Installing dependencies… usually the longest step."

Cancellation is a quiet secondary action. Leaving the page is safe and says so.

### S5 — Live preview

- **Large, copyable preview URL**, plus "Open preview" primary button.
- **Provenance strip:** branch, commit SHA, build duration, timestamp. This is a preview, and we say so — it must never be mistaken for production.
- **QR code** on desktop for instant handoff to a phone.
- **One next step, not five.** Default: "Every push to `main` creates a preview. Try it." with a copyable `git commit --allow-empty` style nudge avoided — instead, "Push a commit to see it rebuild", which is honest and requires no new command.
- Secondary: invite a teammate, add env vars, set a custom domain — present as a short list, not cards.

---

## 5. States

| Surface | State | Behaviour |
|---|---|---|
| S1 | Authorization denied | Return to S0 with inline message "GitHub access wasn't granted. Nothing was changed." Retry available. |
| S1 | Org approval pending (SSO/OAuth policy) | Dedicated screen: "Your organization requires an admin to approve this app." Copyable request text and the admin's settings URL. This is common in enterprises and must not look like a bug. |
| S2 | No repos visible | Explain the two causes: app not installed on any repo, or installed with "only select repositories". Offer both fixes. |
| S2 | Search with no results | "No repositories match `foo`." Plus the grant-more-access link. |
| S3 | No commits / empty repo | Block deploy, explain, and offer a starter template as an alternative path. |
| S3 | Unsupported or unrecognised framework | Degrade to explicit build-command + output-directory fields, pre-filled with guesses. Never a dead end. |
| S3 | Monorepo with multiple apps | Ask once: "Which app should we deploy?" with detected workspace list. Remember the choice. |
| S4 | Install failure | Stop early, surface the last 15 log lines, name the likely cause (lockfile mismatch, missing engine), show "Fix and retry" and "Edit settings" without restarting onboarding. |
| S4 | Build timeout | Explain the limit and elapsed time, offer retry with a larger machine, keep logs. |
| S4 | Permissions revoked mid-build | Clear message, single re-connect action that resumes the same build. |
| S5 | Preview fails to serve | Distinguish deploy failure from runtime error; link to function/runtime logs. |
| Any | Returning user, incomplete | Resume at last step with all prior input restored. |
| Any | Returning user, complete | Skip onboarding entirely; land on the project with a "New preview" action. |

Every state names what happened, what it means, and the one next action. No state is a bare "Something went wrong."

---

## 6. Copy direction

**Voice:** plain, second person, sentence case, verbs first. Assume competence. No exclamation marks, no emoji, no "Let's", no "supercharge", no "magic".

| Instead of | Write |
|---|---|
| "Let's get you set up! 🚀" | "Connect GitHub to deploy a preview." |
| "Supercharge your workflow" | (delete) |
| "Oops! Something went wrong" | "The build failed at `npm install`. `package-lock.json` is out of sync with `package.json`." |
| "Grant us access to your repositories" | "We'll read one repository and post build status to its commits. We never push code." |
| "Step 2 of 5" | (omit; the flow is short enough not to need it) |

**Rules:** buttons are verbs describing the outcome ("Deploy preview", not "Next"). Errors lead with the cause, then the fix. Time estimates are ranges and are honest ("about a minute", not "instantly"). Never use "repository" and "repo" interchangeably within one screen — pick "repository" in headings, "repo" in dense list rows.

---

## 7. Responsive behaviour

- **≥1280px:** centred 560px content column on steps 0–3; building and preview use a two-column split.
- **768–1279px:** single column, max 560px; log pane moves below status and collapses to a fixed-height scroll area.
- **<768px:** full-bleed single column, 16px gutters, primary action pinned to the bottom of the viewport with safe-area inset. Repo list becomes a full-height sheet with the search field sticky. Log pane collapses by default to "Show build log" — status text carries the meaning; log is inspection, not the primary channel.
- **OAuth round-trip on mobile:** full-page redirect in the same tab (no popups, which mobile Safari blocks and which lose context). Preserve intended step in the return URL so the user lands back on S2, not S0.
- **Build running while backgrounded:** on return, show a summary ("Build finished 40s ago") rather than replaying the log from the top.
- **Preview handoff:** QR code appears ≥768px; on mobile the "Open preview" button replaces it.

---

## 8. Accessibility

- **Navigation, not a wizard.** Each step is a real URL and a real page load. Back and refresh work; deep links are shareable; no client-side stepper that traps history.
- **Focus management:** on each step change, move focus to the `h1` and announce the step name. On S4, move focus to the status region once, then let it update.
- **Live regions:** build status uses a polite live region that announces *milestones* ("Dependencies installed", "Build complete"), not every log line. Throttle log announcements; screen-reader users get the summary, not a flood.
- **Repo picker:** combobox/listbox semantics with typeahead, arrow-key navigation, `Enter` to select, announced result counts ("12 repositories, filtered to 3").
- **Colour independence:** every status has an icon and a label; success/failure never communicated by colour alone. Contrast ≥4.5:1 for body text and, importantly, the preview URL and log text — these are frequently styled as muted grey and fail.
- **Targets:** 44×44px minimum for list rows and icon buttons.
- **Motion:** honour `prefers-reduced-motion`; no auto-advancing anything; log autoscroll pauses on user scroll (which is also the right behaviour for everyone).
- **Zoom:** usable at 200% with no horizontal scroll at 360px effective width.
- **Timeouts:** none in the flow. No session expiry mid-onboarding.

---

## 9. Deliberately left out

- **Product tour / coach marks.** The product is one screen at a time; the flow is the tutorial.
- **Signup form, password, email verification.** GitHub is the identity.
- **Sample or demo project.** Users came to test their own code. A toy repo reads as a lack of confidence.
- **Multi-provider (GitLab, Bitbucket) at launch.** It triples the permission and repo-picker work for a fraction of demand. Architecture stays provider-agnostic; the UI does not.
- **Team invites, roles, billing, org creation.** Post-first-deploy, prompted contextually when relevant.
- **Environment variables as a required step.** Most first previews don't need them. Surfacing an empty env-var section in advanced is enough.
- **Custom domains, production deploys, rollbacks, analytics.** Everything after "preview works".
- **Progress indicator with step counts.** Three decisions do not need a five-dot stepper; it manufactures ceremony.
- **Marketing surfaces:** testimonials, logo walls, pricing nudge, cookie-consent interstitial before the first action. Analytics consent, if required, is asked after the preview is live.
- **Framework selection as a first-class step.** Detection plus a change link is faster and correct more often than asking.
- **A "what's new" or changelog panel.**

---

## 10. Open questions to resolve in build

1. Can repository access be scoped per-repo at install time without a second GitHub round-trip? If not, the S2 "grant more access" path becomes much more important and needs prominent placement.
2. What is the real p50/p90 first-build time per framework? The copy's honesty depends on measured numbers, not guesses.
3. Should the build log stream at all on first run, or only the milestone stack with log on demand? Test both; the log may be reassurance for some and noise for others.
4. How do we handle a user whose GitHub account is already linked to a different workspace — merge, prompt, or silent? Needs a decision before S1 ships.
