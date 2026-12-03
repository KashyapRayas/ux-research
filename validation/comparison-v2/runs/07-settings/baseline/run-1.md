# Settings — Design Specification

**Product context:** B2B SaaS workspace, 40-person team (~38 active seats, 2–3 admins, 1 owner).
**Scope:** Profile, Notifications, Members, Billing, API keys, Security.
**Deliverable:** Specification only. No code.

---

## 1. Context and design stance

At 40 people, settings stop being a preferences screen and become an **administration surface**. Three forces shape every decision:

1. **Two audiences, one URL space.** Most of the team touches only Profile and Notifications. A handful of admins live in Members, Billing, API keys and Security. A single flat list of six items reads as "all of this is mine to change," which is wrong for 37 of 40 people.
2. **Asymmetric risk.** A mistyped notification preference is a shrug. A revoked production API key, a removed last owner, or a downgraded plan is an incident. Destructive and irreversible actions need confirmation, consequence copy, and (for keys and security) re-authentication.
3. **Admin tasks are desktop tasks.** Inviting twelve people, reconciling an invoice, rotating a key — these happen at a desk with a keyboard. Mobile is for checking status and doing small edits, not bulk administration. The design is desktop-first and honest about it rather than pretending parity.

**Governing principle:** settings should make the *scope* of every change legible before the user acts — "this affects only you" vs. "this affects all 40 people" — and should never hide a consequence behind a toggle label.

---

## 2. Information architecture

Two groups, six destinations, one level deep. No nested settings-within-settings.

**Personal — affects only the signed-in user**
| Section | Contents |
|---|---|
| Profile | Name, avatar, job title, timezone, email (with verification), password entry point |
| Notifications | Per-channel (email / in-app / push) × per-event preferences; digest cadence; mute all |

**Workspace — affects everyone; role-gated**
| Section | Contents | Who can edit |
|---|---|---|
| Members | Roster, invites, roles, removal, ownership transfer | Owner, Admin |
| Billing | Plan, seats, payment method, invoices, billing contact, tax ID | Owner, Billing |
| API keys | Workspace keys: create, scope, rotate, revoke | Owner, Admin (create/revoke gated by re-auth) |
| Security | Password, MFA, active sessions, SSO status, workspace enforcement | Owner/Admin for workspace controls; self for personal |

**Routing:** `/settings/profile`, `/settings/notifications`, `/settings/members`, `/settings/billing`, `/settings/api-keys`, `/settings/security`. Every section is a real URL — deep-linkable, shareable in support threads, and correct on refresh. The nav marks the current item and the browser title reflects it.

**Group labels:** "Personal" and "Workspace" are persistent, non-collapsible headings in the rail. The group label is the permission signal: a Member sees Workspace items greyed with a lock and a tooltip ("Admins only"), not hidden — hiding them makes people think the feature doesn't exist and generates support tickets.

---

## 3. Layout

**Desktop (≥1024px)**
- Two-column shell inside the app chrome: **240px settings rail** (grouped nav, sticky) + **content pane**.
- Content is left-aligned, capped at **720px for forms** and **1040px for tables** (Members, Billing invoices, API keys). Long single-line inputs never span the full viewport; tables may.
- Each page opens with a **section header**: H1, one-sentence purpose, and a right-aligned primary action ("Invite people", "Create key"). Below it, settings are grouped into **cards** with their own subheads — no more than 4–5 cards per page.
- **Saving model is deliberately mixed and stated in the UI:**
  - *Toggles, selects, single-line preferences* save immediately, optimistically, with an inline "Saved" confirmation and a 5-second **Undo** toast.
  - *Multi-field forms* (Profile, billing contact) use a **sticky unsaved-changes bar** at the bottom of the pane with Save / Discard, and warn on navigation away.
  - This split matches user expectation: nobody expects an email-preference switch to need a Save button, and nobody expects a name/email/timezone form to save per keystroke.

