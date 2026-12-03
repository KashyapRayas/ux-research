# Settings — 40-person B2B team

**Mode:** Generate · **Zoom:** Z4 screen (Z3 regions, Z2 components) · **Domains:** interaction, content, state, accessibility

This is a specification, not a critique. No artifact existed, so nothing here was tested in a browser, with a screen reader, or at real data volumes. Contrast values below are calculated from the stated tokens; behavioral claims are build requirements with acceptance tests, not observations.

---

## Job & context

### Product and user assumptions

A B2B SaaS workspace used by a 40-person company (design studio, agency, or product team). The workspace has projects, files, comments, and a small API. Settings is a rare, deliberate destination — not a daily workspace. The existing app shell has a 56px top bar and a 244px left navigation; Settings replaces only the content region.

| Role | Count | What they can do in Settings | Typical visit |
|---|---|---|---|
| **Owner** | 1 (Dana) | Everything, including billing, ownership transfer, workspace deletion | Plan changes, annual review, incident response |
| **Admin** | 3 | Members, API keys, security policy, billing read-only | On/offboarding, key rotation, access review |
| **Member** | 36 | Own profile, notifications, own sign-in and sessions; member directory read-only | Name change, notification tuning, 2FA setup |

**Data assumptions used throughout:** 40 members (38 active, 2 invited), 42 seats, 2 seats available; plan is $12 per assigned seat/month with the next invoice on 1 Jan 2027; 7 API keys, one expiring in 6 days; SSO configured with Okta but not enforced; workspace-wide 2FA is not yet required, and 7 members have not enrolled.

### Jobs

The page must make these verb-first jobs trivial:

1. **Change how I appear** — name, photo, title, timezone, language.
2. **Tune what interrupts me** — choose category × channel, quiet hours, digest.
3. **Onboard or offboard a teammate** — invite, change role, suspend, remove, restore.
4. **Pay and prove it** — see plan, update payment, download invoices, change billing details.
5. **Issue and revoke machine credentials** — create scoped keys, reveal once, rotate, revoke.
6. **Control access** — change my password/2FA/sessions; enforce SSO, 2FA, and session length for everyone.

### Stakes and reversibility

| Action | Stakes | Reversibility | Design consequence |
|---|---|---|---|
| Edit profile | Low | Reversible | Explicit save, inline validation |
| Notification toggle | Low | Reversible | Instant apply + rollback |
| Invite member | Medium | Reversible (revoke invite) | Dialog, seat check |
| Change role | Medium-high | Reversible with undo | Confirm + undo |
| Remove member | High | Recoverable within 10s; sessions revoked immediately | Confirm naming consequences + undo |
| Revoke API key | High | Irreversible; integrations break | Confirm; typed name for write keys |
| Change plan / payment | High | Mostly reversible at period end | Confirmation with proration/date |
| Delete workspace | Critical | 30-day recovery via support | Typed workspace name + re-authentication |
| Enforce 2FA / SSO | High | Reversible but can lock people out | Confirmation with grace period and break-glass owner |

### Success metrics

- Owner changes billing email in **under 30 seconds** without opening a help doc.
- Admin invites a member in **under 20 seconds**; zero invites sent to the wrong role.
- **Zero** accidental destructive actions per 1,000 admin sessions; every destructive action names its object and consequence.
- **100%** of tasks completable keyboard-only; zero critical axe violations; 4.5:1 text and 3:1 UI contrast in both themes.
- Support tickets containing "where do I change…" fall by half after launch.

### Constraints and non-goals

- Desktop-first; mobile must still support profile edits, notification tuning, invoice download, and 2FA setup.
- React + existing design system; tokens below are semantic and must map to the system, not hard-coded per page.
- Light and dark themes; +40% text expansion; RTL support.
- No new backend concepts: roles are Owner/Admin/Member; no custom roles or granular permissions in v1.
- SSO setup, plan comparison, and full audit-log search are separate flows; this page links to them or exposes summaries.

---

## Structure

### Page contracts

| Page | Scope | Roles | Primary action | Save model | Destructive actions |
|---|---|---|---|---|---|
| **Profile** | You | All | `Save changes` (sticky bar, only when dirty) | Explicit save | None |
| **Notifications** | You | All | None | Instant per control | None; security email cannot be disabled |
| **Members** | Workspace | All view; Admin/Owner manage | `Invite people` | Action-based | Remove, suspend, bulk remove |
| **Billing** | Workspace | Owner manage; Admin read-only; Member denied | `Manage plan` (Owner only) | Explicit for billing details; confirmed for plan/payment | Cancel subscription, delete workspace |
| **API keys** | Workspace | Admin/Owner | `Create key` | Action-based / dialog | Revoke key |
| **Security** | You + Workspace | All personal; Admin/Owner policy | None page-level; `Save changes` in policy bar | Personal actions immediate; policy explicit | Sign out all members, disable SSO |

### Shell at 1440px

```
┌ top bar 56 ─────────────────────────────────────────────────────────────┐
│ Acme Studio ▾        Search / ⌘K          Help   Bell   Avatar           │
├────────────┬────────────────┬───────────────────────────────────────────┤
│ app nav    │ Settings rail  │ page header  (24 top / 24 bottom)          │
│ 244        │ 208            │ H1 24/600    description 14/400   [action] │
│            │ ← Back to app  │                                           │
│            │                │ section heading 16/600                    │
│            │ ACCOUNT        │ row label 14/600      control 320–400     │
│            │ Profile        │ help 12/400                               │
│            │ Notifications  │                                           │
│            │                │ section gap 48                            │
│            │ WORKSPACE      │                                           │
│            │ Members        │                                           │
│            │ Billing        │                                           │
│            │ API keys       │                                           │
│            │ Security       │                                           │
│            │                │ [ sticky save bar 64 when dirty ]          │
└────────────┴────────────────┴───────────────────────────────────────────┘
```

- **App nav 244px** (existing) · **settings rail 208px** · **content max 680px** (form 640px) · **outer gutter 32px** at ≥1280, 24px at 900–1279, 16px below 600.
- Content is **left-aligned** against the rail, not centered in the remaining viewport. At 1920px the extra space stays on the right; the content does not stretch.
- The settings rail has a **visible `← Back to app` link at the top**, then two groups: `ACCOUNT` (Profile, Notifications) and `WORKSPACE` (Members, Billing, API keys, Security). Group labels: 12px/600, `--text-muted`, 8px above items, 24px between groups. Items: 32px high, 8px apart, 16px icon, 13–14px label. Active item: `--accent-subtle` fill, 2px left bar in `--accent`, 600 weight, `aria-current="page"`.
- **Two levels only:** rail → section. No tabs, no third-level settings pages. Every section is addressable at `/settings/{profile|notifications|members|billing|api-keys|security}`; `/settings` redirects to `/settings/profile`. Back/forward restores the section and any table filters encoded in the URL.
- Page header: h1 24/600, one-line description 14/400 max 65ch, primary action top-right on desktop. Header height is content-driven, target 56–72px, separated from the first section by 24px.
- Section rhythm: section heading 16/600 with 8px description; groups separated by 48px; rows 56px minimum (64px for two-line rows); 1px row dividers inside a group; **no card around every row**. Cards only for the plan summary and one-time API secret.
- Danger zones: 64px gap + 1px rule + 16/600 danger heading, last on the page, never adjacent to Save.
- Explicit-save sections guard route changes while dirty; `Discard` asks for confirmation only when values actually changed. Instant-save controls never show a save bar.

