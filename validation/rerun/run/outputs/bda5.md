# Settings for a 40-person workspace

**The six sections aren't peers.** Profile and notifications belong to one person. Members, billing, API keys and security belong to the workspace, and every one of them can spend money or grant access. Make scope the spine of the page and gate by role; most of the hard decisions then answer themselves. Make it six equal tabs and every page needs a disclaimer about who it affects.

What follows is the structure I'd build: a two-group rail, scope labels on every page, three roles, and one commit model per section. I've added one small section — Workspace — because workspace identity and deletion need a home, and the alternative is a "Delete workspace" button sitting next to Billing's save bar.

---

## Context and assumptions

- **Artifact:** settings area inside an existing B2B web app. Desktop-first (1024–1920), responsive to 320.
- **Users:** 1–2 Owners, 2–3 Admins, ~35 Members. Assumes per-seat billing, Google Workspace SSO available on the plan, and a finance contact who receives invoices but isn't an admin.
- **Jobs:** a member edits their profile once and enables 2FA once; an admin invites weekly, offboards monthly, updates the card quarterly, rotates a key rarely, and opens the audit log after an incident.
- **Stakes:** access, money, secrets. Almost nothing here is casually reversible.
- **Success:** an admin invites someone and understands the seat cost in under 60 seconds; no last-owner or key-revocation mistakes; a member enables 2FA without contacting support.
- **Unverified:** your brand system, plan rules, IdP, and whether members should see a directory. Assumptions are marked. Figures in wireframes are illustrative.

---

## 1. The split: two scopes, stated three times

```
Your account
  Profile
  Notifications
  Sign-in & security

Workspace
  Workspace
  Members
  Billing
  API keys
  Workspace security
```

Every page answers "does this affect me or everyone?" three ways: the rail group, a scope chip under the title (`Only you` or `Workspace · Acme Pty Ltd · 40 members`), and the object's name in every confirmation ("Delete Acme Pty Ltd", "Revoke 'Production'"). A user should never have to infer it.

Members see only the first group. Admins and owners see both. A finance contact gets invoices by email, not a fourth role — at 40 people, a role for one person is overhead.

| Capability | Owner | Admin | Member |
|---|---|---|---|
| Profile, notifications, own sign-in | ✓ | ✓ | ✓ |
| View and manage members | ✓ | ✓ | — |
| Change owners | ✓ | — | — |
| Billing, card, invoices, seat purchases | ✓ | ✓ | — |
| Change plan | ✓ | ✓ | — |
| Cancel plan | ✓ | — | — |
| API keys | ✓ | ✓ | — |
| Workspace security, audit log | ✓ | ✓ | — |
| Delete workspace | ✓ | — | — |

Members don't see the Workspace group at all. A deep link to an admin section gets a permission panel, not a 404: "Billing is limited to owners and admins. Ask Kash Ray, the workspace owner, for access." Show the rail (personal items only), the section title, and a way back. Pretending the page doesn't exist wastes everyone's time.

---

## 2. Layout

Settings replaces the content region; the app shell and workspace switcher stay put. Two levels: rail and section. No tabs, no wizard.

- **Rail:** 240px, sticky, items 36px, group gap 24px. Active state = 2px left bar + 500 weight + surface fill, not hue alone. "← Back to app" above the groups.
- **Content:** 680px for prose and forms; tables expand to 1040px. Page gutter 32px.
- **Header:** title 24/600, one-line description 14/400 muted at ≤70ch, scope chip, and at most one primary action top-right ("Invite people", "Create key"). Billing has none — nothing there should be one click from a charge. Profile, Notifications and Workspace keep their save in the bar.
- **Landing:** `/settings` goes to Profile for everyone. Predictable beats clever; the Workspace group is one click away.
- **Addressability:** every section, member, invoice, key and audit event has a URL. Support replies link to the exact object.

