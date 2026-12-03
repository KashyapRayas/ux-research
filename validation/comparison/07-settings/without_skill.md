# Settings for a 40-Person B2B Team — Design Specification

**Status:** Design spec for build
**Scope:** A full settings area covering Profile, Notifications, Members, Billing, API Keys, and Security
**Author:** Senior Product Designer
**Audience:** Product, engineering, and the implementing team

---

## 1. Context

### 1.1 The product and the team

We are designing settings for a B2B SaaS product used by a **40-person team**. That number is the single most important constraint in this document, because 40 is the awkward middle of the spectrum:

- It is **too large** for settings to be a passive "set it and forget it" page. With 40 people there will be ongoing churn (people join, people leave, roles change, seats get recycled), so members management is a *recurring operational task*, not a one-time setup.
- It is **too small** for a dedicated IT administrator or a full admin console. There is no ops team. Settings will be used by a founder, an office manager, a team lead, or whoever "owns the tool" — a person with a day job who touches settings maybe twice a month and needs to be able to do so without training or documentation.
- The person using settings is therefore **an occasional, non-expert administrator**, not a power user. They know the team, not the schema. They will arrive mid-task ("new hire starts Monday," "we got double-charged," "someone leaked a key") and need to complete that task and leave.

This shapes everything below: the design optimizes for **occasional admin tasks completed correctly and safely**, not for daily power use.

### 1.2 The two users of "settings"

There are really two distinct people in this area, and conflating them is the most common settings-design failure:

1. **The individual member** — changes their own profile, notification preferences, password, 2FA. They are permissioned to a narrow slice and should never see admin controls.
2. **The team admin** — manages members, billing, API keys, org-wide security. They are a minority (typically 1–3 people out of 40), and they carry risk: their actions affect everyone and can cost money or break integrations.

The design must make these two experiences feel like one coherent product while keeping them strictly separated in what they expose. A member who wanders into the admin area should see a clear, non-alarming "you don't have access" state — not a broken page, and not hidden navigation that makes them think the product is missing features.

### 1.3 The jobs people actually come to do

We designed against a short list of real tasks rather than abstract sections:

| Job | Who | Frequency | Emotional state |
|---|---|---|---|
| "Add the new hire and give them the right access" | Admin | Monthly-ish | Rushed, wants it right first time |
| "Remove someone who left" (offboarding) | Admin | Monthly-ish | Slightly anxious about security |
| "Change my name / photo / timezone" | Anyone | Rare | Low stakes |
| "Stop emailing me so much / turn on Slack alerts" | Anyone | Occasional | Mild annoyance |
| "Why are we paying this / update the card / get an invoice" | Admin (often finance) | Quarterly | Admin-y, deadline-driven |
| "Create a key for our integration / revoke a leaked key" | Admin or developer | Occasional, urgent when it's a leak | Neutral → panicked |
| "Turn on 2FA for the team / check who has it" | Admin | Rare | Compliance-driven |
| "Change my password because I forgot it" | Anyone | Rare | Frustrated |

Notice that **urgency clusters around API keys and offboarding**, and **money clusters around billing**. Those three areas need the most care with confirmation, clarity, and escape hatches. Profile and notifications can be lighter-weight.

### 1.4 Principles

1. **Task-first, not schema-first.** Group by what people are trying to do, not by database table. "Members" is a task area; "user_roles" is not.
2. **The safe default is the visible default.** Destructive or costly actions are never the primary-styled button, never one click, and never adjacent to a harmless one without separation.
3. **Show the consequence before the commit.** Billing shows the next charge; removing a member shows what they lose; revoking a key shows what will break.
4. **Occasional users need recognition, not recall.** Every page states where you are, what it affects, and what to do next. No reliance on memory of a previous screen.
5. **One source of truth for identity.** A person's name and avatar set in Profile should propagate everywhere (members table, comments, audit log) — settings is not a silo.
6. **Reversibility beats confirmation dialogs.** Where we can offer undo (role changes, notification toggles, member reinstatement within a window) we prefer it to a modal, because modals train people to click through.

### 1.5 Constraints and assumptions

