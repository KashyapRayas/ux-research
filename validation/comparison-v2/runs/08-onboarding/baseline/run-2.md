# First-Run Onboarding — Design Specification

**Product:** a hosted preview/deploy tool (working name *Harbor*, placeholder).
**Scope:** the first session, from landing to a live preview URL on the user's own repository. No billing, no team setup.

---

## 1. Context

### Who arrives
A developer who has been told (colleague, README, PR comment, a talk) that this tool "deploys your repo in a minute." They are evaluating, not committing. They have a specific repository in mind. They are technically literate, allergic to marketing copy, and will abandon at the first sign of a form, a sales call, or a spinner with no explanation.

Most will arrive on desktop, signed into GitHub in the same browser. A meaningful minority arrive on mobile from a link in Slack — usually not to complete setup, but to see whether it's worth opening later. Design for the desktop path; make mobile honest rather than pretending it's the same experience.

### The one job
**Get a live URL for the user's real code, on screen, in under two minutes.**
Everything else — projects, seats, domains, env vars — is post-value and belongs after the first success.

Onboarding is not a tour. It is not a setup wizard. It is a single value event with the minimum ceremony around it. Every element that does not move a developer toward their own preview is a candidate for deletion.

### Success definition
- **p50 time-to-preview ≤ 90s**, p90 ≤ 3 min (wall clock, landing → live URL).
- **Auth → preview completion ≥ 55%** of sessions that start the GitHub flow.
- **Deploy success on first attempt ≥ 80%** for detected frameworks.
- **7-day activation:** user has a second deploy or has enabled PR previews.

Instrumented events: `onboarding_view`, `auth_start`, `auth_denied`, `install_requested`, `repo_selected`, `settings_opened`, `deploy_start`, `deploy_success`, `deploy_fail` (with reason class), `preview_opened`, `pr_previews_enabled`.

---

## 2. The four decisions that shape the flow

1. **GitHub is the identity.** No email field, no password, no name. The account is required anyway for repository access; a second identity system is pure friction. "Continue with GitHub" is the only primary action on the first screen.
2. **Pick a repo before configuring anything.** Configuration is guessed and hidden. Asking a developer to describe their build before they've seen a result inverts the trust order: they want proof, then control.
3. **Deploy on defaults, in place.** One click from the repo picker to a running build. No redirect to a dashboard, no "we'll email you when it's ready." The result lands where the work happened.
4. **Failure is a first-class screen, not an error toast.** For developer tools, the build failure is the most common real outcome of a first attempt. It must teach, diagnose, and offer recovery inline.

### Explicitly rejected
A carousel of feature slides; a "tell us about your team" form; deploying a sample repository; a fake progress percentage; a five-step wizard with a stepper that implies paperwork.

---

## 3. Flow

```
Entry ──▶ [A] Connect ──▶ [B] Choose repo ──▶ [C] Deploy ──▶ Result
                                  │                            ├─ Live
                                  └─ Build settings (collapsed) └─ Failed
```

**Entry variants.** Marketing CTA, docs quickstart, a PR comment link, and GitHub Marketplace listing all resolve to A. Marketplace entry may arrive mid-install; if an installation already exists, A is skipped. If a user is already signed in with an installation, go straight to B.

**A — Connect.** Headline, one sentence of what happens next, `Continue with GitHub`. Before the GitHub consent screen, a single line sets expectations for what is being requested and why, because the GitHub permission screen is the highest-friction moment in the funnel. Use a GitHub App installation (fine-grained, short-lived tokens, selected repositories by default) rather than a broad OAuth `repo` scope. Two hops — install, then authorize — are acceptable; a scary consent screen is not.

**B — Choose repository.** Searchable list of accessible repos, sorted by recently pushed, with visibility, last-push age, and a detected-framework chip. Default branch pre-selected. Build settings collapsed; if opened, values are detected and editable, plus root directory for monorepos. Primary action: `Deploy preview`.

**C — Deploy.** Streaming build status and log. Elapsed time, current phase, and a link to the full log. Copy states that leaving the tab is safe — the build continues and the result is waiting in the dashboard. No email required, no ETA invented.