### Profile

**Header:** “Profile” · “How you appear to your team. Changes apply only to your account.” · no header button; Save lives in the sticky bar.

| Region | Content | Spec |
|---|---|---|
| Photo | 64px avatar, `Upload photo` secondary, `Remove` ghost | JPG/PNG/WebP ≤2MB, square crop preview, 256×256 minimum. Initials fallback. Remove is disabled when no custom photo, with reason. |
| Full name | Single text input, 400px | Required, 1–80 chars. One field, not first/last — avoids i18n assumptions. |
| Job title | Text input | Optional, ≤80 chars. Placeholder “e.g. Product designer” is an example, not a label. |
| Email | Read-only value + `Verified` badge + `Change email` | Change opens 480px dialog: new email, current password or SSO re-auth, warning that the old address stays active until verification. Pending banner: “Verification sent to maya@… The change applies after it is confirmed.” |
| Timezone | Searchable select | IANA zones; defaults from browser; helper shows current local time: “Current time: 14:32 GMT+1.” Used for deadlines and digests. |
| Language | Select | Account-only; helper “Applies to this account, not the workspace.” |

**Save model:** explicit. The save bar appears when the form is dirty: left “Unsaved changes”, right `Discard` (ghost) and `Save changes` (primary). Submit validates all fields, shows a summary above the first field, focuses the first invalid field, and preserves every value. Success replaces the bar with an inline check + “Saved” beside the title for 30 seconds; a polite live region announces “Profile saved.” No toast.

**Read-only state:** if SCIM/SSO owns name, title, or email, the field renders as text with a lock icon and the line “Managed by Okta. Contact your IT admin to change this.” Do not show a disabled input that looks editable.

### Notifications

**Header:** “Notifications” · “Choose what reaches you, and where. These settings don’t change what your teammates receive.” · no primary.

**Delivery section**
- **Email digest:** select `Instant` / `Daily at 09:00` / `Weekly on Monday` / `Off`. Default `Daily at 09:00`. Helper: “Sent at 09:00 in your profile timezone. Security, billing, assignments, and mentions are always sent immediately. The digest batches team activity and product news.”
- **Quiet hours:** switch, default off. When on: `From` and `To` time selects, timezone label, helper “Push notifications are held during these hours. Security alerts ignore quiet hours.”
- **Push status:** “This browser is registered” with a `Send test` link, or “Push isn’t available in this browser” (text, not a dead toggle).

**Category matrix** (a real table ≥768px; cards below):

| Category | Description | In-app | Email | Push |
|---|---|---|---|---|
| Assignments and requests | Someone assigns you work or asks for review | On (fixed) | Switch, default On | Switch, default On |
| Mentions and replies | You’re mentioned or someone replies to you | On (fixed) | Switch, default On | Switch, default On |
| Team activity | Members join, leave, or change roles | On (fixed) | Switch, default Off | Switch, default Off |
| Billing and plan | Payment failures, plan changes, seat limits | On (fixed) | **Required** for Owner/Admin with billing access | Switch, default Off |
| Security alerts | New sign-ins, password/2FA changes, API key created/revoked | On (fixed) | **Required** — lock icon + “Required for account security” | Switch, default On |
| Product news and tips | Occasional product updates | Not delivered in-app; appears in “What’s new” | Switch, default **Off** | Switch, default **Off** |

Rules:
- “On (fixed)” is rendered as a check + `On` text, **not** a disabled switch. A disabled control with no explanation is a defect; a fixed value with a reason is honest. Product news is kept out of the notification inbox entirely; it lives in “What’s new.”
- The Billing row is hidden for Members. Security email is never toggleable.
- Every switch has an accessible name that includes category and channel: “Email notifications for Mentions and replies”.
- **Save model:** instant. Toggle moves immediately, row shows a 16px inline spinner for the request, then a check for 2 seconds. Page-level status at the top-right of the content: `Saving…` / `All changes saved` / `Couldn’t save`.
- **Failure:** revert the switch, keep focus on it, show an inline message under the row: “Couldn’t save this change. Check your connection and try again.” with `Retry`. Announce assertively. Never leave the switch in a state the server did not accept.
- **Offline:** banner under the header: “You’re offline. Notification changes can’t be saved until you reconnect.” The matrix is disabled via `aria-disabled` with the banner as the reason; navigation still works.
- No `Pause all notifications`. Quiet hours plus category toggles cover the need; a global pause would let people miss billing or security notices.

### Members

**Header:** “Members” · “38 active · 2 invited · 40 of 42 seats used” · primary `Invite people` (Admin/Owner). The seat count links to Billing for Owners; for Admins it opens a small popover: “2 seats available. Only the owner can add seats.”

**Toolbar:** search 240px (“Search name or email”, 200ms debounce), Role filter (`All roles` / Owner / Admin / Member), Status filter (`All` / Active / Invited / Suspended), `Clear filters` when any filter is active. URL state: `?q=&role=&status=&sort=&page=`.

**Table** (≥900px), 50 rows per page default so all 40 fit on one page:

| # | Column | Spec |
|---|---|---|
| 1 | Checkbox | 16px; header tri-state; `aria-label="Select Maya Chen"`; shift-click range |
| 2 | Member | Avatar 32px + name 14/600 + email 12/400 muted; whole cell links to the member detail drawer |
| 3 | Role | Owner badge (not editable here); Admin/Member select for Admin/Owner that opens the confirmation dialog rather than changing on selection; the Admin menu offers Admin/Member only, and Owner transfer is Owner-only on the Owner row; plain text for Members |
| 4 | Status | `Active` / `Invited` / `Suspended` with icon + text + color; invited shows “Expires in 6 days” |
| 5 | Last active | Relative (“2 hours ago”), exact timestamp in tooltip; “Never” for invited |
| 6 | Actions | 32px `⋯` menu, 44px hit area; always in DOM for keyboard, visible on hover/focus |

Rows 56px, header 40px sticky, cell padding 12px/16px, no zebra striping, hover `--surface-sunken`, selected `--accent-subtle` + checkbox. Bulk bar replaces the toolbar when rows are selected: “3 selected” + `Change role` / `Resend invites` / `Remove` + `Clear`. Destructive item separated at the far right and never the default focus.

