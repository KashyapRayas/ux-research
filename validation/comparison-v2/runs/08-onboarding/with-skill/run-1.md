# First run → first preview

Design specification for first-run onboarding in a developer tool that connects to GitHub and deploys a preview. Web app, no artifact supplied.

## Context and assumptions

- **User.** A developer with an existing repository and a reason to try this within the next five minutes. Fluent in build output, sceptical of OAuth scopes, allergic to marketing. Arrives from a docs link, a colleague's preview URL, or a launch post. Usually on a laptop; sometimes on a phone opening a link from chat.
- **Job.** "See my own repository running at a URL I can send someone." Verb first; the product is not the goal.
- **Frequency.** Once per account, then occasionally. Optimise the first run; never tax the twentieth.
- **Stakes.** Repository access is a trust decision. The preview URL is a publication decision: it can expose private code. A failed build costs minutes, not data. Both are reversible (access revocable, deploys disposable), so confirmation should be proportional, not ceremonial.
- **Assumptions.** GitHub App, read-only contents on selected repositories; no card; previews unlisted but link-accessible; generous free build minutes; English v1; desktop-first, fully usable at 320px. No existing design system, so tokens are specified as roles.
- **Success.** Sign-in → live preview p50 under 90s, p90 under 4 min; ≥70% of users who reach repository selection reach a live preview; GitHub consent abandonment ≤10%; build-failure recovery ≥50%.
- **Not verifiable here.** No artifact exists. Every state below is specified, not observed. Timing, contrast, and recovery paths need instrumented tests.

## The decision the whole flow follows

**Activation is a preview URL rendering the user's own code** — not sign-up, not OAuth, not checklist completion. Every screen before that URL must either cause it or be deleted. That single definition removes the welcome screen, the personalisation questions (they change nothing, so they are cost without value), the project-name form, plan selection, and the tour.

Two cliffs get designed around, everything else is small: **GitHub consent** (external, unfamiliar, high drop-off) and **the build** (opaque, fallible, watched by someone who can read the logs).

## Flow spine

| Step | Job | What it asks | Primary action | Escape | Budget |
|---|---|---|---|---|---|
| 0 Sign in | Authenticate as a developer | One OAuth decision | Continue with GitHub | Different account · back to site | 10–20s |
| 1 Pick repository | Choose the thing to deploy | Search and select one repo | The row itself | Grant access · exit setup | 15–30s |
| 2 Confirm | Approve build and visibility | Name (prefilled), build settings (prefilled), visibility (stated) | Deploy preview | Back · Change | 20–40s |
| 2→3 Build | Wait honestly | Nothing | Cancel | Leave and email me | 40–120s |
| 3 Preview | See value, know the next step | Nothing | Open preview | Deploy another | — |
| 4 Home | Continue the loop | One toggle or invite | — | Hide checklist | — |

Three steps, not five. The build is a state of step 3, not a step of its own, and there is no review screen: the confirm screen *is* the review, because a second summary would repeat it.

### Entry variants

- **Cold, signed out** → S0.
- **Cold, signed in** → S1.
- **From a repo or PR ("Open in …")** → prefill the repo, land on S2 with settings already detected.
- **Returning mid-flow** → land on the exact step with the repository and settings intact; no "resume?" prompt, because being there *is* the resume.
- **Invited by a teammate** → S3 if the teammate's preview is the destination; onboarding does not replay.

## Screen structure

Shared frame: no app shell until S4. Wordmark top-left at 24px inset, one text button "Exit setup" top-right. No global nav, no sidebar, no footer links competing with the job. A single content column, 640px on desktop; page title 24px at the top of the column, step indicator 12px directly beneath it, body 14px, one primary action.

```
S0 Sign in            S1 Pick repo             S2 Confirm              S3 Build              S4 Preview
wordmark   Exit       wordmark   Exit          wordmark   Exit         wordmark   Exit       wordmark   App
                                                                                              Step 3 of 3
     H1 28                  H1 24                   H1 24                   H1 24                H1 28
     one sentence           one sentence            name field 320          stages 4×32          URL + Copy
     [Continue GitHub]      [search 44]             settings card            log 320, mono        screenshot 16:9
     trust line             rows 56 × 8             visibility 13            elapsed / Cancel     [Open] [Copy]
                            grant footer             [Back] [Deploy]                              checklist 3
```