**Rail behaviour:** the rail scrolls independently; the content pane owns the page scroll. On first load, focus lands on the H1 — not the first control — so screen-reader and keyboard users get orientation before tabbing.

---

## 4. Key components

**Setting row (the workhorse).** Label, one-line description in muted text, control right-aligned and vertically centred. Description explains the *effect*, not the mechanism ("Members will be asked to set up 2FA at next sign-in"). Rows are separated by hairlines, never boxed individually. A row that is locked renders its control disabled, plus a lock icon and a reason line — never a bare disabled state.

**Page header + section header.** H1, purpose line, primary action. Optional "You are an Admin" role chip for workspace pages so the user knows why they can see this.

**Members table.** Columns: Member (avatar, name, email), Role (inline select), Status (Active / Invited / Suspended), 2FA (set up / not), Last active, overflow menu. Above it: search, role filter, status filter, and a seat counter ("38 of 40 seats used"). Bulk selection enables "Change role" and "Remove" in a contextual bar. On narrow widths the table becomes stacked member cards.

**Invite dialog.** Multi-email input with chips, role selector defaulting to Member, optional personal message, and a live seat-impact line ("Inviting 4 people uses 42 of 40 seats — you'll be prompted to add seats"). Validates duplicates and already-members inline. Success state lists sent / skipped / failed per address rather than one ambiguous toast.

**Role select.** Owner, Admin, Member, Billing. Changing a role shows a one-line consequence ("Admins can invite members and manage API keys"). Demoting or removing the **last owner** is blocked with an explanation and a link to transfer ownership.

**Billing.** Current-plan card (plan name, seat count, renewal date, monthly/annual toggle), payment method (brand, last four, expiry, "Update"), billing contact email, tax/VAT ID, invoice table (date, amount, status, download), and a separated **Danger zone** for downgrade/cancel that lists what is lost (seats, features, API access) before the confirm button.

**API key table.** Name, masked key (`sk_live_…4f2a`), scopes, created by, created, last used, status; overflow for rotate/revoke. **Create** opens a two-step dialog: name + scopes + optional expiry, then a **reveal-once** screen with the full key, a copy button, and an unmissable "This is the only time you'll see this key." Leaving the screen is an explicit acknowledgement. Revoking a production key requires typing the key name. Rotate creates a new key and marks the old one "expiring in 24h" rather than killing it instantly.

**Security.** Password change (hidden/redirected when SSO is enforced), MFA card showing method, recovery-code count and regeneration, **active sessions** list (device, location, last active, Revoke; "Revoke all others"), SSO/SAML status card (configured or not, domain, whether enforcement is on), and workspace-level "Require 2FA for all members" with a clear enforcement date. Sensitive actions (MFA reset, session revoke-all, key creation, SSO enforcement) require **re-authentication within the last 15 minutes**, prompted in a modal rather than a redirect.

**Confirm dialog.** Title names the action and object ("Revoke 'Production ingest'?"), body states the consequence and whether it's reversible, destructive button uses the danger colour, cancel is focused by default.

**Toast / inline save state** and **empty states** are first-class components, specified in §5.

---

## 5. States

**Global**
- *Loading:* skeleton rows matching final layout; rail renders immediately so navigation never blocks.
- *Error loading section:* inline error card with Retry; rail stays usable.
- *Permission denied:* full-pane explanation with the required role and a "Request access" action — not a 403 page.
- *Read-only (plan limit / SSO-managed):* controls disabled with a reason line and a path forward ("Managed by your identity provider").
- *Saved:* inline check + "Saved" for 2s; undo toast for destructive-but-reversible changes (role change, notification mute).
- *Unsaved:* sticky bar, plus `beforeunload` guard on multi-field forms.

**Members:** empty (just you — invite prompt), no search results (clear filters), pending invite (Resend / Revoke), expired invite, suspended member, last-owner block, seat limit reached (invite disabled with "Add seats" link), domain-capture suggestion when inviting a colleague on the company domain.