**Member detail drawer** (400px, preserves the table): avatar, name, email, role, status, joined date, last active, and — for Admin/Owner only — 2FA status. Actions mirror the row menu. Members see the same identity fields without role controls or security fields. One drawer level only; no nested drawers.

**Bulk actions:** `Change role` uses the role dialog with a count and one target role; `Remove` uses the same consequence copy with a count and a name list; `Resend invites` is available only when every selected row is Invited. Bulk actions never include the Owner. On mobile, the bulk bar replaces the sticky `Invite people` bar while selection is active — the two never stack.

**Role change:** 480px dialog. Shows the target name, current role, new role, and a one-line description: Owner “Full control, including billing and deletion. Exactly one.” Admin “Manage members, API keys, security policy, and view billing.” Member “Use the workspace and manage their own account.” Confirm button repeats the role (“Make Admin”). Success: inline update + undo toast 8s. Promoting to Owner requires typed confirmation of the member’s email and re-authentication; the current owner becomes Admin.

**Owner protections:** the Owner row has no Remove or Suspend action, is excluded from bulk selection, and cannot be acted on by Admins. Ownership must be transferred first. This prevents a workspace with no owner.

**Invite:** 560px dialog. Email chips input (paste comma/space/newline separated; validate per chip), role select default `Member`, optional message ≤500 chars, `Send invites`. Checks: invalid email, already a member, pending invite, seat limit. Seat-limit state replaces the footer with: “All 42 seats are in use. Add seats in Billing to invite more people.” Owner gets `Add seats`; Admin gets `Request seats` (notifies the Owner). Invites expire in 7 days; `Resend` and `Copy invite link` live in the row menu.

**Remove:** 480px confirm titled “Remove Maya Chen?” Body lists consequences: “Maya loses access immediately. Her sessions are revoked. 3 projects she owns will transfer to you. Her API keys are workspace keys and are not affected.” If she owns projects, a required reassignment select appears. Primary `Remove member` (danger); Cancel is initial focus. After removal, a 10s undo toast: “Maya Chen removed. Undo.” Undo restores membership but **not** sessions; the toast must say “She’ll need to sign in again.” Bulk removal uses the same dialog with a count and a name list, never “Are you sure?”.

**Suspend access:** row action for incidents. 480px confirm: “Suspend Maya Chen? She’s signed out now and can’t sign in until restored. Her data and membership stay.” Status becomes Suspended; `Restore access` in the row menu; after restore she must sign in again. This is the correct tool for a suspected compromised account; removal is for offboarding.

**States:** first-run owner-only empty state (“You’re the only member. Invite your team.” + `Invite people` + example invite link); filtered empty (“No members match ‘finance’. Clear filters.”); invites-empty (“No pending invites.”); loading = 8 skeleton rows; partial = “Showing 25 of 40” + pagination; error = banner “Couldn’t load members. Retry.” with search/filter preserved; offline = last-loaded rows with banner “Showing saved data from 14:12. Actions are unavailable.”

### Billing

**Header:** “Billing” · “Plan, payment, and invoices for Acme Studio.” · primary `Manage plan` for the Owner; no primary for Admin.

**Conditional banner (top):**
- Past due: danger banner “Payment failed on 1 Dec. Update the payment method before 8 Dec to avoid suspension.” + `Update payment method`.
- Trial ending: warning banner “Your trial ends in 6 days. Add a payment method to keep access.” + `Add payment method`.
- Canceled pending end: neutral banner “Your plan ends on 31 Jan 2027. You can reactivate until then.”
- Banner actions are secondary (outline); the header’s `Manage plan` stays the only filled primary on the page. Past-due and security banners are not dismissible; informational trial/canceled banners may be dismissed for the session.

**Plan card** (one card, 1px border, 16px padding, no shadow):
- Plan name `Business`, “$12 per assigned seat / month”, “40 assigned seats (38 active, 2 invited)”.
- “Next invoice $480 on 1 Jan 2027” with the amount in tabular numerals.
- Owner-only `Manage plan` in the header links to plan selection. No duplicate “View details”; the card already answers plan, price, seats, and next invoice.

**Billing details** (explicit save; one form):
- Billing email (required, validated), Tax ID / VAT (optional, format hint by country), Billing address (street, city, postal, country). `Save billing details` is a **secondary** button so the header’s `Manage plan` remains the page’s only filled primary; `Discard` ghost. Success: inline “Billing details saved” + polite announcement. If the email changed: “Saved. Confirm the new address from the email we sent; invoices stay at the old address until then.”

**Payment method** (separate from the form):
- Row: card brand + `•••• 4242`, expiry 08/28, `Update` (Owner). Opens a 480px secure hosted-fields dialog; never collect card numbers in the page. On success: inline “Payment method updated” and the masked row updates. On failure: dialog stays open, input preserved, specific decline message.
- Admin sees the masked row with “Only the owner can change payment details.” No edit control.

**Invoices** (6 rows, `Show all invoices` expands inline with a year filter — no third-level page):
- Columns: Date, Invoice number, Amount (right-aligned, tabular), Status (`Paid` / `Failed` / `Refunded`), Download (PDF icon + accessible label “Download invoice INV-2026-012”).
- Empty: “No invoices yet. Your first invoice appears after your trial ends on 12 Dec.” Error: row-level “Download failed. Retry.” keeps the list.

**Danger zone** (64px separation, rule, danger heading):
- `Cancel subscription` — 480px dialog names the plan, the end date, and what happens: access continues until 31 Jan 2027, data retained 30 days, and invoice history plus the audit export remain available until then. Primary `Cancel subscription`, secondary `Keep plan` (initial focus). Never “Delete”.
- `Delete workspace` — Owner only. Typed workspace name + re-authentication. Body: “This deletes all projects, files, comments, API keys, and member accounts. Recovery is possible for 30 days through support; after that it is permanent.” The primary stays enabled and validates the typed name on submit, showing an inline error rather than a disabled button; danger styling only in this dialog.

**Permission states:** Owner full; Admin read-only plan/invoices with masked payment and no billing-detail form; Member denied page: “Billing is managed by the workspace owner, Dana Whitfield. Ask Dana if you need an invoice or receipt.” + `Copy request`. Do not expose amounts or card details to Members.

### API keys

**Header:** “API keys” · “Workspace keys authenticate scripts and integrations. Treat them like passwords.” · primary `Create key` (Admin/Owner).

**Table** (≥900px; cards below):

| Column | Spec |
|---|---|
| Name | 14/600; optional description not in v1 |
| Key | Monospace prefix only, e.g. `sk_live_4f2a…`; never the full secret; `dir="ltr"` even in RTL |
| Scopes | Text summary: `Read` / `Read, Write` / `Read, Write, Members, Webhooks` + `+N`; tooltip lists all |
| Created | Date, 12/400 |
| Last used | Relative; “Never” in muted text; exact on tooltip |
| Expires | Date + `Expiring soon` warning when ≤14 days; “Never” for no expiry |
| Status | `Active` / `Expiring soon` / `Expired` / `Revoked`, icon + text + color |
| Actions | 32px `⋯`, 44px hit area: Rename, Rotate, Revoke |