**S0 — Sign in (only when signed out).** 400px column, vertically centred at ~38vh. H1 28/1.2 "Ship a preview of any repo." One 16px sentence: "Connect GitHub, pick a repository, and get a live URL. Read-only access to the repos you choose." Primary 48px full-width "Continue with GitHub" with the mark. Below, 12px muted: "We never push to your repo. Revoke access anytime." No email field, no password, no terms checkbox, no card. The GitHub button is the only decision on the screen.

**S1 — Pick a repository.** H1 24 "Pick a repository", subline 14 "We'll build it and give you a live URL. Nothing is pushed to your repo." Search input 44px, autofocus, placeholder "Search repositories", filters as you type. List capped at 384px with the search pinned; rows 56px: 16px repo icon, owner at 12px muted above name at 14/600, meta 12px "Updated 2 days ago · TypeScript", chevron right. Eight rows visible before scroll. No separate Continue button — a disabled button would hide the fix and add a second decision to a one-decision screen. Footer note, 12px: "Missing a repository? Grant access on GitHub." Empty and permission states replace the list, never sit above an empty box.

**S2 — Confirm.** H1 24 "Deploy acme-site". Project name as a 320px single-line input, 13px label above, helper "Your preview URL will be acme-site.preview.app" — the only field, because it has a visible consequence. Then a build-settings card: three rows in 13px mono — install `npm ci`, build `npm run build`, output `.next` — each with a ghost "Change" that opens an inline field. A 12px "Detected Next.js" chip with a check sits above the card. Visibility line 13px: "Anyone with the link can view this preview · Change". Action row at the end of the form: ghost "Back", then 44px "Deploy preview", 24px apart. Mobile: Back becomes a top-left text button and Deploy is full-width in the bottom thumb zone.

**S3 — Build.** H1 24 "Deploying acme-site", subline "Usually 40–90 seconds" — a range, not a promise. Four stage rows at 32px: Clone, Install, Build, Upload. Each is icon + label + elapsed: hollow circle pending, 16px spinner active, check done, cross failed. Log panel 320px tall, 12/1.5 mono, top-right "Copy log". Scrolling up pauses auto-scroll and reveals "Jump to latest" rather than yanking the reader back. Footer: elapsed time right, "Cancel deploy" secondary left. No primary action, because the only job is to wait or stop.

**S3 — Preview (success).** H1 28 "Your preview is live." URL row in 14px mono with a 32px (44px touch) copy icon button. Screenshot of the actual render at 16:9, max 720px, 1px border, radius 10. Primary 44px "Open preview"; secondary "Copy URL"; ghost "Deploy another repo". Meta 12px: "Built from main · 3f2a91c · 48s". No confetti, no modal, no "You're all set!" — the artifact is the celebration.

**S4 — Home, first time.** The app shell appears only now, with the real preview card at the top marked Live by icon + word + dot. Checklist of three to the right on desktop, below on mobile: ✓ Deploy your first preview (pre-completed), "Deploy on every push to main" with an inline switch, "Invite a teammate" as a link. Dismissible. The screen never renders empty, because the first run put a real artifact in it.

## Copy direction

Voice: a competent colleague who has read the docs. Sentence case, second person, present tense, active verbs. Numbers beat adjectives. No exclamation marks, no "we're excited", no anthropomorphism.

- Name GitHub things the way GitHub names them: repository, organisation, pull request. Never "repo project" or "codebase connection".
- Buttons are verb + object: "Deploy preview", "Continue with GitHub", "Grant access". Never "Submit", "Next", "Get started".
- Errors are what failed → where → what to do, in two sentences plus a log tail, and never blame the user.
- Only claim what is true: "usually 40–90 seconds" rather than a fake progress percentage.

| Slot | String |
|---|---|
| S0 H1 | Ship a preview of any repo. |
| S0 primary | Continue with GitHub |
| S0 trust | Read-only access to the repositories you choose. We never push. |
| S1 H1 | Pick a repository |
| S1 sub | We'll build it and give you a live URL. Nothing is pushed to your repo. |
| S1 empty | No repositories yet. Create one on GitHub, then come back. |
| S1 partial | 3 private repositories need access · Grant access |
| S2 primary | Deploy preview |
| S2 visibility | Anyone with the link can view this preview. |
| S3 active | Deploying acme-site · Install |
| S3 queued | Waiting for a build slot. Usually under 30 seconds. |
| S4 H1 | Your preview is live |
| Failure H2 | Build failed at `npm run build` |
| Failure body | Exit code 1 after 12s. The last 20 lines are below. |
| Failure action | Edit settings and retry |
| Rate limit | GitHub is rate-limiting us. Try again in about 4 minutes. |

Banned: "Welcome aboard", "You're all set", "Oops", "Something went wrong", "Awesome", "Let's get you set up". Each is either vague or performing enthusiasm the user does not feel.

