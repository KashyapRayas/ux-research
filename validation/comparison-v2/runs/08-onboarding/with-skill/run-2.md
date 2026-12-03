# Design specification — First run: GitHub → live preview

## 1. Context & assumptions

| | |
|---|---|
| **Artifact** | None. Spec for a new flow. |
| **User** | A developer who has just signed up, on a laptop, with a GitHub account and at least one repo. Skeptical, low patience, high product literacy. Has used Vercel/Netlify/Cloudflare Pages and will compare. |
| **Job** | "Prove this thing works on *my* code, now" — not "learn this product." |
| **Frequency** | Once per account. Effectively never repeated, so no learning-curve investment is justified. |
| **Stakes** | Medium and asymmetric. Reputationally scary (granting repo access to a stranger, possibly a client's private code), technically cheap and reversible (a preview build does not touch the repo). |
| **Platform** | Responsive web, desktop-first. GitHub's own screens interrupt the flow on both desktop and mobile. |
| **Success metric** | Median signup → live preview URL ≤2 min; p90 ≤5 min; ≥55% of new signups reach it. Instrument drop-off per screen. |

**Assumptions stated, not hidden:** the product can read repo contents via a GitHub App, detect a framework, build it, and host the result. A GitHub OAuth identity and a GitHub App installation are two separate GitHub consents; if they cannot be combined into one, both are disclosed before the first one so the second is not a surprise. Org policy (SAML/SSO, app restrictions, non-admin users) can block the flow outside our control — that is a designed state, not an edge case.

**The three questions, answered for the flow as a whole:**
1. *What are they trying to do?* Turn a repo into a URL they can send someone.
2. *What is the system's best guess at their next action?* Authorize, pick the repo they were just working on, accept detected settings, deploy.
3. *Cost if wrong?* Wrong repo selected = the wrong code is public or a client's work is exposed; wrong settings = a failed build, not damage. So identity selection gets friction (explicit choice), configuration does not (detected defaults + editable).

**What this spec cannot verify:** real build times, GitHub App UI wording (owned by GitHub), org policy behaviour, and detection accuracy across ecosystems. Those are stated as dependencies, not asserted.

---

## 2. The activation argument

The activation event is **a URL of the user's own code, rendering**. Everything before that is a tax on a depreciating asset: motivation peaks at sign-up and decays with every screen that does not produce the URL.

This rules out the default onboarding shape — welcome modal, product tour, personalization questionnaire, checklist — and replaces it with four decisions, each of which is *causally required* to produce the artifact:

1. Which GitHub identity.
2. Which repositories we may read.
3. Which repository and branch.
4. Confirm the build settings.

Nothing else earns a screen. Framework detection is the only personalization, and the system performs it rather than asking.

A second principle governs the trust cliff: a developer tool's onboarding is judged at the permission screen. GitHub's consent UI is outside our control, so our job is to arrive at it with the ask already explained, in our words, with the scope named and the ability to leave stated.

---

## 3. Flow

```
[S1 Connect] ──ok──▶ [S2 Install] ──return──▶ [S3 Choose repo] ──select──▶ [S4 Review]
     │                   │                          │                          │
   deny/cancel        blocked/no admin          none/empty/SSO                back
     ▼                   ▼                          ▼                          ▼
  inline retry     request-access card      install again / create repo     S3, state kept
                                                                                │
                                                              ┌─────────────────┘
                                                              ▼
                                                        [S5 Build] ──fail──▶ failure + retry
                                                              │
                                                             ok
                                                              ▼
                                                        [S6 Live] ──▶ [S7 Project home + checklist]
```

**Four decision steps, then a result.** The build is not "Step 5 of 5" — it is the outcome, and labelling it a step would imply the user has work left to do. Progress reads "Step 2 of 4" only while a decision is pending; S5 and S6 show state, not progress.

**Time budget.** Product-controlled screens ≤35 s (S1 8 s, S3 12 s, S4 10 s, transitions 5 s). S2 costs 20–40 s inside GitHub's UI, which we do not count as ours but cannot remove. Build 45–90 s. Median target 2 min, p90 5 min. The skill's 90-second figure is achievable only when the consent screen is already done; claiming it here would be dishonest.

**Escape at every decision.** "Skip for now" is a plain text link on S2, S3, and S4, never a footnote. Skipping lands on S7's empty state, not a blank dashboard, and the installation is not lost — the repo is still connected next visit.

**Resume.** Persist step, chosen repo, branch, and edited settings server-side on every change. Returning lands on the furthest incomplete decision — not the welcome. If a build is in flight or finished, returning lands on S5/S6 for that deployment. Closing the tab during the build is the single most likely interruption; it must cost nothing.

**One consent budget.** If OAuth must precede the App install, S1's disclosure names both steps ("GitHub will ask you to sign in, then to choose repositories"). Two unexplained consent walls in a row is where developers leave.

---

## 4. Screen structure

Persistent onboarding shell: centered column, no app chrome, no sidebar. Top bar 48px: product mark left; "Step *n* of 4 · *label*" center-left; "Save and exit" right (ghost, 13px). Content column 720px; auth card 440px; form 640px. Nothing else. The shell appears only after S1, so the first screen has no progress to explain.

### S1 — Connect

```
┌──────────────────────────── 440px card ────────────────────────────┐
│  [mark]                                                            │
│  Deploy a preview from your repo            h1 28/600              │
│  Pick a repository. Get a live URL in about a minute.    16/400    │
│                                                                    │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │  Continue with GitHub                          primary, 44px │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                                                                    │
│  We read your code to build it. We never push to it.   13 muted   │
│  What we access ↗                                                  │
└────────────────────────────────────────────────────────────────────┘
```

One primary, full width, bottom of the card — the auth convention, and the point of maximum thumb reach on mobile. No email field, no password, no "or" divider: the product only works with GitHub, so offering alternatives would be a dead end masquerading as choice. "What we access" opens a short panel listing the exact scopes and what each is for; it is a link, not a checkbox, because there is nothing to consent to yet.

### S2 — Install (the trust screen)

Only rendered when a second GitHub consent is unavoidable.

- **h1** "Install the app on a repository"
- **Body** "GitHub will ask which repositories we can access. Choose **Only select repositories** — one is enough to start."
- **Three lines, each with an icon:** "Read your code, so we can build it." / "Post build status to pull requests. You can turn this off later." / "Nothing else — no admin, no write access, no other organisations."
- **Primary** "Open GitHub" → same-tab redirect with `state`; the tab is preserved for return.
- **Secondary** "Back".
- **Footer** "You can revoke access any time in GitHub's settings."

**Return state** is its own screen region, because the browser round-trip is where this flow usually dies: "Waiting for GitHub…" with a 3-step progress line (Opening GitHub → Waiting for permission → Connecting), polling every 2 s. After 8 s, a manual "I've finished installing" button appears — never make the user wait on a poll they cannot see. After 90 s, the copy changes to "Still waiting. If GitHub didn't open, use this link." and offers the URL again.

### S3 — Choose a repository

```
Step 2 of 4 · Choose a repository                         Save and exit
Choose a repository                                              h1 24/600
We'll deploy the default branch. You can change it next.          14 muted

[ Search 42 repositories                                    ]     40px

  acme/website          Private   ● Next.js       pushed 2h ago   ┐
  acme/api              Private   ● Node          pushed 5h ago   │ 56px rows
  kash/scratch          Public    ● Static        pushed 3d ago   ┘

[ Install the app on another repository ]                         ghost link
──────────────────────────────────────────────────────────────
Select a repository to continue          [ Continue → ]  primary, disabled
```

- **Grouped by owner** when more than one account or org is connected, because "which org" is the real first question and the repo name alone does not answer it.
- **Default sort: last pushed.** Recency is the best proxy for intent and it is observable, unlike "favourites."
- **Framework chip per row**, pre-detected and shown before selection — it sets the expectation that configuration is handled and removes the "will this even work with my stack" doubt at the cheapest possible moment.
- **Search is present from the first render**, not revealed at 10 repos. It filters client-side under ~200 repos, server-side above, debounced 200 ms.
- **No pre-selected repo.** This is the one place the usual "default the safest option" rule argues against a default: a selection that auto-advances can expose a client's private code, and the cost is asymmetric to one saved click. The first row takes focus so Enter still works.
- **Primary is disabled until selection**, with the reason in a live line beside it. A disabled button with a visible reason is acceptable here; a disabled button alone is not.
- **Rows are 56px, full-row hit area**, selected state = radio + fill + check, not hue alone.

### S4 — Review and deploy

```
Review and deploy                                                h1 24/600
acme/website · main                                              14 muted

┌─ Summary ─────────────────────────────────────────────────────────┐
│ Repository   acme/website                              Change      │
│ Branch       main                                      Change      │
│ Framework    Next.js 14 · detected                     Change      │
│                                                                    │
│ ▸ Advanced  (build command, output, install, Node version)         │
└────────────────────────────────────────────────────────────────────┘

We'll build main and give you a preview URL.
Your repository is not modified.                          13, trust row

                                              [ Deploy preview ]  primary
```

- **Three facts and one disclosure.** The user needs to confirm *what* is being built, not review a settings form. Everything else is behind "Advanced," pre-filled correctly, and editable.
- **Every detected value is labelled "detected"** and every one is reversible. Detection that cannot be overridden is a trap for monorepos, static sites, and unusual toolchains.
- **The trust line is on this screen, not buried in docs:** "Your repository is not modified." That sentence is the difference between deploying and not.
- **Root directory** appears inside Advanced, and is promoted to the summary automatically if the repo looks like a monorepo (multiple lockfiles or workspace manifests at root) — the one case where a hidden field causes a confusing failure.
- Primary at the end of the form, bottom-right desktop, bottom-anchored mobile.

### S5 — Build

```
Building your preview                                            h1 24/600
acme/website · main · 3f2a1c9                            13 mono muted

 ✓  Clone                        2s
 ✓  Install dependencies        18s
 ●  Build                       12s   ← active
 ○  Upload
 ○  Assign URL

┌─ log ─────────────────────────────────────────────────────────────┐
│ > next build                                                      │
│   Creating an optimized production build...                       │
│ ✓ Compiled successfully                                           │
└───────────────────────────────────────────────────────────────────┘
Usually takes 45–90 seconds                        [ Cancel build ] ghost
```

- **Real stage names, real durations, real log.** No percentage bar, no invented phases, no animated "optimizing" filler. The audience reads logs for a living and will detect theatre; one fake stage costs more trust than ten seconds of waiting.
- **Stage list is the progress model** (5 items, current marked, completed marked with elapsed time). It encodes duration honestly: build time is the unknown, so the list gives position rather than precision.
- **Log shows the last ~15 lines of the active stage**, auto-scrolled but pausable on scroll-up (with a "Jump to latest" chip), capped in a 200px scroll region so the page does not grow.
- **Cancel is always available**, labelled with its consequence ("Cancel build"), and routes to a cancelled state offering "Try again."
- Elapsed timer counts up; no countdown, no estimate that will be wrong.

### S6 — Live

```
Deployment ready
Your preview is live                                             h1 28/600

https://acme-website-git-main.preview.app        [ Copy ]  [ Open ↗ ]

┌─ browser chrome: acme-website-git-main.preview.app ───────────────┐
│                                                                   │
│   live rendering of the user's own site, 16:10                    │
│                                                                   │
└───────────────────────────────────────────────────────────────────┘

Built in 61s from main · 3f2a1c9               [QR]  Scan to open on your phone
                                                      Go to project →
```

- **The artifact is the hero.** A live render of their own site, inside a browser-chrome frame, is the IKEA effect made literal: the thing on screen is theirs, not a demo video.
- **URL is selectable text, monospaced, with a separate Copy button** — developers will want the raw string, and a copy button alone denies selection.
- **"Open preview" is primary**; it opens a new tab, with the "opens in new tab" hint visible, not tooltip-only.
- **QR is desktop-only.** On a phone it is noise pointing at the device holding it.
- **Meta line carries build time, branch, and short SHA** — the three things a developer checks to believe the deploy is the one they meant.
- "Go to project →" is the only path onward and does not compete with the primary.

### S7 — Project home

App shell appears for the first time: 244px sidebar, 48px top bar, project header, deployments list (one row, success, preview URL, timestamp). A checklist card sits at the top of the content:

```
Finish setting up                                        1 of 3    [Hide]
✓  Deploy your first preview                             Done
○  Connect a custom domain                               2 min
○  Preview deploys for pull requests                     On
```

- First item pre-completed: endowed progress, and it is honest — the deploy did happen.
- Three items, each a real capability, each linking to the actual action. No "invite your team" (growth, not activation), no "complete your profile."
- Dismissible, and dismissal is remembered. Reappearing checklists are the most common onboarding annoyance.
- The empty state for a user who skipped is the same card, with item 1 replaced by "Import a repository" — never "No deployments yet."

---

## 5. Copy direction

**Voice:** second person, sentence case, verb-first, present tense. No exclamation marks, no "Oops", no "Let's", no celebration. Numbers and units are literal. Every sentence that describes an action names its consequence.

The test: a senior engineer should be able to read any string and answer "what will happen to my code, my time, and my money" without opening docs.

| Instead of | Write |
|---|---|
| "Welcome to Acme! 🎉 Let's get you set up" | "Deploy a preview from your repo" |
| "Connect your GitHub account to get started" | "Sign in with GitHub. We read your code to build it; we never push to it." |
| "Grant permissions" | "Choose **Only select repositories** — one is enough to start." |
| "Configure your project" | "Next.js 14 detected" |
| "Oops! Something went wrong." | "Build failed at Install dependencies." |
| "Congratulations, your deployment was successful!" | "Your preview is live" |
| "You don't have permission." | "You don't have admin access to acme. Ask an owner to install the app, or pick a repository from your personal account." |

**Error copy formula:** what happened → where → what to do → whether anything was lost → the action. "Build failed at Install dependencies. `npm ci` exited 1 — the lockfile is out of sync with `package.json`. Fix in your repository, then retry. Your settings are saved." Never "try again later" alone.

**Empty/blocked copy** names the boundary and offers a way through it, including a copyable request for the admin case:

> "Acme requires an admin to install GitHub apps. Send this to an owner: *Install the [product] GitHub App for acme/website — repo read, PR status. Setup URL: […]*"

**Button labels** are outcomes, not mechanics: "Deploy preview", "Open GitHub", "Continue", "Try again" — never "Submit", "OK", "Next".

**No personality in the build log.** It is a log. Voice belongs in the frame around it, not in the output.

---

## 6. States

Every screen must be designed in its non-success states; these are the ones that actually occur.

### S1–S2

| State | What the user sees | Action |
|---|---|---|
| Auth cancelled / denied | Inline on S1: "GitHub sign-in was cancelled. Nothing was connected." | Retry button; no data lost |
| OAuth state expired | "This sign-in link expired." | "Start again" — one click, returns to S1 |
| Install completed, zero repos | S3 empty: "The app is installed, but no repositories are selected." | "Choose repositories on GitHub" + "Create a repository" |
| Install abandoned | S2 return state with manual "I've finished installing" after 8 s | Re-open, or back |
| Org blocks third-party apps | "Acme's settings block this app. Ask an owner to allow it." | Copyable request; "Use a personal repository" |
| User is not an org admin | Same as above, with admin copy | Copyable message; personal-account path |
| SAML/SSO not authorized | "Acme requires you to authorize this app with SSO first." | "Authorize with SSO" deep link → return |
| GitHub API down / rate-limited | "GitHub isn't responding. We'll retry in 15s." | Auto-retry with countdown; manual retry; email-me-the-link escape |
| Offline | Banner, actions disabled with reason | Reconnect auto-retries |

### S3

| State | What the user sees | Action |
|---|---|---|
| Loading | 6 skeleton rows at 56px, search enabled but inert | — |
| No repos at all | Empty state naming the cause + install and create actions | Two exits |
| Empty repo (no commits) | Row visible, disabled, reason inline: "No commits to build" | "Push a commit" links to repo |
| Repo too large / unsupported | Row disabled with reason and limit stated | Choose another |
| Private repo beyond plan | Row visible with a plan note, not hidden | Upgrade path, or choose another |
| Search, zero results | Echo the query + "Clear search" + "Install on another repo" | Two recoveries |
| Multiple orgs, one blocked | Blocked owner group collapsed with an explanation, not omitted | Expand to see why |

### S4

| State | What the user sees | Action |
|---|---|---|
| No framework detected | "No framework detected — we'll serve the repo root as static files." | Advanced → set output dir; "Deploy anyway" |
| Monorepo detected | Root directory promoted into the summary with a note | Change |
| Settings edited | "Detected" chip becomes "Custom" | "Reset to detected" |
| Deploy rejected (quota/permission) | Inline at the primary button, stating the limit in the user's terms | Plan or support path |

### S5

| State | What the user sees | Action |
|---|---|---|
| Queued | "Waiting for a build slot — usually under 20s" + position | Cancel |
| Running | Stage list + log | Cancel |
| Cancelled | "Build cancelled. Nothing was deployed." | "Try again" |
| Failed — install | Stage marked failed; log tail open at the failing line; cause in plain language if known | "Fix in repository ↗", "Retry build", settings preserved |
| Failed — build command | Same, naming the command and exit code | Same |
| Failed — unsupported Node/toolchain | Names the required version, offers a version selector | Change version and retry inline |
| Failed — timeout / OOM | Names the limit (e.g. "build exceeded 15 min") | Retry, or docs on limits |
| Log stream dropped | "Live log disconnected. Reconnecting…" | Auto-reconnect; full log still viewable |
| Offline | "You're offline. The build continues on our servers." | Reconnect restores stream |

### S6

| State | What the user sees | Action |
|---|---|---|
| Live, app returns 404/500 | "Build succeeded. Your app returned 404 at `/`." — distinct from build failure | "Open preview", "Check output directory" |
| Deployment protection on | "This preview requires your team to sign in." | "Sign in to view", share settings |
| URL taken down / superseded | "A newer preview replaced this URL." | Link to current |
| Copy pressed | Button label → "Copied", polite announcement, no toast | Reverts after 2 s |

### Cross-flow

| State | Treatment |
|---|---|
| Session expiry | Warn 20 s ahead, one click to extend, all state preserved; never a restart |
| Resume | Returns to the furthest incomplete decision or the live build |
| Permission denied mid-flow (role change) | Names the boundary, offers request-access and a read-only view of what exists |
| Reduced motion | Stage transitions become instant; no pulsing indicators |

---

## 7. Responsive behavior

Breakpoints are content-driven, tested continuously rather than at named widths.

| Width | Behaviour |
|---|---|
| **1440+** | 720px column centred; the card and form do not stretch. Sidebar appears only at S7. |
| **1024–1439** | Same column; S3 shows framework chip on the row's second line if the name is long. |
| **768–1023** | Column 640px, 24px gutters. S3 rows 64px, two-line (name + owner, then meta). S4 summary becomes stacked label/value pairs. S6 preview frame 16:10 full width; QR moves below the fold. |
| **320–767** | 16px gutters, full-bleed cards. Primary actions become full-width and bottom-anchored above the safe area. S3 rows 72px with the owner on line two; search sticky at top. S5 log collapses to 5 lines in a 90%-height sheet ("Show full log"); stage list stays visible above it. S6 URL wraps at the path, Copy becomes a 44px button beside it, QR hidden. |

**Mobile-specific:** S2's handoff leaves the browser for the GitHub app or a new tab. Return is handled by the waiting state plus a manual confirmation — never rely on a deep link alone. Inputs are 16px to prevent iOS zoom. The keyboard must never cover the primary action: below 768px the action bar is sticky and the content scrolls under it, not behind it.

**Input modality:** hover is never required. Repo rows reveal nothing on hover; the selected state and the Continue button carry all the affordance.

---

## 8. Accessibility

- **Semantics.** One `h1` per screen with the step stated in text. Onboarding chrome is `header`; the step list is an `<ol>` with `aria-current="step"`. Repo selection is a real `radiogroup` (native radios, `fieldset`/`legend` "Repository"), not divs — single-select, arrows move and select, one tab stop.
- **Focus on step change.** Each screen transition moves focus to the new `h1` (`tabindex="-1"`) and announces "Step 3 of 4, Choose a repository" in a polite live region that exists before the message. Scroll resets. Browser Back returns to the previous screen with its selection intact.
- **The build log specifically.** Do not put `aria-live` on the log; appended lines would drown the user. The log is a labelled `<pre>` available on demand, and a separate polite region announces only stage transitions: "Build stage 3 of 5, Build, started." A screen-reader user gets position, not a stream.
- **Status is never colour-only.** Every stage has icon + text + tone; the selected repo has a checkmark and fill; failures carry "Failed" as a word.
- **Contrast and targets.** Tokens are checked with the contrast script in both themes: text ≥4.5:1, large text and control boundaries ≥3:1, disabled labels still ≥3:1. Focus is a 2px ring at 2px offset, ≥3:1 against the adjacent surface, never obscured by the sticky action bar. Targets 44×44 on touch, 32 visual / 44 hit on pointer.
- **Copy button.** Accessible name "Copy preview URL"; on success the visible label changes and a polite region announces "Preview URL copied." No toast, no focus move.
- **Time limits.** OAuth and install sessions warn 20 s before expiry, offer extension, and preserve everything already chosen. No countdown on any step.
- **Motion.** Stage checkmarks draw in 120 ms and become instant under `prefers-reduced-motion`; the "waiting for GitHub" pulse becomes a static dot. No motion conveys state on its own.
- **Reflow and zoom.** 320px and 400% zoom with no horizontal scroll, including the mono URL (break at path segments) and the build log (wrap, don't clip). Text-spacing overrides must not clip the step header.
- **Plain language.** Sentences under 20 words, active voice, no unexplained jargon except framework names the audience already owns. The one unavoidable term (GitHub App) is explained at the point of use.

---

## 9. Tokens & hierarchy

| Role | Value |
|---|---|
| Type family | One sans (UI) + one mono (URLs, SHAs, logs, branch names). No third. |
| Sizes | 12 (log), 13 (meta, helper), 14 (body), 16 (mobile body, body-large), 20 (section), 28 (h1). Five steps; adjacent ≥15% apart. |
| Weights | 400, 500 (labels, buttons), 600 (headings). Three. |
| Measure | Card prose ≤60ch; helper lines ≤70ch. |
| Spacing | 4 / 8 / 12 / 16 / 24 / 32 / 48. In-group 8–12, section 24–32. |
| Colour | One accent for interaction only. Neutral canvas, one raised surface, one border tone. Status: success/attention/failure as roles, each paired with icon + word. Red is reserved for failure and destructive only. |
| Radius | 6 controls, 10 cards, 999 pills. |
| Elevation | One level, overlay only. Borders do the work at rest. |
| Motion | 120 ms micro, 200 ms screen-level, ease-out in / ease-in out. |

Hierarchy per screen: exactly one dominant object — the sign-in button (S1), the install instruction (S2), the repo list (S3), the summary card (S4), the stage list (S5), the preview frame (S6), the checklist (S7). Everything else is one step quieter.

---

## 10. Rationale

| Decision | Principle |
|---|---|
| Four decisions only; no tour, no questionnaire | `FLOW-02`, `FLOW-11`, `COG-05` — a tour teaches UI while the user is trying to do a job |
| Sign-in primary and only | `COG-04`, `COG-11` — one method, platform convention |
| Scope explained before GitHub's screen; minimum scopes | `BEH-10`, `COG-09` — prevention at the point of highest anxiety |
| Detection over configuration | `COG-06`, `FORM-06` — absorb complexity into the system, pre-fill what is inferable |
| No preselected repo | `COG-07` inverted by cost asymmetry: selection is identity, and wrong identity is not cheaply reversible |
| Real stage names, real log, no fake % | `FBK-07`, `MOTION-04`, `BEH-10` — determinate honesty beats optimistic theatre for this audience |
| First checkpoint pre-completed | `FLOW-05`, `BEH-12` — endowed progress, truthfully earned |
| Live preview as the hero | `FLOW-01`, `FLOW-06`, `BEH-13` — peak–end and the IKEA effect on the end state |
| Skip on every decision step | `FLOW-03`, `BEH-14` — autonomy; no dead end |
| Three-item checklist, dismissible | `COG-01`, `COG-12` — three outperform ten; completeness is not the goal |
| Log not in a live region | `A11Y-11` applied with judgement: announce position, not the stream |

---

## 11. What I deliberately did not do

- **No product tour or spotlight overlay.** Nothing in this flow is spatially novel; the app shell at S7 is conventional. A tour would teach the UI instead of producing the artifact.
- **No welcome modal.** It is a click between the user and the URL, and it teaches nothing they cannot see.
- **No role, company size, team size, or "what are you building" questions.** None of them change the build, and each one taxes motivation that is already decaying. The only personalization that pays is framework detection, which the system does.
- **No email verification, credit card, or plan selection before the first deploy.** Verification goes after value, when there is something to protect.
- **No confetti, no celebration animation, no mascot.** The reward is the URL. This audience reads delight as compensation.
- **No "invite your team" in the activation checklist.** That is a growth goal, not the user's goal; it lives in account settings.
- **No AI assistant, chat panel, or "need help?" overlay** during the flow. A stuck user needs a specific error and a doc link, not a conversation.
- **No in-product code editing to fix a failed build.** Editing the repo is the repo's job; we link out and keep settings.
- **No fake progress percentage** on the build, and no invented stage names. If a stage is unknown, we show the log.
- **No custom framework questionnaire, and no build settings on the main path.** Advanced exists, collapsed, pre-filled.
- **No designing GitHub's own consent screens.** We design the approach, the handoff, the return, and the blocked states — not the page we do not own.
- **No retention, re-engagement, or digest email design.** Out of scope for first run.
- **No dark-pattern skip.** "Skip for now" is a visible text link at every decision, and skipping still leaves a working product with a clear next action.

---

## 12. Residual risk

- **Detection accuracy** is the load-bearing assumption. If framework detection is wrong for monorepos or non-standard toolchains, S4's trust collapses; the mitigation is the visible "detected / Custom" state and a one-field fix path, not a better questionnaire.
- **Two consent walls** may be unavoidable. If GitHub requires OAuth and App install separately, the median time grows by 20–40 s and drop-off concentrates on the second. Measure S1→S2 and S2→S3 separately; if S2 sheds more than 15%, invest in combining them.
- **Org policy** will block a meaningful share of enterprise signups. The request-access path must be measured, not assumed; if it is used, it is a real funnel, not an error page.
- **Build times** exceed the 90 s target on cold caches. Do not shorten the perception by faking progress; shorten it with a warm build pool, and say so on screen.
- **Untested here:** real VoiceOver/NVDA behaviour of the stage announcements, GitHub App wording, and whether a live iframe of an untrusted preview is safe to embed. The first two need device testing; the third needs a sandboxed origin with a fallback to a static screenshot.