**Create key** — 560px dialog:
- Name (required, ≤60, helper “e.g. CI deploy”).
- Scopes: checkboxes with descriptions. `Read workspace data` checked by default. `Write workspace data`, `Read members`, `Manage webhooks` unchecked. Helper: “Start with the least access the integration needs.” If Write is checked, an inline warning appears: “Write keys can create, change, and delete workspace data.”
- Expiry: `30 days` / `90 days` (default) / `365 days` / `Never`. Helper: “Shorter is safer. Use Never only for long-lived integrations.” Choosing Never shows a warning but is allowed for Admins.
- `Create key` primary. Disabled is not used for validation; submit validates and focuses the first error.

**One-time secret reveal** (replaces the dialog body; cannot be reopened):
- Heading “Copy your key now”; body “This is the only time the full key is shown.”
- Key in a 13px monospace block, selectable, `Copy key` button 44px high. Do **not** auto-copy.
- Primary `I’ve stored it`; closing via Escape or X triggers a confirm: “You haven’t copied this key. It can’t be shown again.” with `Copy key` and `Close anyway`.
- Announce assertively: “API key created. Copy it now; it will not be shown again.” Focus moves to `Copy key`. Never put the key in a URL, toast, analytics event, or log.

**Rotate:** 480px dialog explains “A new key with the same scopes is created now. The old key keeps working for 24 hours, then expires. Update your integration in that window.” Confirm `Rotate key`; the new secret reveal follows. This is the safe replacement path.

**Revoke:** 480px dialog names the key and prefix: “Revoke `CI deploy` (`sk_live_4f2a…`)? Any integration using it stops working immediately. This can’t be undone.” For keys with Write or Manage scopes, require typing the key name; read-only keys use a simple confirm. If it is the last active key, add “This is your last active key. All API integrations will stop.” Revoking the last active write-scoped key requires re-authentication. Primary `Revoke key` (danger), Cancel initial focus.

**Empty:** “No API keys yet. Create a key for CI, scripts, or integrations.” + `Create key` + `Read API docs` + a one-line example: “Send it as `Authorization: Bearer sk_live_…`.” Loading = 5 skeleton rows. Error = “Couldn’t load keys. Retry.” Partial = “Showing 12 keys” when >10. Pagination above 50 keys, 50 per page; sort by created date descending. No search in v1 — 7–20 keys is scannable, and search would add a toolbar for a rare task.

**Permission:** Members see a denied state: “API keys are managed by workspace admins. Ask Dana Whitfield or an admin if you need access.” No key names, prefixes, or counts. Deep links show this state, not a 404.

### Security

**Header:** “Security” · “Your sign-in and the access rules for everyone in Acme Studio.” · no page-level primary.

The page has three regions with explicit scope labels. This is the one page that spans scopes, so the labels are mandatory, not decorative. Anchors `/settings/security#sign-in`, `#workspace`, and `#activity` let support link to the exact region without adding a third level.

**A. Your sign-in** — pill `Applies to you` — all roles.

| Row | Content / action |
|---|---|
| Password | “Last changed 94 days ago” + `Change password` (480px dialog: current, new, confirm; requirements visible before typing; show/hide; paste allowed; optional “Sign out other sessions” checked by default). Success: “Password changed. 2 other sessions were signed out.” |
| Two-factor authentication | Status `On` + method “Authenticator app”; `Manage` opens a dialog with recovery codes (download/print, one-time reveal), `Regenerate recovery codes`, `Disable 2FA`. If workspace-enforced: “Required by your workspace” and Disable is absent, not disabled. |
| Passkeys | List of passkeys (device name, added date) + `Add passkey`; remove requires confirm “Remove this passkey? You can still sign in with your password and 2FA.” |
| Active sessions | Current session first: “MacBook Pro · London · This device · Active now”. Show up to 3 others: device, city, last active, `Sign out`; `View all sessions` expands inline if there are more. Footer `Sign out other sessions` (confirm). No “sign out current” — that is the Sign out button in the app menu. |

**B. Workspace security** — pill `Applies to everyone` — Admin/Owner manage; Members read-only summary.

| Row | Content |
|---|---|
| Single sign-on (SAML) | Status `Configured with Okta` / `Not enforced`; `Configure SSO` (Admin/Owner) opens the identity setup flow. When configured but not enforced, `Enforce SSO` confirms: “Password sign-in will be disabled for members. Owners keep a break-glass password.” When enforced, show that status and put `Disable enforcement` behind a confirm + re-authentication. |
| Require two-factor authentication | Status `Required for all members` / `Not required`; action `Require 2FA` opens a 480px dialog: “7 members haven’t set it up. They’ll be prompted at next sign-in and have a 7-day grace period. After that, they can’t access the workspace until they enroll.” Confirm `Require 2FA`. Never a switch: this affects everyone and can lock people out. |
| Session duration | Select `8 hours` / `24 hours` / `7 days` / `30 days`; default `7 days`. Helper: “Members sign in again after this period. SSO sessions follow Okta’s policy.” |
| Sign out all members | Secondary danger-ghost button; 480px confirm: “Every member is signed out now, including you. They can sign in again immediately.” Used for incident response. No typed confirm; reversible by signing in. |

**Workspace policy save model:** explicit. The policy controls sit in one form — session duration is a field; 2FA and SSO are actions with their own confirmations. A sticky save bar appears when the session duration changes. Enabling 2FA or SSO uses its own confirmation and applies immediately on confirm. On save, if another admin changed the policy, show a conflict banner: “Dana changed these settings while you were editing. Review the latest values before saving.” Never silently overwrite.

**C. Recent security activity** — Admin/Owner only — last 5 events: time, actor, event (“Signed in”, “API key created”, “2FA required”), IP/location. `Export CSV (90 days)` secondary. Empty: “No security events yet. Events appear when members sign in or settings change.” Export states: progress, “Export ready” download, “Export failed. Retry.” Members do not see this section; it exposes other people’s IP addresses.

**Member view:** “Your sign-in” fully interactive; “Workspace security” shows SSO status, 2FA requirement, and session duration as read-only text with “Only owners and admins can change these.” “Recent security activity” is hidden. This lets a member answer “why am I being asked for 2FA?” without exposing admin data.

**Sensitive-action re-authentication:** changing password, disabling 2FA, transferring ownership, deleting the workspace, and revoking the last write-scoped API key require a fresh auth check (password or SSO) within the last 5 minutes. The dialog says “Confirm it’s you” and returns focus to the trigger on cancel.