```
┌────────────────────────────────────────────────────────────────────────────────┐
│ ← Back to app      Settings                                  ?  Docs      KD   │
├──────────────────────────┬─────────────────────────────────────────────────────┤
│ YOUR ACCOUNT             │  Members                          [ Invite people ]  │
│   Profile                │  Who can access Acme Pty Ltd.                       │
│   Notifications          │  [ Workspace · Acme Pty Ltd · 40 of 40 seats ]      │
│   Sign-in & security     │                                                     │
│                          │  ─────────────────────────────────────────────────  │
│ WORKSPACE                │  [ Search name or email ]   [ Role ▾ ]  [ 2FA ▾ ]   │
│   Workspace              │                                                     │
│   Members                │  Member             Role      2FA   Last active     │
│   Billing                │  ─────────────────────────────────────────────────  │
│   API keys               │  Kash Ray (you)     Owner ▾   On    2 min ago    ⋯  │
│   Workspace security     │  Ana Mendez         Admin ▾   On    1 hr ago     ⋯  │
│                          │  Jae Tan            Member ▾  Off   3 days ago   ⋯  │
│                          │  Priya Nair         Member ▾  Off   12 days ago  ⋯  │
│                          │                                                     │
│                          │  Pending invites · 2                    Resend all   │
│                          │  lee@acme.com  Member  expires in 5 days        ⋯   │
└──────────────────────────┴─────────────────────────────────────────────────────┘
```

---

## 3. One commit model per section

This is the rule that prevents the classic settings bug: a toggle that saves instantly next to a form that needs a button.

| Section | Commit model | Success | Failure |
|---|---|---|---|
| Profile | Explicit save | Sticky bar → "Saved 14:32" | Inline, input preserved |
| Notifications | Instant | Inline "Saved" + Undo 5s | Revert + inline message |
| Members | Per action | Optimistic row; toast for invites | Row reverts, message states the fix |
| Billing | Transactional | Confirmation; amount and date for plan changes | Mapped error, retry, no double charge |
| API keys | Transactional | One-time reveal, then list row | Modal stays open; no key created |
| Sign-in & security | Per action | State flips; audit entry | Inline, retry |
| Workspace security | Per action + step-up | State flips; audit entry | Inline, retry |
| Workspace | Explicit save; typed delete | Saved; deletion scheduled | Blocked with reason |

- **Explicit sections** show the bar only when dirty, with Discard and Save. ⌘S saves. Navigating away prompts; closing the tab uses the native beforeunload prompt. Nothing is silently lost.
- **Instant sections** apply optimistically, confirm inline, and offer Undo for 5 seconds. No page-level Save. Don't toast every toggle.
- **Transactional sections** preview the consequence — amount, date, access lost — before committing.

---

## 4. The sections

### Profile · Only you

"How you appear to your team."

Rows at 56px: photo (64px, staged until Save, 2MB limit, square crop, initials fallback), full name, job title, timezone, email. Timezone is not decoration; it sets digest delivery. Show the resulting local time: "Digests arrive at 09:00 ACDT."

Email is a separate action, never part of Save. Changing it sends verification to the new address, notifies the old one, and keeps the old address active until confirmed. If SSO manages the account, the row is read-only: "Managed by Google Workspace."

Save is explicit. "Save changes" never changes your sign-in identity, and that should be obvious from the layout.

### Notifications · Only you

"What we tell you about, and where."

A 6 × 3 matrix: event rows, In-app / Email / Push columns. 48px rows, switches at least 44px hit area. On mobile, each event becomes a card with three labeled switches.

| Event | In-app | Email | Push |
|---|---|---|---|
| Mentions & replies | On | On | Off |
| Assignments | On | On | Off |
| Comments on things I follow | On | Off | Off |
| Workspace announcements | On | On | Off |
| Security alerts | Locked on | Locked on | Off |
| Billing & invoices | Off | Locked on* | Off |

\* Email is locked only when you are the billing contact; everyone else can opt out.

- **Security alerts** can't be turned off in-app or by email. Show a lock and the reason, not a dead control. Push stays optional.
- **Billing email** is locked only for the billing contact; everyone else can opt out.
- **Admin-mandated categories** appear as a disabled switch with "Set by your admin" and a link to Workspace security. A control that silently snaps back is worse than no control.
- **Unavailable channels don't render.** If push permission isn't granted, show one "Turn on browser notifications" row instead of a column of dead switches.
- **Digest:** Real time / Daily 09:00 / Weekly Monday, using the profile timezone. Quiet hours default 20:00–08:00.

