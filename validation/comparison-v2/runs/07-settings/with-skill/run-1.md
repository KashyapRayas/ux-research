# Settings — Design Specification

## 1. Context & assumptions

**User:** 40-person B2B team: Owner (1), Admin (~2), Member (~37). Settings is a rare visit — monthly for members, weekly for admins. A wrong toggle is cheap; a wrong *scope* is expensive, and member, billing, and security actions are irreversible or customer-visible.

**Job:** *Find the one thing, know whether it affects me or everyone, change it, and know it saved.*

**Assumption:** desktop-first web app; existing 4px spacing, one accent, 4–6px control radius.

**Success:** a member finds "turn off comment emails" in <15s without touching policy; an admin invites a teammate in <30s; zero "did that save?" tickets.

---

## 2. Information architecture

Two levels, never three (`SCR-08`). Six sections grouped by **who the change affects**, not by database object.

| Group | Section | URL | Scope |
|---|---|---|---|
| **You** | Profile | `/settings/profile` | Only you |
| | Notifications | `/settings/notifications` | Only you |
| | Security | `/settings/security` | Only you |
| **Acme · 40 people** | Members | `/settings/members` | Everyone |
| | Billing | `/settings/billing` | Everyone (admin) |
| | API keys | `/settings/api-keys` | Everyone (admin) |

Rail 220px, 36px rows, 13px labels, 11px group labels. Active state: fill + weight + 2px left bar, never hue alone (`NAV-02`, `COLOR-03`).

**Scope is stated three times:** rail group, a header chip (`Only you` / `Everyone at Acme`), and one consequence line ("Members can see each other's email addresses"). Destructive buttons name the object and blast radius ("Remove Dana from Acme").

Sections are URL-addressable; Back moves one section. Admin-only sections stay visible to members as locked rows with "Ask an admin" — hiding them dead-ends deep links. A member deep-linking to Billing gets a permission screen, not a redirect.

**The trap:** Profile, Notifications, and Security are personal despite sitting beside workspace settings. The grouping is the guardrail; the chip is the second. A member visiting Members still sees the roster, read-only.

---

## 3. Layout, hierarchy, tokens

Content 680px, forms 600px, left-aligned under the rail. `h1` 22/600, strapline 13 muted, sections 40px apart (`SPACE-04`). Rows 56px: label 15/16, one-line description 13 muted, control right-aligned, inputs ≤320px. In-row gaps 8px, group gaps 24px (`GEST-01`); two weights plus 600 (`TYPE-03`). Red only for destructive and error (`COLOR-10`); status badges are icon + text + tint. Section actions sit top-right of the header, saves end the form, destructive actions 48px below a rule, ghost-styled (`BTN-07`, `SCR-05`).

---

## 4. Per-section save models

One model per section, announced in a persistent 12px line at the top of the pane. Mixing models inside a section is the defect this page exists to prevent (`FORM-04`, `SEL-04`).

| Section | Model | Feedback | Exit guard |
|---|---|---|---|
| Profile | **Explicit** — name, title, timezone, avatar; 64px sticky bar | "Saving…" → "Saved" → "All changes saved" | Dirty state triggers discard confirm |
| Notifications | **Instant per row** | Row "Saved" 1.5s + 5s Undo; revert on failure | None |
| Members | **Action-based** — each action one transaction | Optimistic role change with rollback; invite → pending row; remove → confirm | N/A |
| Billing | **Stated per block:** plan = confirm then checkout; card = explicit save in drawer; billing email = instant + verification | Receipt block; "Card ending 4242 saved"; "Verify your new address" | Card drawer guards unsaved fields |
| API keys | **Create/revoke only** — keys immutable | One-time reveal; revoked row keeps a timestamp | Secret modal ignores scrim click |
| Security | **Explicit per form** — password, MFA wizard; session revoke instant | "Other sessions signed out"; recovery codes; row removal + 5s undo | Password fields preserved on error |

**Why not autosave everywhere:** multi-field identity data needs a commit point so an edit can be abandoned (`FORM-04`). **Why not save buttons everywhere:** a Save beside a toggle manufactures the doubt we are removing (`SEL-04`).

**Locked controls** (security email, critical notices, SSO-managed fields) are read-only with a lock and one-line reason, never disabled-and-mysterious (`BTN-05`, `COLOR-09`). Security and billing-event notifications cannot be disabled; state that as policy, not a broken toggle.

---

## 5. States