---

## Hierarchy & tokens

### Hierarchy

1. **Page title** — 24/32, 600, `--text`. The only dominant element. No hero, no colored banner above it.
2. **Section heading** — 16/24, 600. One per region; 8px description in 14/400 muted.
3. **Row label** — 14/21, 600. The control sits on the same baseline, right-aligned at the content edge.
4. **Body / help / meta** — 14/400 and 12/400. Help is muted but ≥4.5:1; never light-gray-on-white below the floor.
5. **Primary button** — the only filled accent control on the page. Secondary = outline; tertiary = ghost; destructive = ghost with danger text, never a filled red button except inside a confirm dialog.

Active rail item carries three signals: fill, 2px bar, and weight. Status carries icon + text + color. Selection carries fill + check. Focus is always a 2px ring with 2px offset, never the same visual as selection.

### Type tokens

| Token | Size / line | Weight | Use |
|---|---|---|---|
| `type.page` | 24 / 32 | 600 | Page h1 |
| `type.section` | 16 / 24 | 600 | Section headings, dialog titles |
| `type.body` | 14 / 21 | 400 | Body, help, table cells, inputs |
| `type.label` | 14 / 20 | 600 | Row labels, buttons, table headers, nav items |
| `type.meta` | 12 / 18 | 400 | Metadata, descriptions, counts, timestamps |
| `type.mono` | 13 / 20 | 400 | API key prefixes and secrets only |

One sans family (Inter or the system UI stack) plus a mono face for keys. Four sizes per view (24, 16, 14, 12) and two weights (400, 600). No 500. The 13px mono face is a data face for API secrets, not a fifth hierarchy rank. The layout column may be 680px, but **text blocks cap at 520px (≈65ch)**; rows and tables can use the full column. Forms cap at 640px with fields at 320–400px. Tabular numerals for invoice amounts, seat counts, and dates in tables. Keys use a mono family with `dir="ltr"`.

### Space tokens

`4 · 8 · 12 · 16 · 24 · 32 · 48 · 64 · 96`

- Page padding: 32 desktop / 24 tablet / 16 mobile.
- Header → first section: 24. Section → section: 48. Danger zone: 64 + 1px rule.
- Row label → control gap: 24. Label → field: 6. Field → help: 6. Field → next field: 20. Form section: 32.
- Rail: 16 padding, 8 item gap, 24 group gap, 32 item height.
- Table: header 40, rows 56, cell padding 12 vertical / 16 horizontal.
- Dialog: 24 padding, footer gap 8, max height 90vh.
- Save bar: 64 high, 16 padding, content bottom padding 80 so nothing is hidden.

### Color tokens (light / dark)

| Token | Light | Dark | Use |
|---|---|---|---|
| `bg.canvas` | `#FAFAFA` | `#0E0E10` | App background |
| `bg.surface` | `#FFFFFF` | `#161618` | Cards, dialogs, save bar |
| `bg.sunken` | `#F4F4F5` | `#1D1D20` | Hover rows, read-only fields |
| `border.subtle` | `#E4E4E7` | `#2E2E33` | Dividers; never the only input boundary |
| `border.strong` | `#767676` | `#8A8A93` | Input/control boundary (4.54:1 on white) |
| `text.primary` | `#1A1A1A` | `#F4F4F5` | Body and headings (17.4:1 on white) |
| `text.muted` | `#595959` | `#A1A1AA` | Help/meta (7.0:1 on white) |
| `accent` | `#0B5FFF` | `#7AA2FF` | Primary action, links, focus (5.13:1 on white) |
| `accent.hover` | `#0046D1` | `#9BB8FF` | Hover |
| `accent.subtle` | `#EAF1FF` | `#17233F` | Active nav, selected rows |
| `danger` | `#B42318` | `#FF8A80` | Destructive text, errors (6.58:1 on white) |
| `danger.subtle` | `#FEF3F2` | `#2A1513` | Error banner background |
| `success` | `#067647` | `#6CE9A6` | Saved/paid status (5.69:1 on white) |
| `warning` | `#B54708` | `#FEC84B` | Expiring/past-due (5.47:1 on white) |
| `focus` | `#0B5FFF` | `#9BB8FF` | 2px ring, 2px offset |

One accent hue. Status colors are roles, never decoration. Red is only error/destructive. Dark mode elevates with lightness, not shadow. Disabled labels stay ≥4.5:1; disabled boundaries ≥3:1. All pairs must be re-measured against their actual surface before release — these ratios are for the stated pairings only.

### Radius, border, elevation, motion

- Radius: 6 controls/buttons, 8 cards/popovers, 12 dialogs, 999 pills/switches.
- Icons: one family, 16px in rows and buttons, 20px in empty states; 1.5px stroke; decorative icons `aria-hidden`, icon-only buttons get a tooltip + accessible name.
- Borders before shadows. Cards and tables use 1px `border.subtle`; no shadow. Only dialogs/popovers get one shadow.
- Motion: 120–180ms micro (switch, save bar), 200–250ms dialog, ease-out on enter; exits 60–70% of enter. Honor `prefers-reduced-motion`; no layout animation in tables. Feedback <100ms (pressed), state <1s, progress beyond 1s.

---

## States

### Screen-level state coverage

| Page | Default | Empty | Loading | Partial | Error | Success | Permission | Disabled / read-only | Offline |
|---|---|---|---|---|---|---|---|---|---|
| **Shell / rail** | Active item, h1 | n/a | Rail static, content skeleton | Fewer rail items by role | Content error + retry; rail still works | Saved indicator | Hidden items + denied panel on deep link | n/a | Banner under header |
| **Profile** | Populated form | Avatar initials (no blank page) | 6-row skeleton | SCIM-managed fields read-only | Inline field errors + summary; avatar upload error | “Saved” + updated avatar | Self only | Managed fields as text + lock | Save disabled with reason |
| **Notifications** | Matrix | n/a | 6 skeleton rows | Push unsupported; billing row hidden | Toggle rollback + row retry | “All changes saved” + announcement | Billing hidden; security locked | Offline/unsupported controls `aria-disabled` | Matrix disabled + banner |
| **Members** | Table, 40 rows | Owner-only invite; filtered empty; no invites | 8 skeleton rows | “25 of 40” + pagination; invited rows | Retry preserves query/filter | Invite/role/remove + undo | Member read-only directory | Seat limit explained in dialog | Cached rows, actions disabled |
| **Billing** | Plan, payment, invoices | Trial: no payment/no invoices | Card + table skeleton | Past due, canceled pending, Admin read-only | Payment decline; invoice retry | “Saved” / “Payment updated” | Owner / Admin read-only / Member denied | Admin controls read-only | Read-only banner |
| **API keys** | Table, 7 keys | “No API keys yet” + create + docs | 5 skeleton rows | Expiring, expired, revoked, 12 keys | Create/revoke failed + retry | One-time secret; rotated; revoked | Admin/Owner only; Member denied | Expired/revoked actions limited | Cached list; actions disabled |
| **Security** | Personal + policy + activity | No passkeys; no activity | Section skeletons | 2FA grace; SSO configured not enforced; Member read-only | SSO test failed; save conflict; export failed | 2FA on + recovery codes; policy saved; sessions revoked | Member sees personal + policy summary only | Enforced 2FA; SSO-managed fields | Policy save disabled |