Defaults are conservative: mentions and assignments on, product updates off, push off. This section is where alert fatigue is designed in or out.

### Members · Admins and owners

"Who can access Acme Pty Ltd." Header shows `40 of 40 seats used` when that's true; the count belongs here because the next invite is also a billing event.

- Toolbar: search by name or email, role filter, 2FA filter. No pagination at 40; virtualize above 100.
- Table: Member, Role, 2FA, Last active, actions. 48px rows, sticky header, role is an inline select, 2FA reads On/Off as text plus state. Row actions are always in the DOM, visible on hover, focus and touch.
- **No checkboxes.** Bulk role changes are rare and dangerous; bulk invite is the real bulk need, and that lives in the invite drawer.
- **Invite drawer (440px):** email chips with paste-multiple, role default Member, optional personal message, and a consequence line: "Adding Ana uses 1 seat: +$12/month, prorated today." Owner isn't an invite option; ownership is transferred deliberately, later. If SSO is enforced and the address isn't on the verified domain, warn before sending: "ana@gmail.com can't join while SSO is required."
- **Pending invites** sit below with sent date, expiry (7 days), resend and revoke. Hide the block when empty; don't show an empty box.
- **Role changes** apply instantly with Undo and an audit entry. Promoting to Owner opens a confirm naming the consequence: "Owners can change billing, security, and delete the workspace." Demoting the last owner is impossible: the option is disabled with "Acme Pty Ltd needs at least one owner."
- **Removal** names the person and lists consequences rather than asking "Are you sure?":

```
Remove Ana Mendez?
  Access ends immediately; 3 active sessions are signed out.
  2 API keys they created stay active.       [ Review keys ]
  6 items they own need a new owner.         [ Reassign ]
  This is recorded in the audit log.
                                   [ Cancel ]  [ Remove Ana ]
```

- **Seat limit:** the Invite button stays enabled. On submit, the drawer becomes "You've used all 40 seats. Add 1 seat for $12/month, prorated today?" with "Add seat and invite." Disabling the button with no exit is a dead end.
- **Empty (only you):** "You're the only member. Invite someone to start collaborating." plus Invite. Search-no-results is a different state: echo the query and offer Clear search.

### Billing · Owners and admins

"Your plan, payment method, and invoices."

- **Plan block:** name, price per seat, seats assigned, next invoice date and amount. "Change plan" and "Update card" are secondary actions; there is no filled primary on this page because nothing should be one click away from charging money.
- **Seats:** "40 seats · 40 assigned." Seats are added through the invite flow, not a stepper; Billing shows the result and allows reduction at renewal, never below the active member count.
- **Payment:** brand, last four, expiry. "Update card" opens a 520px modal with hosted fields. Card data never touches your servers.
- **Billing details:** company name, address, tax/VAT ID. "Edit" opens a modal with Save; invoices use these values. This keeps the whole page transactional rather than mixing a tiny form with instant actions.
- **Invoices:** Date, Number, Amount, Status, PDF. 12 rows a year; no pagination. Download shows "Preparing…" then the file; failure says so and offers retry.
- **Past due:** a persistent banner, not a dismissible toast: "We couldn't charge the card ending 4242 on 1 Dec. Update your payment method before 8 Dec to keep access." Only owners and admins see it; the billing contact gets email; members see nothing until access is suspended, then a plain banner naming the admin to ask.
- **Cancel:** a quiet text button at the bottom of the plan block, separated by 48px — not a red danger zone, because it's reversible until the effective date. The modal states the date, what's lost (SSO, audit retention, seats), and how to export first. No retention maze, no confirmshaming, no hidden link.

### API keys · Admins and owners

"Credentials for services that connect to Acme Pty Ltd."

One sentence of purpose plus a docs link, then a table: Name, Key, Scopes, Created by, Last used, Expires, actions. Show `acme_sk_…7f3a`, never the full secret. "Last used: Never" is a cleanup signal; offer an Unused filter.