| State | What the user sees |
|---|---|
| **Loading** | Rail from cache; 3 skeleton rows at 56px, no spinner |
| **Empty** | API keys: explanation + "Create key" + greyed example row. Invoices: "Your first invoice appears after the trial." Never "No data" |
| **Permission denied** | Title, lock, "You need the Admin role to view billing. Ask your workspace owner." + copy-request link. No form, no redirect |
| **Partial** | Past-due banner with pause date and "Update payment method"; "Invited 3 days ago · Resend"; "Verifying domain · 2 of 3 records" |
| **Error** | Inline by the field: red border + icon + "Couldn't save — you're offline. Your change is kept." + Retry; input preserved. Never toast-only (`OVL-05`) |
| **Offline** | Persistent bar; instant toggles visibly revert and announce; forms keep drafts and re-enable Save on reconnect |
| **Success** | Inline and proportional: field "Saved", a completed invite row, a plan receipt. No toast for routine saves (`FBK-06`) |
| **Read-only** | Role-locked and policy-locked look identical: muted, no border, lock + reason on focus |

All controls define default / hover / focus-visible / active / disabled / loading (`BTN-10`); tables carry sort state and `aria-sort`.

---

## 6. Edge cases that decide the design

1. **Sole owner leaves or demotes.** Blocked with "Transfer ownership" as the only path. Same for the last admin on admin actions.
2. **Seat limit reached.** Invite validates, submit returns "You're using 40 of 40 seats" with inline "Buy 5 more" — not a generic 402.
3. **Invitee already a member or domain-captured by SSO.** "Dana is already a member — change her role instead" with a link, not a duplicate row.
4. **Email change.** New address shows "Pending verification" while the old stays active; resend and cancel visible.
5. **Admin edits own role or removes self.** Confirm names the loss ("You'll lose billing access immediately") and requires another admin to exist.
6. **Concurrent admin edits.** Role changes are last-write-wins but show "Updated by Sam 2m ago"; a stale remove returns "Dana was already removed."
7. **API key secret.** Shown once, mono, Copy with confirmed state, "I've stored this key" required before Close; warns it cannot be retrieved.
8. **Revoking a key in use.** Confirm names the key and last-used time, states integrations will fail; offer "Create replacement" for 5s after.
9. **SSO enforced retroactively.** Warn which members lack SSO identities and offer an exemption list before commit.
10. **Role changed mid-edit.** Save returns 403, preserves input, offers Reload.
11. **Billing email vs login email.** Visibly distinct; the former receives invoices and is not a credential. **Timezone change** immediately updates displayed timestamps — visible proof it worked.

---

## 7. Responsive behavior

- **≥1100px:** rail + 680px pane.
- **768–1099px:** 200px rail, content fluid; tables drop "Last active" first (`TBL-10`).
- **<768px:** two-screen pattern — a settings **index** (six rows showing current values) → **section** full-screen with back. No horizontally scrolling rail. Save bar 64px above `env(safe-area-inset-bottom)` using `100dvh` (`FORM-10`).
- **Tables** collapse to stacked cards: name + role badge, email and status, actions visible (never hover-only).
- **Danger zones** take their own screen at 320px. Toggles, role selects, and row actions ≥44px touch, ≥24px pointer.

---

## 8. Accessibility

Rail is a labelled `nav` with `aria-current`; one `h1` per section, `h2` per block; focus moves to the `h1` on section change and is announced politely (`A11Y-07`, `A11Y-11`). Save status is a `role="status"` region created before messages. Toggles are real switches labelled by the row title, whole row clickable (`SEL-02`); role select is native. Tables use `th`/`scope`. Modals trap focus, close on Escape except secret reveal, and restore focus to the invoking row (`OVL-02`). Text 4.5:1, UI 3:1; 2px focus ring at 2px offset, never obscured by the sticky bar (`A11Y-01`, `A11Y-03`). Reflow verified at 320px and 400% zoom; errors linked via `aria-describedby`; offline and permission states are text, not color.

---

## 9. Deliberately left out

- **Workspace deletion.** Irreversible; needs typed confirmation and export. Owner-only at `/settings/danger`, not here.
- **Integrations, audit log, custom roles, SCIM, workspace rename/logo.** Each is a destination with its own permissions; folding them in pushes the rail past seven and blurs "you vs everyone."
- **Appearance and density.** Product preference, not team setting; belongs in the avatar menu.
- **Per-project notification overrides and previews.** They need an object picker and triple the matrix.
- **Invoice PDF design, tax exemption, usage analytics.** Billing shows plan, seats, payment, email, history; invoice records link out.
- **Member detail pages.** Rows expand in place.

**Rationale:** `SCR-08` two levels, `FORM-04` explicit save model, `SEL-04` switch implies immediate, `BTN-07` destructive separation, `FBK-09` distinct states. **Residual risk:** whether undo-based autosave reads as safe to non-technical members; test it.
