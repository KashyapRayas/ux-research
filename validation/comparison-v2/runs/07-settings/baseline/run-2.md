# Settings — Design Specification

## 1. Context

**Product:** A B2B SaaS workspace used by a 40-person company. Settings is a low-frequency, high-consequence surface: most visits are short errands ("turn off that email", "add a teammate", "rotate a leaked key"), while a few are high-stakes ("change the plan", "revoke SSO").

**Who is in settings**

| Role | Typical person | What they come for |
|---|---|---|
| Member (~34) | Individual contributor | Profile, notifications |
| Admin (3–4) | Ops lead, team leads | Members, security policy, API keys |
| Owner (1) | Founder / finance owner | Billing, plan, ownership transfer |

**Core problems to solve**

1. **Two different products under one roof.** Personal preferences and company-wide administration look alike but have different audiences, risk levels, and save semantics. Mixing them makes members feel lost and admins feel under-protected.
2. **Destructive actions are one stray click away.** Removing a member, rotating a key, and cancelling a plan sit beside toggles.
3. **Role changes are invisible.** A demoted admin may still see cached admin UI.
4. **Billing and seats are coupled.** Adding members in *Members* changes the number in *Billing*; the UI must tell that story once.

**Design principle:** every screen answers three questions in the first viewport — *Where am I? Whose setting is this? What happens if I change it?*

---

## 2. Information architecture

Two top-level scopes, separated in the navigation, not just by heading:

**Your settings (everyone)**
- Profile
- Notifications

**Workspace settings (Admin/Owner, section-by-section)**
- Members
- Billing *(Owner + Billing admin)*
- API keys
- Security

**Rules**

- Personal items always appear first and are always available; they are the reason a member ever opens this page.
- Workspace items render as **disabled with a "Admin only" tooltip** for members rather than disappearing. Visible-but-locked teaches the org model; a vanishing menu looks like a bug. Exception: **Billing** is hidden entirely for members — surfacing a locked billing tab invites "why can't I see the bill?" support tickets.
- One URL per section (`/settings/profile`, `/settings/members`). Deep links are how support tickets, onboarding emails, and docs point people into settings. Sections are not tabs that reset state.
- Order within workspace: **Members → Billing → API keys → Security**. People first, money second, credentials third, policy last. This matches frequency, not alphabetical order.

**Deliberate non-goal:** no settings search at launch. Six sections fit on one screen; search adds a result-list surface that must be maintained and makes the nav feel like it has failed. Revisit above ~12 sections.

---

## 3. Layout

Desktop (≥1200px): a three-part shell inside the app chrome.

```
┌──────────────────────────────────────────────────────────────┐
│  App header: workspace switcher · search · help · avatar      │
├───────────────┬──────────────────────────────────────────────┤
│ Settings      │  Members                        [Invite people]│
│               │  Manage who can access Acme and what they can do│
│ YOUR SETTINGS │  ──────────────────────────────────────────────│
│  Profile      │                                              │
│  Notifications│  ┌ filter / search ─────────────────────────┐ │
│               │  │  Table: member · role · status · last active│
│ WORKSPACE     │  └───────────────────────────────────────────┘ │
│  Members   3  │                                              │
│  Billing      │                                              │
│  API keys     │                                              │
│  Security     │                                              │
└───────────────┴──────────────────────────────────────────────┘
```

- **Nav:** 232px fixed, sticky, independently scrollable. Group labels are small caps and not focusable. Each item is an icon + text. The active item is a filled pill with `aria-current="page"`; it is not distinguished by colour alone.
- **Content:** max-width 760px for forms, 960px for tables. Forms don't stretch to 1400px — long label–control distances break scanning.
- **Page header:** title, one-line purpose statement, one primary action max. Never two competing primaries.
- **Section rhythm:** related fields grouped into cards with a short heading and, where needed, a sentence of consequence ("Members will be signed out immediately"). Cards are for grouping, not decoration.
- **Save model, applied per section:**
  - *Profile / Notifications:* autosave on change, with an inline "Saved" tick and an **Undo** toast for 8s. Toggles are not a form; a Save button implies the change didn't happen yet.
  - *Members / Billing / API keys / Security:* explicit primary save or modal confirm. These are consequential and often multi-field; a sticky action bar appears at the bottom of the content when the form is dirty, showing "Unsaved changes · Discard · Save".
  - Never mix both models on one screen.

**Billing extra layout:** a two-column band at the top — plan card (name, seat count, renewal date, "Change plan") beside a payment-method card — then usage/seat stepper, then invoices table. Financial summary first, receipts later.