### Control state contract

| Control | Default | Hover | Focus-visible | Active / selected | Disabled | Loading | Error | Success | Read-only |
|---|---|---|---|---|---|---|---|---|---|
| **Primary button** | Accent fill, white text, 32–36h | `accent.hover` | 2px ring, 2px offset | −1 step / scale 0.98 | Muted fill, label ≥4.5:1, not focusable | 14px spinner, width locked, `aria-busy` | n/a | Brief check then settle | n/a |
| **Secondary / ghost** | Outline or text | `bg.sunken` / underline | Ring | Pressed step | Muted text + reason nearby | Spinner replaces icon | n/a | n/a | n/a |
| **Danger ghost** | Danger text, no fill | `danger.subtle` | Ring | Pressed | Muted, reason nearby | Spinner | n/a | n/a | n/a |
| **Text input / select** | 1px `border.strong`, 36–40h | Border +1 step | Border accent + ring | Cursor/selection | Muted surface + lock/reason | Inline spinner for async | Danger border + icon + message + `aria-invalid` | Subtle check, not a green field | Text + lock + reason, selectable |
| **Switch** | 36×20, off | Track +1 step | Ring on track | On: accent track + thumb right | `aria-disabled` + reason | Optimistic, 16px row spinner | Reverts + row message | Check for 2s | n/a |
| **Checkbox** | 16px, unchecked | Border +1 step | Ring | Check + fill; indeterminate dash | Muted, not focusable | n/a | Danger border + message | n/a | n/a |
| **Table row** | 56h, divider | `bg.sunken` | Row ring via inner control | Selected `accent.subtle` + checkbox | n/a | Skeleton row | Error row + retry | n/a | n/a |
| **Nav item** | 32h, muted icon/text | `bg.sunken` | 2px ring inset | `accent.subtle` + 2px bar + 600 | n/a | n/a | n/a | n/a | n/a |
| **Dialog** | Scrim 0.4–0.6, surface, 12r | n/a | Focus enters first meaningful control | n/a | n/a | Footer button spinner | Inline error + retained input | Closes, focus returns | n/a |

### Destructive-action matrix

| Action | Reversible? | Pattern | Required copy | Initial focus |
|---|---|---|---|---|
| Remove member | 10s undo; sessions stay revoked | Confirm + undo | Object, access loss, owned-project reassignment | Cancel |
| Bulk remove | 10s undo | Confirm with count + names | “Remove 3 members” + consequences | Cancel |
| Change role → Admin | Yes, undo 8s | Confirm with role description | New powers | Cancel |
| Transfer ownership | No; old owner becomes Admin | Typed new owner email + re-auth | “Dana becomes an Admin” | Cancel |
| Revoke read-only key | No | Confirm | Key name, prefix, breakage | Cancel |
| Revoke write key | No | Typed key name + confirm | Breakage + last-key warning | Cancel |
| Rotate key | 24h overlap | Explain + confirm | Overlap window, update instructions | Cancel |
| Cancel subscription | Until period end | Confirm | End date, data retention, export path | Keep plan |
| Delete workspace | 30-day recovery | Typed workspace name + re-auth | All data, recovery window, permanence | Cancel |
| Sign out all members | Yes (sign back in) | Confirm | Scope includes you | Cancel |
| Disable SSO | Yes, but risky | Confirm + re-auth | Password sign-in returns; policy gap | Cancel |
| Turn off security email | Not allowed | No control | Lock icon + “Required” | n/a |

---

## Responsive behavior

| Width | Shell | Settings navigation | Content | Tables | Dialogs | Primary / save |
|---|---|---|---|---|---|---|
| **≥1280** | Top bar + 244 app nav | 208 rail, both groups visible | 680 max, 32 gutter | Full table | 480–560 centered | Header top-right; save bar bottom of content |
| **1100–1279** | App nav collapses to 56 icon rail | 200 rail | 560–680 fluid, 24 gutter | Full table | Same | Same |
| **900–1099** | Top bar only; app nav in menu | 184 rail | 560–640 fluid | Full table; low-priority column (Last active) may wrap | Same | Header action remains |
| **600–899** | Top bar only | **Index/detail:** `/settings` is a grouped index; detail pages show `← All settings` | Full width, 24 gutter | Members/API keys/invoices become cards; audit becomes a list | 480–560, near full width | Sticky bottom action bar 64 |
| **<600** | Top bar with back + title | Index/detail | Full width, 16 gutter | Cards only; one row per card | Full-screen sheets | Sticky bottom bar 64 + safe area |
| **320 / 400% zoom** | Same as <600 | Index/detail | 288px content; no horizontal scroll | Cards; no truncation of identifying text | Full-screen | 44px targets; 16px input font |

Specific rules:

- **No dead zone.** At 900px the rail is 184px and content is 640px with 24px gutters; below 900 the rail disappears before content is squeezed.
- **Mobile index** groups `Account` and `Workspace`, with each row: icon, label, one-line description, chevron. Rows 56px. It is a list of links, not a select; deep links still work and show a back link.
- **Tables → cards at 900px.** Members card: checkbox + avatar/name/email, then role select, status, last active, `⋯`. API key card: name, prefix, status, scopes, last used, expiry, `⋯`. Invoice card: date + amount on one line, status, download.
- **Sticky bottom bar** is used for exactly one thing per page: Save on Profile/Security policy, Invite on Members, Create key on API keys, Manage plan on Billing (Owner). Never stack two bars; the page picks one. Content gets 80px bottom padding so the bar never covers the last control or a focused row.
- **Dialogs** become full-screen sheets under 600px with a 44px close/back target, a sticky footer, and `dvh` sizing so the keyboard does not cover inputs.
- **Mobile controls:** 44×44 targets, 16px input font (prevents iOS zoom), labels above fields, switches 44px hit area. Time selects use native pickers.
- **400% zoom:** no horizontal scroll at 320 CSS px; cards replace tables; sticky headers use `scroll-padding-top`; no fixed widths on buttons or labels. Test by continuous resize, not named devices.
- **RTL:** mirror the rail side, back arrow, chevrons, and table alignment. Keep API key prefixes, invoice numbers, and time-axis content LTR. Use logical properties.

---

## Accessibility notes

These are build requirements. None were tested because no artifact exists; the acceptance tests are the verification.

### Structure and navigation

