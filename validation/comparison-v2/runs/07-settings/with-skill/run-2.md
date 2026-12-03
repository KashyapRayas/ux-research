# Settings — design specification

**Product:** B2B SaaS workspace, 40 members.
**Artifact:** none. This is a generation spec, not a critique of an existing screen, so every value below is a proposal rather than a measurement.
**Mode / zoom:** Generate · Z4 screen (with Z5 transactional flows inside it).

---

## 1. Job and context

| | |
|---|---|
| **Primary user** | Owner and 2–3 admins (ops, finance) who change access, cost, and security; 35–37 members who change their own profile or quiet a notification. |
| **Job** | "Change one fact with confidence — at the right scope, with a known effect, and no irreversible damage." |
| **Frequency** | Admins weekly; members quarterly or less. This is a rare, deliberate visit, not a workspace. |
| **Stakes** | Uneven and high at the edges: a seat change costs money, a role change grants access, a key leaks data, a security policy can sign out 40 people, removing a member destroys their access. |
| **Device** | Desktop for admin work (tables, billing, keys); phone for profile and notification changes. |

**Success criteria**

- A named setting is found in under 15 seconds by a first-time admin.
- 100% of tested users can say whether a change applies to them or the whole workspace.
- Zero save-state ambiguity: after any change, the user can state whether it saved.
- Zero destructive actions reachable without a consequence-naming confirmation.
- WCAG 2.2 AA; the six core tasks complete keyboard-only.
- No member-visible screen leaks an admin-only control.

**Assumptions to confirm**

- The app already has a 240px sidebar and 56px topbar; settings lives inside that shell.
- Roles are Owner, Admin, Member. Billing and API keys are Owner/Admin; the member directory is readable by everyone.
- Notification channels are in-app and email. If mobile push ships, the notification matrix gains a third column and must be re-tested on a phone.
- Card payment, invoices, and dunning are handled by a billing provider's portal; we own plan selection, seats, and billing contact data.
- SSO exists but is configured by IT. The page shows status and who to contact, not an SSO builder.

**The governing idea:** every section answers two questions before its first control — *whose setting is this?* and *when does it save?* Scope and save model are page furniture, not tooltips.

---

## 2. Information architecture

Two levels only: **settings rail → section**. No tabs inside sections, no third nav level, no "Settings home" interstitial on desktop.

| Group | Section | Scope | Who sees it | Save model |
|---|---|---|---|---|
| You | Profile | Your account | All | Explicit, one sticky bar |
| You | Notifications | Your account | All | Instant per row |
| You | Sign-in & security | Your account (+ workspace policy for admins) | All; policy section admins only | Password: explicit form. Sessions: instant. Policy: explicit |
| Workspace | Members | Workspace | All (read-only for members) | Immediate via dialogs; role change immediate + undo |
| Workspace | Billing | Workspace | Owner, Admin | Explicit for details; plan change in a review flow |
| Workspace | API keys | Workspace | Owner, Admin | Immediate via dialogs |

**Why this grouping.** The only scoping question users reliably ask is "does this affect me or everyone?" The two group labels answer it before a row is read. Three items per group is under the scanning limit, and separates personal identity from shared, higher-stakes configuration. It also keeps "Sign-in & security" personal, where people expect it, instead of parking passwords under a workspace admin area.

**Workspace security.** Rather than add a seventh destination, workspace-level policy (require MFA, session length) lives at the bottom of Sign-in & security as an admin-only, clearly separated block headed "Workspace security policy — applies to all 40 members." It is the one place scopes mix, so it gets a hard divider, a building icon, and its own save bar. If the product later adds SSO administration or audit logs, this block splits into its own destination; at six sections it does not earn one.

**Routes.** `/settings/profile`, `/settings/notifications`, `/settings/security`, `/settings/members`, `/settings/billing`, `/settings/api-keys`. Each is deep-linkable, restores on reload, and Back moves between sections rather than leaving settings. `/settings` resolves to the last-visited section on desktop (the rail is the index) and to a section list on mobile.

**Role gating.** Hidden, not greyed, for destinations a member cannot use — except Members, which stays visible read-only because knowing who is in the workspace is legitimate for everyone. A deep link to Billing or API keys as a member returns a permission-denied panel that names the boundary and the fix ("Billing is visible to owners and admins. Ask Dana (dana@…) for access"), never a generic 403.