- **Desktop-first, but not desktop-only.** Admins do most settings work at a desk; individual profile/notification edits happen on phones. We design responsive, biasing complexity to larger screens.
- **No SSO assumed at launch.** Many 40-person teams don't have an identity provider yet. Email + password + 2FA is the baseline; SSO is a planned addition (see §10).
- **Self-serve billing.** The team pays by card, monthly or annual. Invoicing exists but enterprise procurement is out of scope.
- **Roles are simple.** Three roles: **Owner**, **Admin**, **Member**. (Rationale in §4.2.) More granular permissions are a known future need, deliberately deferred.
- **Audit log exists as a surface but is linked, not re-built here.** Security references it; it is its own page.

---

## 2. Information Architecture

### 2.1 Model

Settings is a **top-level destination** in the product's primary navigation (not buried under an avatar menu as the only route — though the avatar menu also links here). It opens into a two-level structure:

```
Settings
├── Personal
│   ├── Profile
│   └── Notifications
└── Team  (admin only — see §4)
    ├── Members
    ├── Billing
    ├── API Keys
    └── Security
```

Two groups: **Personal** (about me) and **Team** (about the org). This split is the backbone of the IA. It answers the member-vs-admin question structurally: a Member sees only the Personal group; an Admin sees both, with Team visually separated.

### 2.2 Why six sections and not more

The brief names six things: profile, notifications, members, billing, API keys, security. We keep exactly those six as top-level sections. We resisted splitting "Security" into "Password / 2FA / Sessions / SSO" as separate nav items because:

- Each would be a thin page the occasional admin visits once, and a long nav of thin pages is harder to scan than one well-sectioned page.
- Security is a *topic* people think about holistically ("is our account locked down?"), so a single page with clear sub-sections answers that mental question better than four nav entries.

Similarly, "Members" absorbs invitations and role management rather than having a separate "Invitations" page — an invitation is just a member in a pending state, and splitting them forces admins to check two places to answer "who's on the team?"

### 2.3 Navigation behavior

- **Left rail (desktop):** persistent, grouped under "Personal" and "Team" headings. The current section is highlighted with a left accent bar and weight change, not color alone.
- **Section is a real route.** `/settings/profile`, `/settings/billing`, etc. Deep-linkable, back-button-correct, and each team-scoped route includes the team identifier so a user in multiple teams isn't ambiguous.
- **Direct links from context.** The avatar menu links to Profile; a "Manage billing" prompt in a paywall banner links to Billing; a failed API call surface links to API Keys. Settings is reachable where the need arises.
- **No nested tabs beyond one level.** Members does not have sub-tabs; pending invitations are shown inline (see §6.3). Depth is capped so nobody gets lost.

### 2.4 Permission gating in the IA

- **Members** see: Profile, Notifications. Full stop.
- **Admins and Owners** see: all six.
- **Owner** is a superset of Admin, with two exclusive powers: transferring ownership and deleting the team. These live inside Billing/Security respectively but are only rendered for the Owner.
- Navigation items the user can't access are **not shown** to them (rather than shown-disabled), because a disabled nav item with no explanation is worse than absence. The exception: a Member who follows a deep link to an admin route gets an explicit access-denied page (§7.4) rather than a 404, so shared links don't look broken.

### 2.5 URL and state conventions

- Settings routes are team-scoped: `/{team}/settings/{section}`.
- Unsaved changes are reflected in the URL only where a section is genuinely a multi-step flow (API key creation uses a modal, not a route). Otherwise forms save explicitly (§5.2) and the URL stays clean.
- Returning to a section restores scroll position and any open inline panel within the session, but does not persist draft edits across sessions (see §10 for why).

---

## 3. Layout

### 3.1 Desktop (≥1024px) — the primary canvas

```
┌──────────────────────────────────────────────────────────────────────┐
│  Product chrome: logo · nav · … · [avatar ▾]                          │
├───────────────┬──────────────────────────────────────────────────────┤
│  Settings     │  Page header                                          │
│               │    H1  Notifications                                  │
│  PERSONAL     │    Supporting line: what this page controls           │
│  ▸ Profile    │                                                       │
│    Notifi…    │  ┌────────────────────────────────────────────────┐  │
│               │  │  Content: sections, each with a heading,       │  │
│  TEAM         │  │  one-line description, and its control(s).     │  │
│    Members    │  │                                                │  │
│    Billing    │  │  …                                             │  │
│    API Keys   │  └────────────────────────────────────────────────┘  │
│    Security   │                                                       │
│               │  [ sticky footer action bar when dirty ]              │
└───────────────┴──────────────────────────────────────────────────────┘
```