## States

| State | Where | What the user sees | What they can do |
|---|---|---|---|
| OAuth denied | S0 | "GitHub access wasn't granted. We only ask to read the repositories you select." | Try again · use a different account |
| Org requires SAML SSO | S0/S1 | "Acme requires SAML SSO before apps can read its repositories." | Authorize on GitHub; auto-recheck on return |
| GitHub unreachable / rate-limited | S0/S1 | Inline banner with the retry time; cached repo list stays usable | Retry · wait |
| No repositories | S1 | Explanation + example of what a repository is, one line | Create on GitHub (new tab) |
| Private repos not granted | S1 | List shows public repos; footer states the count hidden | Grant access (returns to S1) |
| Search no match | S1 | "No repositories match 'api'." | Clear search |
| No framework detected | S2 | Card expands to Build command + Output directory, best guess prefilled | Edit · Deploy |
| Repo too large | S2 | "This repository is 2.4 GB. Previews support up to 1 GB." | Choose another |
| Repo deleted or renamed after select | S2→S3 | Named, not generic: "acme-site was deleted or renamed on GitHub." | Pick another |
| Validation error | S2 | Inline under the field, what/why/fix; Deploy stays enabled and validates on submit | Fix · retry |
| Queued | S3 | "Waiting for a build slot"; after 60s offers to email when it starts | Wait · leave and notify · cancel |
| Building | S3 | Stages, streaming log, elapsed, honest stage-level progress | Cancel |
| Build failed | S3 | Failed stage, log tail, exit code, three ranked causes with doc links | Edit settings and retry (preserves all) · copy log |
| Built but preview unhealthy | S3 | "Build finished, but the preview isn't responding (502)." | View logs · retry |
| Cancel | S3 | Toast "Deploy canceled" with Undo; no modal, because a deploy is cheap to redo | Undo · back to settings |
| Offline mid-build | S3 | Persistent banner "You're offline. The build is still running on our side." | Reconnect; log resumes |
| Session expiry | Any | Silent re-auth on the next action; selections preserved | Continue |
| Success | S3 | Live URL, real screenshot, build metadata | Open · copy · deploy another |

Feedback: press acknowledgement within 100ms on every control; the GitHub redirect leaves a skeleton of S1 rather than a spinner; stage transitions update within 1s; the log streams, so a stalled stream is itself the signal. Nothing under 1s gets a spinner.

## Responsive behaviour

| Region | 320–479 | 480–767 | 768–1023 | 1024+ |
|---|---|---|---|---|
| Frame | Full-bleed, 16px gutters | 480px centred | 560px centred | 640px, 96px top |
| Title | 22/1.25 | 24 | 24 | 24 (28 on success) |
| Repo row | 64px, name + updated | 56px | 56px | 56px, adds language meta |
| Search | Full width, 44px | 44px | 44px | 44px |
| Primary | Full-width sticky, 16px above safe area | Full-width | Auto | Auto |
| Settings card | Label above value, Change trailing | Same | Same | Three columns |
| Log | Full-bleed, 12px, horizontal scroll | Same | 320px tall | 320px tall |
| Screenshot | 16:9 full width | 480 | 560 | 720 |
| Checklist | Below preview, 1 column | 1 column | 2 columns | Right rail 280px |

Breakpoints are content-driven: the repo row gains a third metadata column only when the name stops truncating, and the checklist moves to a rail when the preview card can hold 720px without squeezing. Capability queries, not device detection: hover reveals nothing essential, and coarse pointers get 44px targets and always-visible row affordances. Keyboard Enter on a focused row selects it, so the mobile-first list stays a keyboard-first list.

## Accessibility