**No settings search.** Six destinations fit in one glance; search would add a field that returns six results. Revisit at roughly 12 sections.

---

## 3. Layout

**Desktop, ≥1200px**

| Region | Contents | Size |
|---|---|---|
| App sidebar | Existing global nav | 240px, unchanged |
| Settings rail | Two group labels, six links, role badge | 220px, 24px gutter |
| Content | Page header, sections, rows, save bar | 680px max, left-aligned |
| Empty right | Deliberate whitespace, no widgets | ≥120px |

- Rail item: 36px high (40 at comfortable density), 16px icon optional, 12px label; active state = surface fill + 2px inset accent bar + 600 weight, not hue alone.
- Group label: 11px uppercase, letter-spaced, muted; 24px above, 8px below.
- Page header: 64–72px. H1 24px/600. Scope line 13px beneath it: person icon + "Your account · Only you," or building icon + "Workspace · Applies to all 40 members." Section-level action sits top-right (Invite member, Create key, Manage plan). A page with explicit save has **no** header Save button; the save bar owns it.
- Content column: 680px. Prose and descriptions cap at 60ch (~520px), so one-line explanations do not become 95-character rules. Inputs are 320–400px; the right-hand control column is 200–240px in two-column rows.
- Row grammar: label 14px/500, description 14px/400 muted (max 60ch), control right-aligned. Row height 56–64px; 8–12px between rows; 1px divider between rows, none after the last; 40px between sections; 64px before a danger zone plus a rule.
- Surfaces: one content surface. Sections are separated by space and a hairline, not nested cards. No card-in-card.
- Danger: last in its section, red text, ghost destructive button, ≥64px from any save control. Workspace closure requires typing the workspace name and shows what is deleted.

**Squint test.** A section reads as: section title (one strong line) → scope line → grouped rows → one action. Toggles and secondary buttons recede; no row competes with the title.

**Save bar.** For explicit sections: 64px, sticky to the bottom of the content column (not the viewport, so the rail stays anchored), appears only when dirty. Contains "Unsaved changes," Discard, and Save changes. It never covers the focused field: the content column carries bottom padding equal to bar height, and scroll-padding matches.

---

## 4. Key components

| Component | Specification | Required states |
|---|---|---|
| Rail item | Link, 36–40px, active by fill + bar + weight; pending/role badge at trailing edge | default, hover, focus-visible, current, badge |
| Scope line | 13px, icon + two-part sentence; names audience and count | personal, workspace, admin-only |
| Setting row | Label + description left, control right; whole row is not clickable when it contains a link and a control | default, hover (row actions), disabled, read-only |
| Switch | 44×24 visual, 44×44 hit area, label click toggles, saves immediately, optimistic with rollback | on, off, hover, focus, saving, saved, error |
| Text field | Label above 13px, 40px control, helper 12–13px, error slot reserved, 320–400px, 16px on mobile | default, focus, filled, invalid, disabled, read-only, saving |
| Select | Native semantics, current value visible without opening | default, open, disabled |
| Save bar | Dirty count, Discard, Save; Save locks width while saving | hidden, dirty, saving, error, saved |
| Inline status | "Saving…" / "Saved" with icon, 12–13px, near the changed row; polite live region | saving, saved, failed |
| Data table | 44–48px rows, sticky header, identity first, row kebab always visible (not hover-only) | loading, empty, filtered-empty, error, selected |
| Dialog | 480–560px; 640px for plan review; title, body, one primary + cancel; focus trap and restore | default, submitting, error |
| Banner | Inline, persistent, above content; icon + text + action | info, warning, danger |
| Empty state | Headline, one sentence, one action, one concrete example | first-use, no-results |
| Seat meter | "38 of 40 seats used" + bar; at 40 the primary becomes Add seats | normal, near limit, at limit |
| Role select | Role name plus a one-line capability sentence; never bare labels | default, change, last-admin guard |
| Secret reveal | Monospace key, Copy, "This is the only time you'll see it"; warns before closing | created, copied, closing |

**Per-section content**