- **Create (520px modal):** name (unique, 3–40 chars), scope preset (Read only / Read and write / Admin, each with a one-line consequence), expiry (30/90/365 days, default 90; "No expiry" warns). Create → one-time reveal.
- **Reveal:** a panel, not a toast. Full key in mono, selectable, a 44px Copy button whose label changes to "Copied", and "This is the only time you'll see it. Store it in your secret manager." Done is not blocked behind a checkbox.
- **Revoke:** names the key, shows last used and where, and states "Services using it will fail immediately." Offer "Rotate instead", which creates a same-scope replacement and reveals it, leaving the old key active until you revoke it. That's the safe sequence, and most products make users guess it.
- **Expiry:** amber "in 12 days" plus Rotate. Expired keys stay visible for 30 days as read-only history.
- **Creator leaves:** the row remains, "Created by Jae Tan (removed)". Keys are workspace property; don't orphan them silently.
- **Empty:** "No API keys. Keys let your services read and write workspace data without a person signing in." plus Create and a docs link. Not just "No data."

### Sign-in & security · Only you

"Your password, second factor, and where you're signed in."

- Password row, or "You sign in with Google. No password to manage."
- 2FA: status, method, recovery codes remaining (8 of 10), regenerate (step-up auth).
- Sessions: device, location, last active, Current badge, revoke. "Sign out all other sessions" confirms; a single revoke names the device and says they'll need to sign in again. Reversible, so no typed confirmation.
- If an admin enforces 2FA, show "Your workspace requires 2FA from 12 Dec" with the enroll action here, not a surprise at login.

### Workspace security · Admins and owners

"How your team signs in and what gets recorded."

Two blocks, both admin-scoped:

- **Sign-in:** SSO provider, verified domain, status (Verified / Pending DNS), "Require SSO." Enforcing confirms the consequence and warns about break-glass: keep at least one owner with a recovery code, or you can lock the company out of its own workspace. Requiring SSO makes Profile email read-only.
- **2FA policy:** "Require 2FA for all members," with coverage before you flip it: `31 of 40 enrolled` and a link to the 9 without it. Confirm says: "9 members will be prompted at next sign-in. They keep access during a 7-day grace period, then must enroll." A policy without coverage and a grace period is an outage.
- **Session lifetime:** 7/30/90 days, default 30. Show the effect: "Members sign in again after 30 days."
- **Audit log:** a row with "Last 90 days (plan limit) · 1,284 events" and View. The log is a full-width table (time, actor, action, target, IP) with filters and CSV export, not a cramped 680px sidebar. Empty: "No activity in the last 30 days." Widen the range from there.
- **Step-up auth:** SSO changes, 2FA policy and audit export require re-authentication within the last 10 minutes; workspace deletion uses the same check. Show "Confirm it's you" inline, not a page redirect that loses the draft.
- **Status is text plus shape**, never color alone: Verified, Pending, Enforced.

### Workspace · Owners and admins

The one addition. "Name, logo, and address for Acme Pty Ltd."

Name, logo, workspace URL, and a copyable workspace ID for support. Changing the URL warns: "This breaks links people have bookmarked." Save is explicit.

At the bottom, separated by 64px and a rule: **Delete workspace.** Ghost destructive button, owner only, modal requires the workspace name typed, step-up auth, and states the 30-day deletion window with an Export data link. It lives here, far from billing's payment controls, because the only thing worse than a destructive button is a destructive button beside Save.

---

## 5. Seams between sections

These are where settings pages usually break, because each section is built by a different person:

1. **Seats:** Members' invite and Billing's invoice are one fact. The invite shows the amount the billing system will charge, not a client-side estimate. Billing shows the same seat count.
2. **2FA:** the Members column, the Security coverage count, and each person's own 2FA are one dataset. "View the 9 without 2FA" filters the member table.
3. **Removal:** revoke sessions, keep workspace-owned keys (labeled with the removed creator), reassign owned items. Offboarding is a checklist, not a delete.
4. **SSO:** enforcing it makes Profile email read-only and changes what invite addresses are valid. Both sections must say so.
5. **Plan downgrade:** losing SSO or audit retention is a security consequence, so it's named in the cancellation modal, not buried in a pricing page.
6. **Payment failure:** visible to the people who can fix it, emailed to the billing contact, invisible to everyone else until access is affected.
7. **Multi-workspace:** settings follows the top-bar switcher. If the current section isn't available in the new workspace, land on Profile and say why.

---

## 6. States