**API keys extra layout:** table with name, prefix (`sk_live_4f2a…`), scopes, created, last used, creator, and a row menu. The full secret is never shown after creation.

---

## 4. Key components

**Shell**
- `SettingsNav` — grouped, role-aware, badge for pending invites ("Members 3").
- `SettingsPageHeader` — title, description, primary action slot.
- `StickyActionBar` — dirty-state only; also the mobile save affordance.

**Forms**
- `FormRow` — label, optional hint, control, inline error, optional "why we ask" disclosure. Label is always visible; placeholders are never labels.
- `TextField`, `Select`, `Toggle` (switch semantics, immediate save), `RadioCardGroup` (notification digest frequency).
- `DangerZone` — bottom of each admin section, visually separated by a rule and a caption, containing actions like "Transfer ownership" and "Delete workspace".

**Members**
- `MemberTable` — avatar/name/email, role select, status chip (Active, Invited, Suspended), last active, row menu. Sortable by name and role; filter by role and status.
- `RoleSelect` — inline, but changing a role opens a compact confirm popover stating exactly what changes ("Ana loses access to billing and API keys"). Disabled for the last owner.
- `InviteDialog` — email (multi-entry chips), role, optional message; shows "You'll be billed for 2 additional seats ($X/mo)" before submit.
- `PendingInviteRow` — resend and revoke, with expiry date.
- `BulkBar` — appears on selection: change role, suspend, remove.

**Billing**
- `PlanCard` — plan, price per seat, seats used vs included, renewal date, "Change plan".
- `SeatStepper` — increase applies immediately with prorated cost shown; decrease only takes effect at renewal, and the UI says so.
- `PaymentMethodCard` — brand + last four, expiry, "Update".
- `InvoiceTable` — date, amount, status, download. Empty state for a brand-new workspace.
- `CancelPlanFlow` — multi-step: reason, what you lose (data retention, SSO), type workspace name to confirm.

**API keys**
- `ApiKeyTable` + `CreateKeyDialog` (name, scopes checklist with "read-only" default, expiry: 30/90/365 days or never with a warning).
- `SecretRevealPanel` — shown once, copy button, "This is the only time you'll see this key", confirmation checkbox before dismiss.
- `RevokeKeyConfirm` — names the key and lists integrations that used it last, where known.

**Security**
- `TwoFactorCard` — org policy (optional / required), enforcement status and count of members not yet enrolled.
- `SsoCard` — provider, domain, status; configure and test-connection actions.
- `SessionPolicyCard` — idle timeout, session length.
- `IpAllowlist` — list with add/remove.
- `AuditLogTable` — actor, action, target, timestamp; read-only, paginated, filterable by actor/action.
- `ActiveSessionsList` (personal-adjacent, placed under Security for admins; members see their own via Profile) — device, location, last active, revoke.

---

## 5. States

**Global**
- *Loading:* skeleton matching final layout (nav labels, header, table rows) — no spinner-only pages, no layout jump.
- *Error:* section-level error card with retry, preserving nav so the user can leave.
- *Permission denied:* full-page explanation with "Request access" that emails an owner, and a link back. Not a bare 403.
- *Role changed mid-session:* the moment the server rejects an admin action, replace the section with a "Your role changed" notice and refresh nav. Do not leave stale controls clickable.

**Members**
- Empty (solo workspace): invite prompt, no empty table.
- >200 members: server-side pagination and search; never render all.
- Invite pending / expired / accepted.
- Over seat limit: banner "You're using 42 of 40 seats" with "Add seats" and "Remove members".
- Last owner: role select disabled with explanation.

**Billing**
- No payment method (trial): card prompts setup, invoices empty.
- Past due: persistent, dismissible-per-session banner; plan actions still work; "Update payment" is the primary.
- Downgrade with too many seats: blocking dialog listing who must be removed.
- Invoice generating: row shows pending, no dead download link.

**API keys**
- No keys: explain what keys are for and one "Create key" button.
- Key expiring soon (≤7 days): inline warning chip.
- Key revoked: row remains for 30 days, greyed, labelled "Revoked", so audit trails survive.
- Creation failure: dialog stays open, scopes preserved, error at top.

**Security**
- SSO not configured (default), misconfigured (test failed with reason), enforced.
- Members not enrolled in 2FA: count + "Remind" action; enforcement blocked until all enroll, or a stated grace deadline.
- No audit events yet: "Changes will appear here."

**Forms**
- Validation: on blur for format, on submit for required; error summary at top of the form with links to fields; focus moves to summary.
- Saving: button busy state, controls disabled, no double submit.
- Success: toast plus an inline persistent confirmation for irreversible changes.
- Offline: banner, save disabled, no silent loss of edits.