**Profile.** Two groups: *Account* (email with a "Change email" action; changing it sends verification and the current address stays active until confirmed — pending state is a banner, not a silent swap) and *Profile* (photo, full name, job title, timezone, language). Photo is part of the dirty form: it previews locally and is not visible to others until Save. All fields save together; email verification is the only separate action. Timezone is a searchable select, not free text.

**Notifications.** Five categories — mentions and assignments; comments and replies; member and role changes; billing and payment; product news — each with In-app and Email. In-app is always on; Email toggles. Billing and security rows are locked on for owners/admins with the reason adjacent ("Protects the workspace; cannot be turned off"), not a dead switch. Section-level: weekly summary (default on, Thursday 09:00 in the user's timezone), quiet hours, and "Pause all email" with a visible resume date. Every toggle saves immediately, shows inline "Saved," and rolls back visibly on failure.

**Members.** Seat meter and Invite member as the page action. Invite dialog: email(s), role with capability line, optional personal message; validates duplicates, seat limit, and allowed domain before send. Table: person (name + email), role, status (Active / Invited / Suspended), 2FA, last active. Search plus role filter; bulk selection with "3 selected" and role change/remove. Pending invites are their own group with Resend and Revoke; an empty pending group is omitted, not shown as an empty state. Role change applies immediately with a 10-second Undo. Removing a member opens a confirm that names the person, states immediate access loss, and requires reassigning owned items ("12 issues, 3 views"). The last admin cannot be demoted and the owner cannot be removed; the reason appears before submit, not as an error after. Ownership transfer is a separate danger-zone action.

**Billing.** Summary: plan, "40 seats · billed annually," next charge date and amount, payment method ending, billing contact. *Manage plan* opens a 640px two-step flow: choose plan → review proration, seat count, and effective date. A downgrade that reduces seats previews exactly who loses access and when, and requires choosing members before confirming. Billing contact, address, and tax ID are an explicit-save group. Invoices table: date, number, amount, status, download; the empty state explains when the first invoice appears. Past due is a persistent banner with "Update payment method" and the grace-period date. Cancellation is at most three clicks, has no retention maze, and leaves a scheduled-end banner with Reactivate. "Close workspace" sits at the very bottom, owner-only, after cancellation, with typed name confirmation; if a General section is added later, it moves there.

**API keys.** Table: name, prefix (never the full key), scopes, created by, created, last used, revoke. Create is a two-step dialog: name + scopes (Read workspace / Write issues / Admin, each explained in one line) + expiry (30/90/365 days, default 90). Step two reveals the key once with Copy and an explicit warning that closing loses it. Revoke confirms the key name and states that integrations using it stop immediately. Empty state explains what keys are for, with one example ("CI deploy" or "Nightly export") and Create key.

**Sign-in & security.** Password row (last changed, Change password form with current/new/confirm, rules shown before typing, paste allowed). MFA row (status badge, authenticator setup with QR, verify, recovery codes, regenerate). Sessions table: current session pinned as "This device," others with device, approximate location, last active, Revoke; "Sign out all other sessions" confirms. Admin block: require MFA, session length, allowed domains; fields managed by SSO are read-only with "Managed by Okta." Saving a policy previews the affected count ("8 members have not set up MFA and will be prompted at next sign-in") and the save bar repeats "Applies to all 40 members."

---

## 5. States

| State | Global behavior | Section-specific |
|---|---|---|
| **Default** | Rail, header, scope line, section content | — |
| **Loading** | Skeleton preserves rail and header geometry; content rows shimmer after 300ms, never a full-page spinner | Members table skeleton rows; Billing summary skeleton, not a blank card |
| **Empty** | Explanation + one action + one example; only where emptiness is a real first-use or no-results state | API keys first-use; invoices before first bill; member search no-results (echo query + clear); no sessions beyond current |
| **Partial** | Render what exists, mark the gap | 38/40 seats; 2 pending invites; email verification pending; past-due grace; 8 members without MFA; key expiring in 14 days |
| **Error** | Inline at the failed region, input preserved, one retry | Save failure keeps the dirty bar and values; invoice download failure offers retry; invite send failure keeps the dialog and addresses |
| **Success** | Inline "Saved" for rows/forms; toast only for dialog actions; undo where reversible | Invite sent, key created, member removed (toast, no undo for access), role change (undo 10s) |
| **Permission** | Named boundary + who can help + copyable contact; never a bare 403 | Member opens Billing/API keys; member sees Members read-only; admin-only policy block absent for members |
| **Offline** | Persistent banner; cached reads; mutations disabled with "Changes can't be saved while offline"; drafts kept and retried | Security mutations (password, revoke, policy) are blocked, never queued; notification toggles revert |
| **Dirty** | Sticky bar; rail navigation intercepts with Save / Discard / Cancel | Profile, billing details, workspace policy only |
| **Conflict** | "Dana changed this while you were editing" + Reload; no silent last-write-wins | Workspace policy, role change, billing contact |
| **Rate limited** | Stated wait, not a generic failure | Invite sends, key creation |

Rule: a toast is never the only channel for an error, and a save is never confirmed only by the control returning to rest.

---

## 6. Responsive behavior

| Width | Shell | Settings navigation | Content |
|---|---|---|---|
| ≥1200 | Sidebar 240 | Rail 220 | 680, left-aligned |
| 1024–1199 | Sidebar collapses to 56px rail | Rail 200 | 680 max |
| 768–1023 | Icon rail 56 | Horizontal section tabs, 44px, sticky under topbar | Full width, 680 max, 24px gutters |
| <768 | Topbar + drawer | `/settings` is a grouped list; section pages have Back to Settings | Full width, 16–24px gutters |

- **Mobile index.** Two groups (You, Workspace), each row 56px with section name, one-line scope, and chevron. It replaces the rail rather than shrinking it, because rare users need recognition, not a cramped column. Deep links still open the section directly.
- **Rows stack** below 640px: label and description first, control beneath, full width for text inputs; switches stay right-aligned on the label line when the label is short, and move below when it wraps.
- **Tables become cards** below 768px: name/role/status first, last active and 2FA as meta, actions in a visible kebab. No horizontal scrolling and no hidden columns without a detail view.
- **Primary actions** move to a bottom bar in the thumb zone on section pages (Invite member, Create key, Manage plan), above the safe-area inset, with content padding so nothing is covered. The save bar occupies the same position and never stacks with it.
- **Dialogs become full-height sheets** below 768px; typed confirmation stays a sheet with the field above the keyboard.
- **Touch:** 44×44 targets, 16px inputs to prevent iOS zoom, hover-only row actions become permanently visible, and no action depends on hover.
- **Text:** 40% expansion budget; long emails and workspace names wrap or truncate at the end with a copy affordance, never clipping the identifying part.

---

## 7. Accessibility

**Structure and semantics**

- One `h1` per section ("Billing"), `h2` per group, no skipped levels.
- Settings rail is a labelled `nav` ("Settings"); the current link carries `aria-current="page"`. Group labels are real headings, not styled text.
- Skip link to `main`; the topbar and rail are bypassed. Route change updates the document title, moves focus to the `h1` (`tabindex="-1"`), and announces the section in a polite live region.
- Native elements throughout: links navigate, buttons act, `role="switch"` only on a real button with Space/Enter and `aria-checked`. Table markup uses `caption`, `th scope`, and `aria-sort`.

**Keyboard and focus**

- Full path: skip link → rail → header action → content → save bar. No positive `tabindex`, no trap outside dialogs.
- 2px focus ring, 2px offset, ≥3:1 against both surface and accent. The sticky save bar must not obscure the focused row; `scroll-padding-bottom` equals its height.
- Dialogs trap focus, close on Escape, and return focus to the trigger. The destructive confirm focuses the text field, not the red button.
- Ctrl/Cmd+S saves an explicit-save section; Esc in a dirty section asks before discarding.

**Forms and errors**

- Visible labels above fields; placeholders are examples only. `aria-describedby` links helper and error text; `aria-invalid` on failure.
- Validate format on blur, presence on submit, clear on input after the first error. Profile and billing address get a top summary with links to each invalid field; focus moves to the first.
- Errors say what, why, and how to fix ("Enter a VAT ID in the format GB123456789, or leave it blank"), and the values remain.
- Correct `autocomplete` tokens: name, email, organization, current-password, new-password. Autofill and paste are never blocked.

**Announcements and color**

- Save status in a polite region ("Notification preference saved"); errors assertive; toasts never take focus.
- Status is triple-encoded: icon + text + color. Role badges read "Admin"; MFA reads "On"; past due reads "Payment failed." The rail's active state survives grayscale through fill, bar, and weight.
- Text ≥4.5:1, including 13px metadata; UI boundaries ≥3:1; disabled labels ≥3:1 and still readable. One accent hue; red reserved for error and destruction.

**Targets, reflow, motion**

- 24×24 minimum, 44×44 touch; switch hit area 44; row kebab 32 visual with 44 hit and an accessible name ("Actions for Dana Whitfield").
- Reflow at 320px and 400% zoom with no two-axis scroll: tables become cards, scope lines wrap, save bar remains reachable. Text at 200% does not clip.
- `prefers-reduced-motion`: no row or layout animation; save status fades ≤150ms or appears instantly. No motion is required to understand a state change.

---

## 8. Rationale

| Decision | Principles |
|---|---|
| Two-level rail, scope labels, no settings landing page | SCR-08, NAV-02, COG-01 |
| Scope line under every title | COG-10, SCR-01, BEH-04 |
| One save model per section, declared in the header | FORM-04, SEL-04, BTN-01 |
| Instant save for independent toggles; explicit save for multi-field groups | SEL-04, FORM-04 |
| Danger last, separated, typed confirmation for workspace closure | BTN-07, OVL-07, FLOW-07 |
| 680px content, 60ch descriptions | FORM-11, TYPE-04, SPACE-07 |
| Rows over cards; one surface, hairline dividers | GEST-03, GEST-06, SPACE-04 |
| Role select with a capability sentence | COG-03, COG-10, recognition over recall |
| Seat limit turns Invite into Add seats | BTN-05, FBK-12 |
| Empty states teach, never say "No data" | FBK-04, FBK-09 |
| Inline save status rather than a toast per toggle | FBK-06, PERC-08 |
| Error adjacent, input preserved | FBK-05, FLOW-04 |
| Admin policy previews who is affected | COG-09, BEH-10, error prevention |

---

## 9. What I deliberately did not do

- **No General, Integrations, Branding, or Audit log section.** They were not requested; adding them creates a flat eight-to-twelve item rail and competes with the six jobs that matter. Audit log is a data-heavy screen of its own.
- **No third navigation level and no settings search.** Six sections do not justify either. Search returns at roughly 12.
- **No custom roles or permission builder.** Three fixed roles cover a 40-person team; a permission matrix is an enterprise feature with a different mental model and failure mode.
- **No SSO/SCIM configuration UI.** IT configures it; showing a status and a contact is honest and avoids a half-built admin surface.
- **No per-row Save buttons.** They fragment the save model and produce "which save did I press?" uncertainty.
- **No modal for a toggle or a long form.** Modals are reserved for short blocking decisions (invite, key creation, revoke, plan review) and destructive confirmation.
- **No bulk CSV import in Members.** Import is a one-time onboarding act, not an ongoing setting; it belongs in setup, not here.
- **No appearance/theme settings.** Assumed product-level, not workspace-level; mixing them would add a seventh destination.
- **No invoice PDF viewer or payment-method editing in-app.** The provider portal owns card data; duplicating it adds PCI scope for no user gain.
- **No notification preview or "send test" in v1.** It implies a delivery guarantee we cannot make from the settings screen.
- **No API-key rotation reminders or scoped resource pickers.** Expiry plus last-used is enough for v1; rotation policy is a later, separate job.
- **No optimistic save for security or billing mutations.** Reversibility is too low; those wait for the server and show a truthful pending state.

---

## 10. Open questions

1. Is the member directory genuinely safe to expose to all members, or should it be admin-only in some sales-led accounts?
2. Does the product ship mobile push? If yes, the notification matrix becomes three columns and needs a mobile pattern (per-row sheet, not a squeezed grid).
3. Should Admins be allowed to cancel the plan, or only the Owner? The spec currently allows Admins to manage payment but restricts closure to the Owner.
4. Is workspace deletion a self-serve right in this market, or a support-assisted, legally reviewed flow? The placement assumes self-serve.
5. Do seats bill per active member or per invited seat? The meter and proration copy change materially.