- **Left rail:** ~240px fixed. Sticky, independently scrollable if it ever overflows. Group labels in small caps/muted; items 40px tall for comfortable targeting.
- **Content column:** max-width **~720px** for form-heavy sections (Profile, Notifications, Security). This is the readability and "one thing at a time" constraint — settings are read, not scanned in bulk.
- **Wide sections** (Members table, Billing history, API keys) may use up to **~960px** because tabular data needs room. The content column is therefore *per-section*, not global — a subtle but important flexibility.
- **Right margin is intentionally generous.** Centering a 720px column inside a ~1100px area reads as calm and deliberate; stretching to full width reads as a raw admin tool.
- **No cards-within-cards.** Sections are separated by whitespace and a light divider, with a single border or very subtle elevation where a section genuinely needs to read as a unit (e.g., a billing plan summary). Avoid the "everything is a floating card" look — it fragments scanning and adds visual noise with no hierarchy benefit.

### 3.2 Vertical rhythm of a section

Every settings section uses the same internal anatomy, so users learn the pattern once:

1. **Section heading** (H2) — short noun phrase.
2. **Description** — one sentence: what this controls and, where relevant, who it affects. Plain language, no jargon.
3. **Control(s)** — the actual fields/toggles/table.
4. **Local action / helper** — e.g., "Reset to default," or inline validation.
5. **Divider** to the next section.

Where a section's change has an org-wide effect (e.g., "Require 2FA for all members"), the section heading carries a small **"Affects everyone"** tag so the scope is visible *before* interaction, not after.

### 3.3 Where the save button lives

Two patterns, chosen per section by the nature of the data:

- **Explicit save with a sticky action bar** (Profile, Notifications, Security toggles): editing marks the form dirty; a bottom action bar slides up with **Save** (primary) and **Discard** (text). This prevents accidental half-saves and gives a clear "done" moment. The bar is sticky to the viewport bottom of the content area so it's reachable without scrolling back.
- **Immediate/optimistic** (single toggles where the effect is obvious and reversible, e.g., a notification channel switch): the toggle saves on change, shows a brief inline "Saved" acknowledgment, and offers an undo toast for ~5 seconds. We do *not* mix this with a save bar on the same page — one section, one save model.

### 3.4 Mobile (<768px)

- Left rail collapses; the six sections become a **settings index** — either a segmented control for Personal, or a list of rows that drill into each section. Grouped list ("Personal" / "Team") is preferred over a horizontal scroll of tabs, since six items won't fit and horizontal-scroll discoverability is poor.
- Page header persists with a back affordance to the settings index.
- Content becomes single column, full-bleed with 16px gutters.
- Tables become **stacked list rows**: Members renders as a list of person cards (name, email, role chip, overflow menu) rather than a horizontally scrolling table. No horizontal scroll on primary data — ever.
- Sticky save bar becomes a full-width bottom bar respecting safe-area insets.

### 3.5 Tablet (768–1023px)

Left rail becomes a collapsible rail or an icon+label narrow rail; content uses a single comfortable column up to ~640px. Tables may remain tabular until they genuinely crowd, then fall back to the mobile stacking.

---

## 4. Roles, permissions, and the gating model

### 4.1 Why three roles

40 people, no IT department. More roles (e.g., "Billing Manager," "Developer," "Viewer") create a matrix nobody maintains and an admin who can't remember who can do what. Three roles map to the three real questions: *Who ultimately owns this? (Owner) · Who runs it? (Admin) · Who uses it? (Member)*.