**Result — Live.** Preview URL, copy and open actions, commit and build metadata, and a short next-step list. One primary action: `Open preview`.

**Result — Failed.** Cause line, a short error excerpt, a most-likely-cause hint, and recovery: edit settings, view log, retry.

---

## 4. Screen structure

Minimal chrome: wordmark, a `Docs` link, and `Need help?`. No sidebar, no top nav, no account menu. A slim three-step rail (`Connect · Choose · Deploy`) sits above the card; it collapses to "Step 2 of 3" below 600px and disappears entirely on success, because a completed checklist is noise.

Single centered column, 560–640px, 8pt spacing scale, 16px body / 15px UI, one accent color used only for the primary button and focus rings.

**A — Connect**
```
              Harbor
      Deploy your first preview
  Connect GitHub, pick a repository, get a
  live URL. Usually under two minutes.

      [  Continue with GitHub  ]
      Read-only access to the repositories
      you choose. Revoke anytime.

  Using GitLab or Bitbucket?  →
```

**B — Choose repository**
```
  Connect · [Choose] · Deploy

  Choose a repository
  We'll build and deploy the default branch.

  [ Search 214 repositories            / ]

  ▸ acme/storefront     Private   2h ago   Next.js
  ▸ acme/api            Private   1d ago   Node
  ▸ acme/docs           Public    3d ago   Static

  ▸ Build settings                    Auto-detected
      Framework   Next.js
      Build       npm run build
      Output      .next
      Root        /

  [ Deploy preview ]
  Builds run in an isolated environment; your
  code is not stored after the build.
```

**C — Deploy / Result**
```
  Building your preview
  acme/storefront · main · 1f3c2a
  ●  Installing dependencies…            00:18
     [ Show build log ]
  You can close this tab — the build keeps running.

  ─── success ───────────────────────────

  Your preview is live
  storefront-git-main-acme.harbor.app
  [ Copy link ]  [ Open preview ]

  Built in 41s · 1f3c2a · main

  Preview every pull request      →
  Invite a teammate               →
  Add a custom domain             →
```

On ≥1024px the success state becomes a split view: details on the left, a device-framed live embed on the right with desktop/mobile toggle. The embed is best-effort — arbitrary sites commonly block framing via `X-Frame-Options`/CSP. Attempt the embed, and on failure or 4s timeout replace it with a captured screenshot and a prominent `Open preview`. Never show a broken frame.

---

## 5. Copy direction

Voice: terse, technical, confident. A good README, not a landing page. No exclamation marks, no emoji, no "Awesome!", no "Let's get you set up." Sentence case. Buttons are verbs naming the outcome.

| Moment | Copy |
|---|---|
| A headline | Deploy your first preview |
| A sub | Connect GitHub, pick a repository, get a live URL. Usually under two minutes. |
| A button | Continue with GitHub |
| A trust line | Read-only access to the repositories you choose. Revoke anytime. |
| B empty repo list | No repositories available. If you installed Harbor on selected repositories, add one. → *Adjust repository access* |
| B primary | Deploy preview |
| C building | Building your preview |
| C phase | Installing dependencies… |
| C reassurance | You can close this tab — the build keeps running. |
| Success | Your preview is live |
| Failure headline | Build failed |
| Failure body | Next.js build exited with code 1 after 38s. |
| Failure hint | This is usually a missing environment variable or a lockfile mismatch. |
| Failure actions | Edit build settings · View log · Retry |

Never write "Something went wrong." Errors state cause and next action, and never blame the user.

---

## 6. States

**Auth.** Idle · popup/pending · popup blocked (fall back to full-page redirect) · denied · cancelled · signed into the wrong GitHub account (offer switch) · org requires SSO · install pending org-admin approval (show who was asked, when, what happens next) · installation exists but no repo selected.

**Repository list.** Loading skeleton (6 rows, no layout shift) · loaded · empty because of install scope · no search results · fetch error with retry · >1000 repos (server-side search, virtualized list) · archived or read-only repo (disable with reason) · repo already attached to an existing project (offer *Open existing project*).