---

## 6. Responsive behaviour

- **≥1200px:** persistent sidebar, 760/960px content, sticky action bar at content bottom.
- **768–1199px:** nav collapses to a compact rail (icons with tooltips) at tablet widths, or a "Settings" dropdown in the header; content goes full width with 32px gutters.
- **<768px:** nav becomes a list → detail pattern. `/settings` is an index of sections grouped by scope; selecting one pushes a detail view with a back chevron labelled "Settings". The active section is the page title. Primary actions move to a sticky bottom bar; dialogs become full-height sheets with a visible Cancel. Tables reflow to stacked cards: name and role first, secondary metadata collapsed under a "Details" disclosure. Horizontal scrolling tables are avoided for anything a user must act on.
- **Touch:** all targets ≥44×44px. Row menus become explicit buttons, not hover reveals.
- **Zoom/reflow:** usable at 200% zoom and 320px width without horizontal scroll.

---

## 7. Accessibility

- **Structure:** one `<main>`, one `<h1>` per section, `<nav aria-label="Settings">` with grouped lists; section headings nest correctly (h1 → h2 → h3).
- **Navigation:** `aria-current="page"` on the active item; focus is moved to the `<h1>` after navigation and the page title is announced. Back navigation restores focus to the previously chosen nav item.
- **Forms:** every control has a programmatic label; hints and errors wired via `aria-describedby`; errors announced in a live region and mirrored in a focusable summary. Required fields marked in text, not with a red asterisk alone.
- **Toggles:** `role="switch"` with `aria-checked`; the label describes the setting, not the action ("Email digests", not "Turn on").
- **Tables:** real `<table>` with `<th scope>`; sortable headers expose `aria-sort`; the bulk bar announces selection count. Row actions have accessible names including the member/key ("Actions for Ana Ruiz").
- **Colour and contrast:** WCAG 2.2 AA minimum; role and status chips carry text, never colour only; focus ring ≥3:1 against both background and control, visible on all interactive elements.
- **Motion:** no essential information conveyed by animation; respect `prefers-reduced-motion`.
- **Timeouts:** session expiry warns before sign-out and preserves unsaved work.
- **Screen-reader dialogs:** focus trapped, `aria-modal`, labelled by title, Escape closes, focus returns to the trigger. Destructive confirmations read the object name and consequence.
- **Plain language:** the "what happens" sentence is part of the accessible description, not a tooltip only.

---

## 8. Deliberately left out

| Left out | Why |
|---|---|
| Settings search | Six sections; search implies a nav that can't be scanned and adds an empty-results state. Revisit at ~12 sections. |
| Custom roles / granular permissions | 40-person teams overwhelmingly run on three roles. A permission matrix is a product of its own and would dominate this page. |
| SCIM provisioning, HRIS sync | Enterprise-tier need; belongs in a later Security sub-page with its own setup flow. |
| Per-project notification preferences | Notifications here are account/workspace-level. Project-level control belongs in each project, closer to the trigger. |
| Integrations directory | Different mental model ("connect things") and a large surface; it deserves its own top-level app area, not a settings tab. |
| Member profile pages / admin editing of a member's profile | Members own their profile. Admins get role, status, and access — not someone's job title or avatar. |
| API key usage analytics, rotation reminders scheduling | Key *management* is in scope; key *observability* is a monitoring feature and would turn this table into a dashboard. |
| Theme, language, timezone, date format | Real needs, but bundling them into this spec dilutes the six required sections. They belong in Profile → Preferences as a follow-up, not invented here. |
| Multi-workspace switcher and cross-workspace settings | The brief is one 40-person team. The switcher lives in the app header, not settings; duplicating it here creates ambiguity about what "workspace" a change applies to. |
| Billing plan comparison / upgrade marketing | The settings page should let you change plan, not sell you one. A pricing grid inside settings competes with the task and dates quickly. |
| Full audit export, SIEM streaming, data residency | Security-adjacent but each is a substantial feature. The audit *log* is in scope; its export and infrastructure story is not. |
| Onboarding checklist / "finish setting up" nudge | Tempting, but settings should be credible, not a growth surface. Setup guidance belongs in the empty states of each section. |
| Bulk CSV member import | Useful at 40 seats only once; adds parsing, error-reporting, and role-mapping UI. Invite-by-email plus bulk paste covers the real case. |

**Open questions worth resolving before build:** (1) Should billing be visible to a "Billing admin" role distinct from Owner? (2) Does the plan meter seats by invited or accepted members? (3) What is the 2FA enforcement grace period? (4) Should API key creation require 2FA step-up for admins? Each changes copy and states above, not the architecture.