- First focusable element: **“Skip to settings content”**, targeting `<main tabindex="-1">`. Then the existing app nav, then the settings `<nav aria-label="Settings">`.
- One `<h1>` per page; sections are `<h2>`; dialog titles are `<h2>` or labelled `aria-labelledby`. No skipped heading levels. Landmarks: `nav` (app), `nav` (settings, labelled), `main`, `form` for each form, `search` where the member search lives.
- Rail is a list of links, each with `aria-current="page"` on the active one. Active state is fill + bar + weight, so it survives grayscale. Group labels are visible text referenced by `aria-labelledby` on each list — not headings, which would put an `h2` before the page `h1`.
- Route change updates `document.title` (“Notifications · Settings · Acme Studio”), moves focus to the new h1, and announces the section in a polite live region. Back/forward restores the section and table URL state. Security anchors focus their section heading and use `scroll-margin-top: 88px` so the sticky top bar never covers it.
- “Back to app” is the first link in the rail on desktop and the first row of the settings index below 900px. Detail pages show `← All settings` in the top bar, so the app escape is two taps, never hidden.

### Forms and instant settings

- Every input has a persistent `<label for>`; the member search has a visible “Search members” label or a visually hidden one, never placeholder-only. Placeholders are examples only. Help and error text are linked with `aria-describedby`; errors set `aria-invalid="true"`; required fields are marked in text, not with color alone.
- Notification matrix uses a real `<table>` with `<caption class="sr-only">Notification preferences</caption>`, `<th scope="col">` for channels, and `<th scope="row">` for categories. Each switch’s accessible name includes both: “Email notifications for Mentions and replies”. Do not rely on the column header as the name.
- Instant toggles announce result politely: “Email notifications for Mentions and replies turned off. Saved.” On failure, revert and announce assertively with the retry instruction; do not move focus.
- Explicit save forms validate on blur, then on submit; the error summary at the top lists each error as a link to its field and moves focus to the first invalid field. Input is never cleared. The save bar announces “Unsaved changes” once when it appears, not on every keystroke.
- `autocomplete` tokens: `name`, `email`, `organization-title`, `current-password`, `new-password`, `one-time-code`. Never block paste in passwords, 2FA codes, or API keys.
- The timezone field uses combobox semantics: arrow keys, typeahead, Escape to close, `aria-activedescendant`; short lists (session duration, expiry) use native selects. API key scopes sit in a `<fieldset>` with a `<legend>Scopes</legend>`.

### Tables, selection, and destructive actions

- Tables use `<caption>`, `<th scope>`, sortable header buttons with `aria-sort`, and `aria-label` on checkboxes. The header checkbox exposes `aria-checked="mixed"`. Bulk bar count is a polite status: “3 members selected.” Selection survives page changes only within the current filtered set, and the bar says which set.
- Row action menus are reachable by keyboard and touch, not hover-only. `⋯` has `aria-label="Actions for Maya Chen"` and a 44px hit area.
- Destructive dialogs: `role="dialog"`/`aria-modal`, labelled title, focus trap, Escape closes, focus returns to the trigger. Initial focus is Cancel, never the destructive button. Backdrop click does not close a destructive dialog. The primary repeats the verb and names the object.
- After delete, focus moves to the next row, the previous row, or the table heading if empty — never `<body>`. After bulk delete, focus moves to the bulk bar’s replacement (“Members”) or the table.
- Undo toasts are `role="status"`, persist 10s, pause on hover/focus, and never take focus. The toast is not the only record: the row/status change is persistent.

### One-time secrets, 2FA, and security

- API key reveal: focus moves to `Copy key`; the key is in a selectable `<code>` block with `dir="ltr"`; an assertive live region announces the one-time nature. Escape/X asks for confirmation if the key was not copied. The key is never announced automatically character-by-character in a way that overwhelms; the block is readable and copyable.
- 2FA setup: recovery codes are available as download and print, not only on screen. Paste is allowed. No countdown. “Copied” feedback is visible and announced.
- Session list uses a real list; each “Sign out” button’s name includes the device (“Sign out MacBook Pro in London”). “Sign out other sessions” confirms and reports the count.
- Sensitive actions that require re-authentication explain why in the dialog: “Confirm it’s you before deleting the workspace.” On cancel, focus returns to the trigger and nothing changes.

### Visual and motor

- Text ≥4.5:1, large text and UI boundaries ≥3:1, focus ring 2px/2px offset/≥3:1. Verify both themes, hover, selected, disabled, and error states.
- Status is triple-encoded: icon + text + color. `Expiring soon` has a warning icon and text; `Paid` has a check and text; active nav has fill + bar + weight.
- Targets: 24×24 minimum, 44×44 touch. Switches are 36×20 visual with a 44px hit area; row menus are 32px visual with a 44px hit area; checkboxes are 16px inside a 44px row target with ≥8px spacing.
- Reflow at 320px and 400% zoom without two-axis scrolling. No fixed widths on buttons or labels. Test text-spacing overrides and 200% text-only zoom.
- `prefers-reduced-motion`: save bar and dialogs become opacity-only or instant; no shimmer on skeletons; no animated table rows. `prefers-contrast: more` strengthens borders and muted text; `forced-colors` keeps a visible outline fallback for focus.
- Dark mode uses the dark tokens above; never invert; verify accent and danger on `#161618`.

### Content and localization

- Plain language, sentence case, active verbs. “Remove member”, not “Delete”; “Revoke key”, not “Deactivate”; “Save changes”, not “Submit”.
- Every destructive message names the object, the consequence, and the recovery path. No “Are you sure?”, no “Oops!”, no blame.
- Design for +40% expansion; no concatenated strings; dates/numbers via `Intl`; relative times with exact timestamps on tooltip; timezone named where it matters (quiet hours, sessions, billing).
- RTL: mirror layout and directional icons only; keep keys, invoice numbers, and API prefixes LTR.

### Tests to run before calling it done

1. Keyboard-only: complete every task, including invite, revoke, 2FA setup, and delete confirmation; focus is always visible and never obscured by sticky bars.
2. VoiceOver/NVDA: headings and landmarks navigate the rail and sections; every switch announces category + channel + state; errors and saves are announced.
3. 320px and 400% zoom: no horizontal scroll; cards replace tables; sticky bar does not cover the focused control.
4. Contrast: every text/surface and UI/surface pair in both themes, including disabled and placeholder.
5. Destructive: every dialog names the object, Cancel has initial focus, Escape returns focus, and undo restores what it claims to restore.
6. Offline and slow network: no false “Saved”; toggles roll back; skeletons match final geometry; no spinner under 1s.

---

## Rationale (principle IDs)