| Capability | Owner | Admin | Member |
|---|:--:|:--:|:--:|
| Edit own profile & notifications | ✓ | ✓ | ✓ |
| Invite / remove members | ✓ | ✓ | — |
| Change member roles (below Owner) | ✓ | ✓ | — |
| Manage billing & payment method | ✓ | ✓ | — |
| Create / revoke API keys | ✓ | ✓ | — |
| Configure security (2FA policy, sessions) | ✓ | ✓ | — |
| Transfer ownership | ✓ | — | — |
| Delete team | ✓ | — | — |

### 4.2 Guardrails baked into the model

- **At least one Owner must always exist.** The UI prevents demoting or removing the last Owner; the option is disabled with an explanation ("You're the only owner — transfer ownership first").
- **Admins cannot remove or demote an Owner.** They also cannot promote anyone to Owner (that's a transfer, Owner-only).
- **Members cannot see Team nav at all.** Deep links yield the access-denied page.
- **Role changes are reversible in-session** (toast with undo) and always audit-logged.

---

## 5. Key components (shared across sections)

These primitives recur; defining them once keeps the six sections coherent.

### 5.1 The section block

Heading + description + optional scope tag + control. Uniform spacing (32px between sections, 12px heading-to-description, 16px description-to-control). This is the atom of every page.

### 5.2 Form field

- Label above the field (never placeholder-as-label).
- Optional helper text below, muted, one line.
- Required fields marked; optional fields marked "optional" (choose one convention and apply it — we mark optional, since most settings fields are required).
- Inline validation on blur, not on every keystroke. Error text replaces helper text in the error color, paired with an icon.
- Character counters where a limit exists (e.g., team name), turning amber near the limit.

### 5.3 Toggle (switch)

For binary settings with immediate effect. Always accompanied by a label and, where the effect isn't self-evident, a one-line explanation of what "on" means. Never used for choices with more than two meaningful states (use radio/select). Optimistic save + undo toast.

### 5.4 Select / dropdown

For role assignment, notification frequency, timezone. Native-feeling, keyboard operable, shows current value. Role selects show a one-line description of the role in the menu so an occasional admin doesn't have to guess what "Admin" implies.

### 5.5 Role chip

Pill showing Owner / Admin / Member with distinct but restrained styling (Owner has a subtle accent; Admin neutral-strong; Member quiet). Color is never the only signal — the label text carries the meaning.

### 5.6 Data table (Members, API keys, invoices)

- Header row with sortable columns where useful (Members: name, role, status; invoices: date, amount).
- Row-level actions in a trailing overflow menu (⋯) to keep rows calm; the single most common action (e.g., "Copy key ID") may be a direct icon button.
- Row hover reveals actions; but actions remain reachable by keyboard focus (not hover-only).
- Empty, loading, and error states defined per table (§7).

### 5.7 Confirmation dialog

Reserved for **destructive or costly** actions only: remove member, revoke API key, delete team, transfer ownership. Structure:

- Title stating the action in plain words ("Remove Priya Shah from the team?").
- Body stating the **consequence** and **what is/isn't recoverable** ("They'll lose access immediately. Their data stays with the team. You can re-invite them later.").
- For high-severity actions (revoke key, delete team), require **typing the resource name** to confirm, and/or show the list of what will break.
- Destructive button is **not** the default focus and is styled with the danger color; Cancel is the safe default.

### 5.8 Toast / inline acknowledgment

Used for optimistic saves, undo affordances, and copy-to-clipboard confirmations. Bottom-left on desktop, above the safe area on mobile. Never the *only* confirmation for a destructive irreversible action (those use dialogs with consequences spelled out).

### 5.9 Banner

For page-level states: payment failure, trial ending, security recommendation ("2FA is off for 30 of 40 members"). Banner sits at the top of the relevant section, uses semantic color, and always contains the action to resolve it. Dismissible only when dismissal is genuinely safe (recommendations), never for "payment failed."

---

## 6. Section-by-section specification

### 6.1 Profile (Personal)

**Purpose:** the member's own identity, as it appears to teammates.

**Sections, top to bottom:**
1. **Photo & name** — avatar upload (with a generated default if none; initials on a color derived from user ID), display name, and a note that "this is how you appear to your team."
2. **Contact** — email (editable; changing it triggers a verification email and the change doesn't take effect until verified — critical anti-takeover behavior). A secondary "notification email" is *not* offered; we keep one email to avoid the classic "which address gets the invoice?" confusion (see §9).
3. **Preferences** — timezone (auto-detected, overridable) and language/locale. These affect notification timing and date formats, so their effect is stated.
4. **Danger-free zone** — nothing destructive lives here (account deletion is a separate, Owner/account-level concern, out of scope per §10).

**Behavior:** explicit Save / Discard bar. Avatar upload validates type/size inline, shows a crop step, and previews before save. Email change shows a persistent "pending verification" state on the field until confirmed.

**States:** default; validating; saving; saved (toast); upload error; email-pending-verification.

### 6.2 Notifications (Personal)

**Purpose:** control what reaches the member, and where.

**Structure:** a matrix is tempting but wrong for 40 people — a full event × channel grid is overwhelming. Instead: **grouped rows by channel category**, each row a toggle per channel.

Recommended shape: rows = notification types (e.g., "Mentions & replies," "Assignments," "Team activity digest," "Billing & account alerts"), columns = channels (In-app, Email, Slack — Slack shown only if connected). Each cell is a checkbox/switch.

Reduce the matrix's cost with:
- **Presets at top:** "Everything / Important only / Digest only / Mute all" as one-click starting points, with the grid below reflecting the choice and remaining individually adjustable. Occasional users get a fast path; power users get granularity.
- **A mandatory floor:** billing/security-critical alerts (payment failure, key revoked, 2FA changes) are always sent by email and shown as **locked-on** with an explanation. You cannot mute your own security alarms.
- **Quiet hours** as a single optional control (start/end + timezone echo) rather than per-channel scheduling.

**Behavior:** optimistic per-toggle save with undo toast. Preset selection applies immediately with a summary line ("We turned off 9 of 14 email notifications").

**States:** default; Slack-not-connected (column hidden with a "Connect Slack" link); saved; preset applied; error on save (revert toggle + toast).

### 6.3 Members (Team, admin)

**Purpose:** the operational core — see who's on the team, invite, change roles, remove, and manage pending invitations.

**Layout:**
- **Header actions:** "Invite members" (primary), a search field, and a role filter (All / Owner / Admin / Member / Pending).
- **Summary strip:** "38 active · 2 pending · 3 admins" — instant accountability answer for "who's here and what's the shape of the team."
- **Table rows:** Avatar + name + email · Role (chip + inline select for admins) · Status (Active / Invited · resent X ago / Suspended if applicable) · Last active (relative) · ⋯ menu.
- **Pending invitations** appear as rows in the same table with a distinct **"Invited"** status and a "Resend" / "Cancel" action, rather than a separate section. This makes "who's not actually here yet" impossible to miss.

**Invite flow:** a modal or slide-over supporting **multiple email addresses at once** (a 40-person team adds people in batches), a role selector (default Member), and an optional personal message. On submit: validation per address, a clear "3 invitations sent, 1 address already a member" summary.

**Role change:** inline select in the row. Changing role shows a brief inline confirmation of the consequence ("Now an Admin — can manage billing and members") and is undoable via toast. Owner row's role select is disabled with a tooltip explaining ownership transfer.

**Removal:** ⋯ → "Remove from team" → confirmation dialog naming the person, stating what they lose (access immediately) and what's retained (their content stays with the team; they can be re-invited), with a typed-name confirm only if they're an Admin (higher blast radius). Removing is the danger action, right-aligned, never primary.

**States:** loading skeleton rows · empty ("No one yet — invite your first teammate") · search-no-results · row-level role-updating · invite success/partial/failure · permission-denied variant for non-admins (they don't see Members at all, but deep links resolve to the denied page).

### 6.4 Billing (Team, admin)

**Purpose:** understand cost, update payment, get invoices, change plan.

**Layout, top to bottom:**
1. **Current plan card** — plan name, price, billing interval (monthly/annual) with the annual saving stated, seats used vs. included ("38 of 40 seats"), and **next charge** ("$X on Jan 1, 2026") prominently. The next-charge line is the single most-asked billing question; it should be unmissable.
2. **Payment method** — card brand + last 4 + expiry, "Update" and "Add backup method." No full card numbers ever displayed.
3. **Billing history / invoices** — table of date · amount · status (Paid / Failed / Refunded) · "Download PDF." Failed payments are highlighted and actionable.
4. **Plan & seats** — change plan (upgrade/downgrade) and manage seat count. Downgrade below current active members is blocked with a clear explanation and a link to Members, because silently removing people is unacceptable.
5. **Billing contact** — who receives invoices/receipts (often finance, not the admin). Editable email + name.

**Behavior:** payment method update uses a secure hosted field; never display or accept raw card data in our own inputs. Plan changes show a **before/after cost summary** and proration note before confirming. Any change that increases cost requires an explicit confirm; decreases are lighter.

**States:** trial (days left + "add payment method") · active · past-due (persistent non-dismissible banner + retry CTA) · canceled-but-active-until-period-end · canceled-expired (read-only, reactivate CTA) · no payment method.

**Guardrail:** Billing is visible to Admins, but the Owner-only actions (ownership transfer, team deletion) are grouped at the bottom under a clearly separated "Danger zone," visually distinct, so an admin scanning for the invoice button isn't one misclick from deleting the company.

### 6.5 API Keys (Team, admin)

**Purpose:** create, view, and revoke programmatic credentials for integrations.

**Framing that reduces fear:** a one-line explainer at top — "Keys let other systems act as your team. Treat them like passwords." Most admins encountering this page are either setting up an integration or responding to a leak; the copy should serve both.

**List:**
- Columns: **Name** (human label, e.g., "Zapier – support triage") · **Key prefix** (first 6–8 chars + … , never the full secret) · **Created by** · **Last used** (relative, or "Never") · **Scope** (if scoped) · ⋯.
- "Last used" is deliberately surfaced: it's how an admin spots a stale or suspicious key.
- Rows are calm; the primary explore action is "Create key."

**Create flow (critical):**
1. Modal: name (required), scope/permissions (default least-privilege; explain each), optional expiry.
2. On create: the **full secret is shown exactly once**, with a copy button, a clear warning ("You won't be able to see this again"), and guidance to store it in a secret manager. The reveal is the moment of highest risk of loss, so the copy affordance and the warning are prominent.
3. Confirmation requires an explicit "I've copied it" acknowledgment before the modal closes, to prevent the classic "I closed it and lost the key" support ticket.

**Revoke:** ⋯ → "Revoke key" → dialog stating **what will break** ("Any integration using this key will stop working immediately") and, if we know last-used integrations, naming them. Revocation is immediate and irreversible; this is the one place a typed confirmation ("revoke") is justified. A "Rotate" option (create new + schedule old for expiry) is offered as the safer alternative where feasible.

**States:** empty ("No API keys yet — create one to connect an integration") · list · creating · secret-revealed (one-time) · revoked (row shows Revoked status briefly, then moves to a collapsed "Revoked" group or is filtered out) · last-used-never warning chip.

### 6.6 Security (Team, admin + personal sub-section)

**Purpose:** make the account hard to break into and give admins visibility/control over team security posture.

This page mixes **personal** security actions and **team-wide** security policy, so it is explicitly split into two labeled groups: **"Your security"** and **"Team security."** The split prevents a member accidentally changing org-wide policy and an admin confusing their own 2FA with the team requirement.

**Your security (everyone):**
1. **Password** — "Change password" launching a flow that requires current password; strength guidance; a "sign out other sessions" option after change.
2. **Two-factor authentication** — status, enable/disable (disable requires re-auth + warning), recovery codes (view/regenerate, shown once).
3. **Active sessions** — list of devices with location, last active, current session marked; "Sign out" per session and "Sign out everywhere."

**Team security (admins):**
1. **Require 2FA** — toggle enforcing 2FA for all members. Turning it on shows the impact ("12 members don't have 2FA yet; they'll be prompted at next sign-in and have 7 days to comply") and is **not** retroactively punitive — no lockouts mid-work. Scope tag "Affects everyone" is mandatory here.
2. **Session policy** — session timeout / "require re-login after N days," with a plain-language description and a sensible default called out.
3. **Password policy** — minimum length (we favor length over complexity; explain why in helper text), optional breach-list check. Keep this light — over-engineered password rules frustrate 40-person teams without real security gain.
4. **Access review shortcut** — a line linking to Members with "3 admins · review access" so security and membership stay connected.
5. **Audit log** — link out (not rebuilt here): "See who changed what" → audit log page.

**Behavior:** "Your security" saves immediately per action (these are discrete actions, not form fields). "Team security" toggles use explicit save + consequence preview because they affect everyone.

**States:** 2FA off/on/pending-enrollment · recovery codes shown-once modal · session list empty (unlikely) / many · policy-change preview · requirement in effect with compliance progress ("28 of 40 enrolled").

---

## 7. States (global)

Settings is mostly static data, but the failure modes matter because admins interpret ambiguity as "the tool is broken."

### 7.1 Loading
Skeleton placeholders that match final layout (rows for tables, fields for forms). No spinners over content that already has shape. Page header renders immediately so the user knows where they are.

### 7.2 Empty
Each empty state names the next action and offers it as a button: "No API keys yet" → "Create key." Empty states are never just "Nothing here." Members empty is rare (only a brand-new team) but must exist.

### 7.3 Error
- **Field-level:** inline, on blur, specific ("Enter a valid email" not "Invalid input").
- **Save failure:** non-destructive, reverts optimistic changes if immediate-save, keeps form dirty if explicit-save, and shows a retry. Never silently swallow.
- **Load failure:** a section-level error with retry, leaving the rest of the page usable where possible.

### 7.4 Permission denied
For a Member deep-linking into a Team route: a calm, full-page state — "You don't have access to this." + explanation of who to ask (list the Owners/Admins by name, which is far more useful than "contact your administrator") + "Back to settings." No scary error styling.

### 7.5 Offline / slow network
Optimistic saves show a "Saving…" state and, on failure, an explicit "Couldn't save — retry." We do not pretend a save succeeded when it didn't; for billing and security this would be dangerous.

### 7.6 Success / acknowledgment
Every save has visible acknowledgment: toast for immediate saves, a "Saved" state on the sticky bar for explicit saves that then resets the dirty state. A silent save is a bug in perception.

---

## 8. Responsive behavior (summary)

| Breakpoint | Rail | Content | Tables | Save bar |
|---|---|---|---|---|
| ≥1024 | Persistent 240px rail | 720px (forms) / 960px (tables) | Full table | Sticky bottom of content |
| 768–1023 | Narrow/collapsible rail | Single column ≤640px | Table until crowded, then stacked | Sticky bottom |
| <768 | Collapsed to settings index list | Full-width, 16px gutters | Stacked person/key/invoice rows | Full-width bottom bar, safe-area aware |

Additional: modals become full-screen sheets below 640px; the notification matrix collapses to per-type expandable rows (channel checkboxes stack under each type) rather than a scrolling grid; the API key one-time reveal stays a focused full-screen sheet on mobile so the copy button and warning are unmissable.

---

## 9. Accessibility

Target **WCAG 2.1 AA**, with specific attention to settings' real-world failure modes:

- **Semantics:** real landmarks (`nav`, `main`, `header`), one `h1` per page, headings in order; settings rail is a `nav` with an `aria-label="Settings"`; the current item uses `aria-current="page"`. Form sections are grouped with `fieldset`/`legend` or `role="group"` with accessible names.
- **Labels & help:** every input has a programmatic label; helper and error text are associated via `aria-describedby`; errors announced via `aria-live="polite"`. Required/optional state is programmatic, not color-only.
- **Keyboard:** all controls reachable and operable in logical order; the rail is tabbable; row overflow menus open via Enter/Space and trap focus while open; dialogs trap focus, return focus to the trigger on close, and close on Escape (but Escape does not bypass a typed-confirmation dialog silently — it cancels, which is safe).
- **Focus visibility:** a clearly visible focus ring on every interactive element, including toggles and table row actions (which must not be hover-only).
- **Color & contrast:** text and UI controls meet 4.5:1 / 3:1; status (Active/Pending/Revoked, success/error) is conveyed by **text + icon**, never color alone — important because role chips and key status rely on restrained color.
- **Motion:** respect `prefers-reduced-motion`; the sticky bar slide-up and toasts become instant fades.
- **Touch targets:** ≥44px on touch for toggles, row menus, and the invite button.
- **Screen-reader announcements:** toasts wrapped in a polite live region; the "secret shown once" and recovery-codes reveals are announced and the copy button has an accessible name including what it copies.
- **Time limits:** none on settings; the 7-day 2FA compliance window is communicated, not enforced as a hard lockout without warning.
- **Zoom/reflow:** usable at 200% zoom and 320px width without horizontal scrolling of primary content.

---

## 10. What I deliberately left out (and why)

Explicit exclusions, each with rationale, so the team knows these were decisions rather than oversights:

1. **Granular/custom permissions (RBAC builder).** Three fixed roles cover a 40-person team. A permission matrix is a maintenance burden and a support vector at this size. Revisit if teams routinely need "can bill but not invite."
2. **SSO / SAML / SCIM provisioning.** Real need for larger or regulated orgs, but most 40-person teams lack an IdP. Security page reserves space and the IA allows an "SSO" subsection later; not built now. Directory sync especially is premature.
3. **Account/team deletion as a full flow.** Team deletion exists as an Owner-only danger-zone action with typed confirmation, but the multi-step "export your data, wait 30 days, confirm by email" lifecycle is out of scope for this pass. Flagged as a dependency before launch.
4. **Notification event × channel full matrix as the default view.** Presets + grouped types beat a 30×3 grid for occasional users. The underlying model supports granularity, but we don't foreground it.
5. **Per-seat cost preview inside Members.** Tempting to show "$X/mo" next to each invitee, but it duplicates Billing, creates rounding confusion, and clutters the core table. Billing owns money; Members owns people. A single line linking to Billing seats is the compromise.
6. **Usage analytics / spend dashboards.** Billing shows the bill, not usage trends. That's a separate analytics surface.
7. **Integrations marketplace or connected-apps directory.** API Keys covers credentials; a full OAuth app directory is a different product area.
8. **Draft autosave across sessions.** Persisting unsaved settings edits invites stale drafts and "why did my password field repopulate" bugs. Explicit save is clearer and safer for security/billing fields.
9. **Profile social features** (pronouns beyond an optional free-text field, custom status, bio). Keep identity minimal: photo, name, email, timezone, locale. Anything more is scope creep with accessibility and moderation cost.
10. **In-page audit log.** Security links out to a dedicated audit page rather than embedding a partial log — an embedded log invites "is this everything?" confusion.
11. **Theme/appearance settings.** Often bolted onto Settings; better handled as a product-level preference if needed, and not part of this brief's six areas.
12. **Bulk CSV member import.** Valuable at 40+ and a common ask, but invitation-by-email-in-batches covers the realistic onboarding rhythm. Noted as a fast-follow.
13. **Webhooks / developer console.** Adjacent to API keys but a distinct developer surface; out of scope.

---

## 11. Open questions for the team

- Does the 40-person team commonly belong to **multiple teams/workspaces**? If yes, the team switcher must live in the settings header and URLs must always carry team context (already assumed).
- Who actually receives **invoices** — is it reliably different from the admin? If rarely, the "billing contact" field could be demoted to avoid confusion.
- Is **SSO** a near-term sales requirement? If so, Security's layout should reserve a first-class subsection now rather than bolt it in later.
- Do we have **last-used integration metadata** for API keys? If not, the "what will break" copy on revoke must soften to a generic warning.

---

## 12. Definition of done (design acceptance)

- A first-time admin can add a member, change their role, and remove a member without external documentation, using only the Members page.
- An admin can answer "what am I paying and when is the next charge?" from Billing in under 10 seconds.
- Creating an API key cannot result in a lost secret without an explicit acknowledgment; revoking one states what breaks.
- A Member never sees a Team section, and a deep link to one produces a calm, explanatory denied state.
- Every destructive action is (a) not the primary button, (b) preceded by a consequence statement, and (c) either undoable or explicitly confirmed.
- All six sections pass keyboard-only navigation and screen-reader smoke tests; contrast and status-not-by-color checks pass.
- Every page has defined loading, empty, error, and permission states, and no save is silent.