| State | What the page does |
|---|---|
| Default | Rail immediate; section content loads independently |
| Loading | Skeleton matching the final layout (rows, fields), never a full-page spinner. Rail is never blocked |
| Empty | Per list: explanation + primary action + example. Hides chrome like pending invites when there's nothing to show |
| Partial | The section renders; the failed block shows its own retry (members load, invites don't) |
| Error | Inline, adjacent, with what/why/fix and a retry. Preserve everything typed |
| Permission denied | 403 panel inside settings: what's restricted, who to ask, back to Profile. No 404 |
| Offline | Banner: "You're offline. Changes can't be saved until you reconnect." Save disabled with the reason; toggles revert and announce |
| Session expired | Re-auth modal; preserve the draft; resume in place. Never lose a half-edited profile |
| Success | Proportional: inline "Saved" for a toggle, confirmation with amount/date for billing, audit entry for policy |
| Past due | Persistent banner for owners/admins only; billing contact emailed; no member alarm |
| Seat limit | Invite stays enabled and becomes a consent step with the prorated amount |
| Policy pending | SSO "Pending DNS", 2FA "Grace period: 5 days left" — explicit, with the next step |

Section-specific gaps worth naming: no invoices yet ("Your first invoice appears after the trial ends on 14 Jan"), no audit events, only one active session, an expired invite, a revoked key, and a billing card expiring this month.

**Error copy, in the product's voice:**

- "You've used all 40 seats. Adding Ana adds 1 seat for $12/month, prorated today." [Add seat and invite]
- "Acme Pty Ltd needs at least one owner. Make someone else an owner before changing your role."
- "A key named 'Production' already exists. Rename this key or rotate the existing one."
- "We couldn't charge the card ending 4242 on 1 Dec. Update your payment method before 8 Dec to keep access."

Each says what happened, why, and the next action, next to the cause.

---

## 7. Tokens

| Role | Value |
|---|---|
| Type | 24/600 page title · 16/600 section heading · 14/400 body and labels (500 for row labels) · 13/400 help and meta. 12 only for badges. One family, plus mono for keys and IDs |
| Space | 4 base; 8 within a row; 12 row padding; 16 group gap; 24 card padding; 32 section gap; 48 before a danger block; 64 page top |
| Rows | Settings row 56; table row 48; section gap 32 |
| Layout | Rail 240 (216 at 1024); content 680; tables 1040; gutter 32 |
| Controls | 32 default; 36 inputs; 44 minimum touch target; 16px mobile input |
| Radius | 6 controls · 10 cards and modals · full pills |
| Color | Canvas / surface / sunken / border / text / secondary / muted / accent / danger / warning / success. One accent hue; hierarchy by luminance; red only error and destructive; amber only expiry, pending and past due; green only paid and success |
| Neutral ramp | If starting fresh: 50/100/200/300/500/700/900. Body at 900, secondary at 700 (still ≥4.5:1), borders at 200. No pure black or white |
| Elevation | Page flat; one shadow for modal and drawer only |
| Motion | 120ms toggles, 200ms drawer, 250ms modal; reduced motion = instant |
| Focus | 2px ring, 2px offset, ≥3:1 against both surfaces |

Muted text is a contrast trap: 13px secondary text still needs 4.5:1. Placeholders are hints, never labels.

---

## 8. Responsive

| Width | Behavior |
|---|---|
| 1440+ | Rail + 680 content; tables up to 1040. Whitespace to the right, not stretched fields |
| 1024 | Rail 216; tables scroll inside their own container with a sticky first column |
| <900 | Rail becomes a labeled section select at the top of the page ("Settings: Billing") plus Back to app. Sticky |
| 600–320 | Single column. Rows stack label above control, full width. Notification matrix becomes one card per event with three labeled switches. Members and API keys become cards. Save bar is fixed bottom, 56px + safe area. Inputs 16px |
| 400% zoom | Same as 320: no horizontal scroll except intentional table containers; focus is never hidden under the sticky bar (`scroll-padding-bottom: 80px`) |

The member table at 320 becomes: name + role on line one, 2FA and last active as meta, actions reachable without hover. On mobile, "Invite people" moves under the description as a full-width button rather than shrinking in the header.

---

## 9. Accessibility

- **Landmarks and headings:** `<nav aria-label="Settings">`, `<main>`, one `h1` per section, `h2` per block. Rail items are links with `aria-current="page"`, not fake tabs, so browser Back and deep links work.
- **Section change:** move focus to the `h1` (`tabindex="-1"`), update the document title, and announce the section politely. Don't trap focus; don't auto-scroll to top without focus.
- **Forms:** visible labels, help via `aria-describedby`, errors with `aria-invalid` and a live region. Switches use `role="switch"` + `aria-checked` and keep their text label; state is shape plus position, not color. In the notification matrix, each switch's accessible name is event plus channel ("Assignments, email").
- **Tables:** `<caption>`, `<th scope>`, `aria-sort` on sortable headers, and row actions reachable by keyboard. The audit log and invoices are real tables, not div grids.
- **Overlays:** `role="dialog"`, `aria-modal`, labelled by the title, focus trapped and restored, Escape closes. The destructive modal's typed-name input has a visible label and instruction, and the confirm button is not disabled without an explanation.
- **Contrast and targets:** text 4.5:1, UI 3:1, focus 3:1; 24×24 minimum pointer target, 44×44 touch. Disabled controls remain legible.
- **Input support:** `autocomplete="name"`, `"email"`, `"organization"`; `one-time-code` for 2FA; never block paste in key or recovery-code fields; selectable key text with a visible Copy label.
- **Reduced motion** removes drawer slide and modal scale; no meaning depends on animation.
- **Acceptance tests:** complete every task keyboard-only; 200% zoom without loss; VoiceOver announces toggle state, save success, and table sort; grayscale still distinguishes role, 2FA, invoice status, and the active rail item.

---

## 10. Why these choices

| Decision | Principle |
|---|---|
| Two scopes, labels repeated | `COG-10` match the mental model · `SCR-08` settings two levels max · `NAV-02` show current location |
| Rail + URL per section and row | `NAV-12` deep-linkable · `SCR-02` stable shell |
| One commit model per section | `FORM-04` obvious save model · `SEL-04` switch means immediate |
| Instant toggles + Undo | `FBK-03` optimistic where reversible · `FBK-08` undo over confirmation |
| Explicit profile save + leave guard | `FLOW-04` preserve work |
| Danger at the bottom, typed name | `BTN-07` separate destructive · `OVL-07` name object and consequence · `FLOW-07` confirmed irreversibility |
| No member checkboxes | `COG-04` fewer, clearer choices; bulk role change is a rare, high-risk action |
| Seat cost preview in invite | `COG-09` prevent the error · `FBK-05` recovery |
| Locked security switches with reason | `COG-03` recognition over recall · `BEH-09` default the best option, without fake control |
| One-time key reveal + Rotate | `COG-09` make the safe path easy · `FBK-05` actionable failure |
| 403 instead of 404 | `SCR-06` design the permission state · `FBK-09` distinguish causes |
| Cards at 320 | `TBL-10` collapse tables · `A11Y-08` reflow |

---

## 11. What I deliberately left out

- **Appearance, language, integrations** — not in your six, and each adds a section without solving the core job.
- **Custom roles and SCIM** — three roles cover 40 people; a permissions builder is a product of its own.
- **A member directory inside settings** — that belongs in the app, not behind an admin gate.
- **IP allowlisting and data residency** — real enterprise controls, but plan-dependent; leave the row out rather than ship it half-built.
- **A settings dashboard** — the workspace page carries identity, not metrics. Settings is for changing things, not monitoring them.
- **Bulk member actions, per-key scope editors, notification schedules beyond quiet hours** — power features with poor return at this size.
- **Retention offers on cancel** — cancellation is findable, states the date and the loss, and gets out of the way. No obstruction, no confirmshaming.

**Build order:** scope split and role gating → Members + invite + seat consent → Billing + past-due → API keys → Workspace security + audit. The first two carry the weekly job; the last is rare but the most dangerous to get wrong.

**What I'd test before calling it done:** five admins over two weeks. Time to invite a member and whether the seat-cost step is understood; the last-owner block; a member hitting a Billing deep link; toggle persistence across two devices; whether anyone closes the key reveal without copying; recovery time from a failed payment; and keyboard-only plus 200% zoom on the notification matrix and Members table.