| Decision | Principle | Why |
|---|---|---|
| Rail → section, no tabs or third level | `SCR-08`, `NAV-01`, `NAV-12`, `COG-05` | Six sections fit one level; tabs would add a third level and hide scope. Deep links stay simple. |
| Scope groups: Account vs Workspace; explicit pills on Security | `COG-10`, `SCR-08`, `GEST-02` | The central B2B question is “me or everyone?” Grouping plus labels answer it before the user reads a row. |
| Back to app at rail top | `SCR-08`, `NAV-02`, `FLOW-10` | Settings is a destination, not a trap; escape must be visible at every width. |
| Page header = title + one-line consequence + one primary | `SCR-03`, `PERC-01`, `BTN-01` | One dominant element; the action is where desktop users expect it. |
| 680px content, 640px forms, single column | `FORM-01`, `FORM-11`, `TYPE-04`, `SPACE-07` | Reading gravity and measure; no multi-column label/field mismatch. |
| Explicit save for multi-field identity/billing/policy; instant for independent toggles | `FORM-04`, `SEL-04`, `INP-13` | The save model matches the consequence. Switches mean immediate; forms mean review and commit. Never mix within a section. |
| Sticky save bar with “Unsaved changes” + Discard | `FORM-04`, `FLOW-04`, `FBK-10` | The page answers “did it save?” without a toast for every edit; leaving is guarded. |
| Notification defaults: marketing off, team activity off, security required | `COG-07`, `BEH-09`, `BEH-16` | Safe, least-interrupting defaults; no pre-checked marketing or consent; security cannot be silenced. |
| Security email rendered as locked text, not disabled switch | `BTN-05`, `COLOR-09`, `A11Y-05` | Disabled controls hide the reason; text + lock + explanation is honest and readable. |
| 2FA enforcement uses a button + confirmation, not a switch | `SEL-04`, `COG-09`, `BTN-07` | A workspace-wide policy can lock people out; it needs a consequence preview and grace period, not an instant toggle. |
| Members table with role/status/last active; cards below 900 | `TBL-01`, `TBL-05`, `TBL-10` | Homogeneous comparison; identity and role first; reflow preserves the decision. |
| Invite checks seats in the dialog, with an action | `FBK-06`, `FLOW-10`, `COG-09` | Prevent the error before sending; never dead-end at “no seats.” |
| Remove member confirms consequences and offers 10s undo | `FBK-08`, `OVL-07`, `FLOW-07` | Reversible where possible; the confirmation still names access loss, project reassignment, and session revocation. |
| Suspend is separate from remove | `COG-10`, `FLOW-07` | Incident response and offboarding are different jobs; conflating them causes data loss. |
| API keys: least-privilege default, 90-day expiry, one-time reveal, rotate with 24h overlap | `COG-07`, `BEH-09`, `FBK-06`, `FLOW-07` | Security defaults that are still usable; rotation avoids a hard cutover; secrets are shown once. |
| Typed confirmation only where blast radius is highest: write-key revoke, ownership transfer, workspace delete | `OVL-07`, `BTN-07` | Friction proportional to blast radius; read-only key revoke does not need theater. |
| Billing danger zone at the bottom, 64px + rule | `BTN-07`, `GEST-01`, `SPACE-04` | Destructive actions are spatially and visually separate from Save and plan controls. |
| Owner/Admin/Member gating with denied states, not 404s | `FBK-09`, `A11Y-05`, `SCR-06` | People need to know why they can’t act and who can; hiding the route destroys trust. |
| Audit activity hidden from Members | `BEH-16`, privacy | It exposes other people’s IPs and locations; members get personal sessions instead. |
| Status = icon + text + color; active nav = fill + bar + weight | `COLOR-03`, `A11Y-10`, `PERC-04` | Survives grayscale and CVD; color is never the only carrier. |
| 4/8 spacing, 6/8/12 radii, one accent, two weights | `SPACE-01`, `CRAFT-01`, `CRAFT-02`, `TYPE-03` | System coherence; no token drift or one-off values. |
| Empty states explain + act + example | `FBK-04`, `COG-03` | “No data” is not a state; each empty state offers the next step. |
| Errors adjacent, specific, preserved, announced | `FBK-05`, `INP-03`, `A11Y-11` | Recovery beats blame; no lost input. |

---

## What I deliberately did not do

1. **No settings-wide search or command palette.** Six sections fit the rail and the app already has ⌘K. Adding a second search layer would duplicate navigation and hide the IA.
2. **No tabs or third-level pages inside Settings.** SSO setup, plan comparison, and full audit-log search are separate flows or exports. Two levels keep scope legible (`SCR-08`).
3. **No “General / workspace identity” section.** Workspace name, logo, and domain are not in the requested six sections; they belong to a Workspace General page and would dilute the scope model.
4. **No integrations directory or Slack/webhook settings.** API keys are the only machine-access surface here; integrations are a separate product area.
5. **No custom roles or permission matrix.** Three fixed roles are sufficient at 40 people and keep every screen’s permission model explainable. Revisit at 100+ or when a customer requires custom roles.
6. **No SCIM provisioning UI.** SSO is summarized; user provisioning and group mapping are an identity-provider setup flow, not a settings row.
7. **No IP allowlist, device trust, or full audit-log search in v1.** These are high-support, low-frequency controls for this size; the audit export covers the compliance need.
8. **No personal API keys.** Keys are workspace-scoped so ownership and revocation are unambiguous. Personal tokens would create an orphaned-access problem during offboarding.
9. **No per-event notification granularity.** Category × channel is the right resolution for 40 people; per-event toggles produce a 40-row matrix people cannot reason about.
10. **No “Pause all notifications.”** Quiet hours and category toggles cover the need; a global pause would let people miss billing failures and security alerts.
11. **No in-page plan comparison or checkout.** `Manage plan` links to the plan flow; embedding pricing tables in Settings would turn a configuration page into a marketing page.
12. **No theme, density, or appearance settings.** Out of scope and better handled globally; adding them here would create a save-model exception.
13. **No full workspace data export or “delete my account” self-service.** Invoice PDFs and the audit CSV are available; a project/file archive export and personal data requests go through support/legal. This avoids a destructive flow without the required identity checks.
14. **No confirmation for every toggle.** Low-stakes reversible changes apply instantly; confirmation is reserved for irreversible or workspace-wide effects (`FBK-08`).
15. **No destructive action in a page header.** All danger lives at the bottom of its object’s page, after a rule and 64px of space (`BTN-07`).
16. **No destructive “Cancel” next to “Save.”** `Discard` is a ghost reset confined to the save bar; plan cancellation lives in the danger zone with its own consequence copy.
17. **No fake urgency, pre-checked marketing, or hidden cancellation.** Notification marketing defaults off; cancellation is reachable in Billing in two steps; consent is never preselected (`BEH-09`, `BEH-16`).
18. **No password-complexity or forced-rotation controls.** Current guidance discourages arbitrary rotation; length, breach checks, 2FA, and SSO are stronger. Adding a policy matrix here would create false security and support load.