**Deploy.** Queued · cloning · installing · building · uploading · live · failed · cancelled · timed out (>10 min, offer support) · network lost mid-build (state is server-owned; reconnect and resync) · session expired · rate limited · duplicate deploy on the same commit (link to in-flight run).

**Build config.** Framework detected with high confidence (silent) · low confidence (show chip "Detected: Vite — not right?" with one-click change) · none detected (fall back to `Other`, ask only for build command and output directory, with an example) · build fails on missing env var (surface the variable name, not a generic error).

**Returning user.** Already onboarded → skip to dashboard, no flash of onboarding.

---

## 7. Responsive behavior

- **≥1024px:** 640px card centered; success split view; log panel 320px tall, fixed, with an "auto-follow" toggle that disengages on manual scroll.
- **600–1023px:** single column; success embed below the details at 16:9.
- **<600px:** full-width with 20px gutters; sticky bottom primary action; repo rows collapse to name + framework, metadata wraps to a second line; log becomes a bottom sheet; success embed replaced by a screenshot and one large `Open preview` (iframes of third-party sites are unreliable and heavy on mobile). Step rail becomes "Step 2 of 3". Reflow must hold at 320px with no horizontal scroll.

---

## 8. Accessibility

WCAG 2.2 AA, verified keyboard-only and with VoiceOver and NVDA.

- On each step change, move focus to the new `h1` and announce the transition once. Do not trap focus in the card.
- Deploy status uses `role="status"` with `aria-live="polite"` at the phase level only. The streaming log is **not** a live region — it would narrate every line; expose it as a labelled, scrollable `log` region with a manual "announce updates" toggle.
- Repo picker is a real combobox: `aria-expanded`, `aria-activedescendant`, arrow/Home/End navigation, `/` to focus, Escape to clear. No div-soup pseudo-listbox.
- Status is never color alone: icon + text label for queued/building/live/failed. Contrast ≥4.5:1 for text, ≥3:1 for UI and focus rings.
- Focus must not be obscured by the sticky mobile footer; scroll-padding accounts for it.
- Respect `prefers-reduced-motion`: no shimmer, no confetti, no animated checkmark.
- Targets ≥24×24px; 200% zoom and 320px reflow without loss. No time limits on any step. Log text is selectable and downloadable. Copy that says "click" says "select" instead. Decorative logo is `aria-hidden` with a real text wordmark.

---

## 9. What I deliberately left out

- **Account creation.** No email, password, name, or company field. GitHub is the account.
- **A sample repository.** Deploying a demo teaches nothing and hides the integration risk that determines whether the tool works for them.
- **Team, seats, billing, plan selection.** No trial countdown before value. Pricing is post-preview.
- **A product tour, tooltip walkthrough, or feature checklist.**
- **Email capture and marketing consent.** Transactional mail only, and only where the flow requires it (org approval).
- **Env var management, custom domains, and monorepo configuration** beyond root directory. Each is a post-success task, surfaced as a quiet next step.
- **Fake progress percentage and ETA.** Phase names and elapsed time only.
- **Confirm dialogs** for deploy or retry — both are reversible and cheap.
- **A theme switcher, a "how did you hear about us" field, and any onboarding survey.**
- **A CLI onboarding path.** Important and likely higher-converting for this audience, but a separate surface with its own spec; it should share the same deploy engine and the same result model.

---

## 10. Risks and open questions

- **Two-hop GitHub install** may cost more than the permission clarity gains. Test a single-hop OAuth variant against it.
- **Monorepo users** are the most likely first-attempt failure. Consider detecting workspace roots and offering them inline rather than in collapsed settings.
- **Mobile is a dead end today.** Decide whether to show a "send this to your laptop" handoff instead of a half-working flow.
- **Org-admin approval** can stall a session indefinitely. Confirm the notification path actually reaches the requester.
- Does a first-time visitor understand "preview" before connecting? If not, one line of framing belongs on A — and only one.