- **Semantics.** One `h1` per step, `<main>`, no landmark soup. Step indicator is an ordered list of three items with `aria-current="step"` and visible text "Step 1 of 3"; the visual bar is decoration. Repo rows are real buttons in a list, each named "acme-site, updated 2 days ago, TypeScript". Build settings are a description list, not fake inputs, until Change opens a labelled field.
- **Keyboard path.** Skip link → h1 → search → repo list (Tab through filtered rows, Enter selects) → project name → three Change buttons → visibility → Back → Deploy → Cancel or Open. No traps; Escape on an inline edit cancels and returns focus to Change.
- **Focus.** On step change, focus the new h1 (`tabindex="-1"`) and announce the step in a polite region. On failure, focus the error heading, not the log. On cancel, return focus to Deploy. Sticky mobile bars never obscure the focused control — scroll padding accounts for them.
- **Announcements.** Stage changes and completion use `role="status"`; failures use `role="alert"`. Log lines are never announced individually. Toasts do not take focus.
- **Contrast and encoding.** Body 4.5:1, muted metadata 4.5:1 (not the usual 3:1 grey), borders 3:1, focus ring 2px with 2px offset at 3:1 in both themes. Status is icon + word + colour: check "Live", cross "Failed", dot "Building".
- **Targets and reflow.** 44×44 touch, 32×32 pointer with ≥8px gaps. Reflows at 320 and 400% zoom with no horizontal page scroll; the log pane is the one documented two-dimensional exception, and its chrome still wraps.
- **Motion and time.** Stage transitions are 120ms opacity, no sliding panels, no confetti, `prefers-reduced-motion` swaps the spinner for static "Working". No timeout during the flow; no countdown; a queued build can be left safely.
- **Test.** VoiceOver/Safari and NVDA/Chrome pass on S1, S2, and the failure state; keyboard-only completion; forced-colors check on focus and status; 200% text.

## Tokens

| Token | Value |
|---|---|
| Type | 12 meta · 13 dense/mono · 14 body · 16 mobile body · 20 section · 24 step title · 28 success title; weights 400/600 only; mono for repo names, commands, URLs, logs |
| Space | 4/8/12/16/24/32/48/64/96; label→field 8, field→field 24, section→section 32 |
| Colour roles | canvas, surface, border, text, muted text, one accent (primary + focus), success, danger, warning. No second accent; hierarchy by luminance |
| Radius | 6 controls · 10 cards · 999 pills |
| Elevation | Borders first; one shadow, used only on the mobile sticky action bar |
| Motion | 120ms micro · 200ms step enter · 0 on log lines |
| Controls | 32 desktop · 44 forms · 48 primary on sign-in |

## Rationale

- `FLOW-01`/`FLOW-11` — activation is the artifact, so there is no tour and no welcome screen; doing is the teaching.
- `FLOW-02`/`FORM-02` — one decision per screen: repo, then deploy approval. Personalisation and naming steps were cut because they ask without changing anything.
- `FLOW-03`/`FLOW-09` — every step has an exit, and returning mid-flow resumes in place.
- `FLOW-05` — "1 of 3" and named build stages are honest progress; no invented percentage.
- `FLOW-06` — the ending is the live URL plus one next step, not a modal.
- `COG-06`/`FORM-06` — detection absorbs complexity: framework, commands, output, and name are inferred and editable.
- `COG-13`/`FLOW-04` — selections and settings survive denial, reload, and back.
- `FBK-05`/`FBK-07` — failures name the failing command, show the evidence, and preserve settings.
- `BTN-01`/`BTN-05` — one primary per screen; Deploy stays enabled and validates, rather than a disabled button hiding the reason.
- `COLOR-03`/`A11Y-01` — status is triple-encoded; muted text clears 4.5:1.
- `SCR-06` — the state table is the design, not an appendix.
- `CRAFT-08` — the confirm screen is one card, one field, one line of consequence.

## What I deliberately left out

- **A welcome screen or product tour.** Nothing to orient to yet; a tour would teach UI while the user is trying to finish a job.
- **Personalisation questions** ("What are you building?", team size). They change no default and no output, so they are pure cost.
- **A project-name form as a step.** Derived from the repo, editable inline where the URL consequence is visible.
- **A separate review screen.** The confirm screen is the review; duplicating it adds a click and teaches nothing.
- **Team invites, billing, plans, custom domains, environment variables.** Deferred to the checklist or settings. None is needed for the first preview, and a card before value is the classic drop-off.
- **A framework chooser.** Detection with a fallback; asking a developer to classify their own repo is a knowledge test the system can pass for them.
- **Deploy-on-push configuration during first run.** Offered immediately after success, where its value is obvious, not before.
- **Confetti, sound, or a celebratory modal.** The preview is the reward; ceremony competes with it.
- **A mobile app, dark-mode-specific design, localisation, or GitLab/Bitbucket.** Out of scope for v1; tokens and layout are built to accommodate them.
- **Fake build percentages.** Stage-level truth is more useful than a bar that lies.

## Residual risks

The GitHub permission screen remains the largest leak; the copy before the redirect and the in-picker grant path are the mitigations, and both need measurement. Monorepo detection will misfire — the Advanced root-directory field is the escape, but the first-run fallback may still look like blame. "Anyone with the link" is stated, not gated; if previews routinely expose private code, the default must become authenticated, which changes the flow's ending and should be tested against real repositories before launch.