**Billing:** no payment method, past-due banner with "Update payment" and grace-period date, trialing with days remaining, invoice download pending, cancel-scheduled (banner showing end date and "Reactivate"), seat-count mismatch warning when members exceed paid seats.

**API keys:** empty (explain what keys are for and link to docs), reveal-once, expiring-soon badge, revoked keys retained read-only for 30 days with who/when, create-at-limit blocked with reason.

**Security:** MFA not set up (prompt with skip-but-warn), MFA enforced but user not enrolled (blocking interstitial at next sign-in), recovery codes exhausted (regenerate prompt), SSO configured but not enforced, sessions empty, re-auth expired mid-action (preserve form state, re-prompt).

---

## 6. Responsive behaviour

- **≥1280px:** rail + content as described; tables at full width.
- **1024–1279px:** rail narrows to 200px; tables drop the "Last active" and "2FA" columns into the row overflow menu.
- **768–1023px (tablet):** rail becomes a **horizontal scrolling tab strip** under the page title, preserving the Personal/Workspace grouping via a divider; forms full width with 24px gutters; tables become two-line rows.
- **<768px (mobile):** settings index becomes a **list of destinations** grouped by Personal/Workspace (rail does not try to persist). Inside a section, a back link returns to the index. Member and invoice tables become **stacked cards**; bulk actions move to a select-mode toggle; API key reveal-once is a full-screen sheet with the key wrapped and copy pinned. Destructive confirmations remain full dialogs, never bottom-sheet-swipe-dismissable.
- Touch targets ≥44px; no hover-only affordances anywhere.

---

## 7. Accessibility

- Rail is a `<nav>` with an accessible name; groups are labelled lists; current page uses `aria-current="page"`. Icons are decorative and hidden from AT; every icon-only action has an accessible name ("More actions for Dana Whitfield").
- **Route changes move focus to the H1** and announce the new section via a polite live region. Toasts use `role="status"`; errors use `role="alert"`.
- All controls are native and keyboard-complete: no custom dropdowns without full listbox semantics; tables use real `<table>` with header associations, or an explicit grid pattern if interactive.
- **Never colour-only:** status uses text + icon (Active, Invited, Past due). Danger zones are labelled, not just red. Contrast meets 4.5:1 for text and 3:1 for UI boundaries; focus rings are 2px with 2px offset and never removed.
- Disabled controls are `aria-disabled` with a described reason so they remain discoverable by AT.
- Reveal-once key screen does not auto-copy silently; the copy button announces success, and the key is selectable text for manual copy.
- Modals trap focus, close on Escape, restore focus to the trigger, and carry `aria-labelledby`/`aria-describedby` tied to the consequence text.
- Reduced-motion respected; no timed dismissal of the reveal-once screen.

---

## 8. What I deliberately left out

- **Integrations, connected apps, webhooks** — a large surface with its own OAuth/permission model; deserves a sibling section, not a sixth card here.
- **Audit log** — genuinely needed at 40 people, but it is a read-only investigation tool with its own filtering and export; bundling it under Security would set the wrong expectation that Security is where you *review* rather than *configure*.
- **SSO/SCIM configuration itself** — Security shows status, enforcement and the domain; the IdP metadata editor belongs in an enterprise setup flow.
- **Custom roles / granular permissions** — four fixed roles cover 40 people; a permission matrix is a product, not a setting.
- **Appearance/theme, language, per-event notification matrix beyond the common events** — low value at this size; the notification matrix is deliberately capped at ~8 events to stay scannable, with "all other activity" as a catch-all.
- **Data export, workspace deletion, ownership-transfer detail screens** — referenced from Danger zones and linked out, because deletion/transfer are multi-step flows with their own confirmation and grace periods.
- **Usage/analytics dashboards** — reporting, not settings.
- **Mobile parity for bulk administration** — mobile supports inspection and single-item edits; bulk invite and invoice reconciliation are explicitly desktop tasks, and I chose not to design awkward compressed versions of them.
