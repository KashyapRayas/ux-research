# Layer 1 — Atomic Components & States

The atomic layer is the physics of the interface. Every component is a contract: appearance predicts behavior, state predicts outcome, feedback closes the loop before the user wonders. The bar is dense, precise, keyboard-first product UI — Linear, Vercel, Stripe, Raycast, GitHub.

Use this diagnostically, not decoratively. A component is done when every state is specified, every number intentional, and every failure mode answered — not when the screenshot looks right. Numbers are defaults for pointer-first desktop UI; deviations must be deliberate and consistent.

---

## 0. Cross-cutting physics

### The twelve-state model

Every interactive atom must define these states. Missing states are where UX dies.

| State | What changes | Rule |
|---|---|---|
| Default | Resting appearance | Must read as interactive without hover |
| Hover | +1 surface step or border step | Preview only; never the sole carrier of information |
| Focus-visible | 2px ring, 2px offset | Keyboard only (`:focus-visible`); 3:1 against adjacent colors |
| Active/pressed | −1 step or scale 0.98 | Must be distinct from hover and selected |
| Selected | Fill, check, or indicator | Separate channel from focus; persists when focus leaves |
| Disabled | Reduced emphasis | Not focusable; must explain why or be replaced |
| Loading | Spinner, skeleton, or progress | Geometry must not shift; `aria-busy="true"` |
| Error | Border + icon + message | Attached to the field, not only a toast |
| Success | Check or confirmation | Brief, specific, not a green border on every field |
| Empty | Explanation + action | Designed, not "No data" |
| Read-only | Muted surface, selectable text | Focusable and copyable; not the same as disabled |
| Indeterminate | Mixed dash or looping bar | A third value, not a loading state |

Two distinctions carry most of the weight. **Selected is not focused**: selection is a persistent value; focus is a transient pointer. Use fill/check for selection and a ring for focus, never the same visual for both. **Disabled is not unavailable**: disabled removes the control from the keyboard and explains nothing; unavailable should stay focusable with `aria-disabled="true"` and a reason in a tooltip or helper text. Prefer enabled controls that validate on submit over disabled controls that leave the user guessing.

### The numbers ladder

Use a 4px base unit and an 8px rhythm: 4, 8, 12, 16, 24, 32, 40, 48, 64.

- **Control heights:** 28 compact, 32 default dense product, 36 comfortable, 40 form/marketing, 44 iOS touch, 48 Material touch.
- **Type:** 11px absolute minimum for metadata, 12 caption, 13 dense UI, 14 default UI, 16 mobile input and body, 20 section, 24 page. Line-height 1.4–1.5 for UI, 1.5 for body.
- **Radius:** 4 small, 6 controls, 8 cards/popovers, 12 modals, 999 pills.
- **Spacing:** label→field 6–8px; field→help 6px; field→next field 16–24px; section→section 32–48px.
- **Contrast:** 4.5:1 for body text, 3:1 for large text (≥24px, or ≥18.66px bold) and for UI boundaries, icons, and focus indicators. Placeholder text is text: 4.5:1.
- **Targets:** 24×24 CSS px minimum (WCAG 2.5.8 AA); 44×44 preferred and required for AAA/touch (2.5.5); Apple HIG 44pt; Material 48dp.
- **Motion:** 100–150ms micro-interactions, 150–200ms popovers, 200–300ms modals/drawers. Ease-out on enter, ease-in on exit. Honor `prefers-reduced-motion`.
- **Response:** <100ms feels instant; <1s keeps flow; >1s needs a busy indicator; >10s needs determinate progress and a cancel path.

### Affordance and signifiers

An affordance is what an object allows; a signifier makes that allowance visible. Filled reads "press"; underline reads "navigate"; a border reads "type"; a chevron reads "more." Every atom needs one dominant signifier. If it looks like a button but navigates, the signifier lied. If only the text has hover, the hit area lied. If an icon has no label or tooltip, the signifier is missing.

### Psychology stack

| Principle | Design consequence |
|---|---|
| Fitts's law | Important targets are large and close; destructive targets are never adjacent to primary ones |
| Hick's law | Every choice costs time; cap visible actions at 5–7, use search for long menus |
| Gestalt proximity | Label, field, help, and error are one unit; whitespace separates groups |
| Von Restorff | One primary button per view; the exception stays salient only if rare |
| Doherty threshold | Feedback under 400ms preserves flow; under 100ms feels direct |
| Goal gradient | Show progress and the next step; people accelerate near completion |
| Loss aversion | Never discard input; confirm destructive actions; offer undo |
| Recognition over recall | Show options and recent items instead of requiring memory |
| Error prevention | Constrain input, disable invalid dates, confirm irreversible actions |

---

## 1. Buttons

**Job.** Commit an action, trigger a command, or submit. The label is a promise; visual weight is the probability the user should pick it.

**Anatomy.** Container, label, optional leading icon, trailing chevron or shortcut hint, focus ring, loading spinner. A split button adds a 1px divider and a chevron segment that opens a menu.

**Variants.** **Primary** (filled, one per view), **secondary** (outline or tonal, the default for most actions), **tertiary/ghost** (text-only until hover, for toolbars), **link** (navigates; if it acts, it is a button), **destructive** (red only when irreversible).

**States.** Default; hover (+1 surface step); active (scale 0.98 or −1 step); focus-visible (2px ring, 2px offset); selected (toggle buttons fill or check); disabled (not focusable, still ≥3:1 label contrast); loading (14px spinner, width locked, `aria-busy`, disabled to prevent double submit but focus retained); success (brief check, then settle).

**Numbers.** Heights 28/32/36/40. Horizontal padding 12px (16px for primary). Icon 16px at 32px height, 20px at 40px. Icon-label gap 6–8px. Radius 6px. Minimum text width 64px; icon buttons 32×32 visual with a 44×44 touch hit area. Groups: 0 gap with shared 1px borders; separated groups 8px. Split button: main action ~70%, chevron 28px.

**Psychology.** Fitts (size and proximity), Von Restorff (the primary is the only loud thing), Hick (too many buttons produce paralysis), affordance (fill/raise = press), feedback (pressed state confirms the click landed), goal gradient (progress reduces abandonment).

**Failure modes.** Three primaries; disabled primary as validation; unlabeled icon buttons; 24px hit areas; ghost buttons on busy backgrounds; red for reversible actions; loading buttons that collapse width; double submission; `<div>` buttons; `<a href="#">` with onClick; ambiguous "OK/Cancel"; hover-only row actions on touch.

**Diagnostic.** Squint: is there exactly one obvious next action? Then Tab to it and press Enter — does it match a click?

---

## 2. Text entry

**Job.** Capture free-form data with minimum transcription error and maximum recoverability.

**Anatomy.** Persistent external label, control, optional prefix/suffix, help text, error text, character counter, optional clear button.

**Variants.**
- **Text input:** one line, 32–40px tall.
- **Textarea:** minimum 3 rows (80px), vertical resize, auto-grow to 8–12 rows, counter.
- **Search:** 32px, 16px magnifier, clear button, `/` or ⌘K shortcut, 200–300ms debounce, Escape clears.
- **Combobox/autocomplete:** input plus listbox; typeahead; Up/Down; `aria-activedescendant`; free text only when explicitly allowed.
- **Masked input:** format as the user types; never reject keystrokes; show an example; allow paste.
- **OTP/PIN:** six 40–48px boxes with 8px gaps, or one input with visual separators (better for paste and screen readers); `inputmode="numeric"`, `autocomplete="one-time-code"`.
- **Tags/chips input:** 24–28px chips, 8px gaps; Enter or comma commits; Backspace removes; paste splits.
- **Rich text:** 32px sticky toolbar, keyboard shortcuts, Markdown fallback, paste sanitization.

**States.** Default; hover (border +1 step); focus (border accent + ring); filled; read-only (focusable, selectable, muted surface); disabled; error (red border, 14–16px icon, message below); success (subtle check, not a green field); loading (inline spinner for async validation).

**Numbers.** Height 32/36/40; horizontal padding 8–12px; font 14px (16px on mobile to prevent iOS zoom); label 12–13px medium with 6px gap; help/error 12px with 4–6px gap; border 1px, focus adds a 2px ring; radius 6px; textarea min-height 80px; counter 11–12px, right-aligned; line length 60–75ch.

**Psychology.** Recognition over recall (persistent labels), cognitive load (one column, grouped fields), Gestalt proximity (label belongs to its field), error prevention (correct `type`, `inputmode`, `autocomplete`), feedback (inline validation), serial position (first and last fields are remembered best).

**Failure modes.** Placeholder used as label; label that disappears; missing `autocomplete`; wrong input type; validation on every keystroke; error that clears only on blur; disabled submit with no explanation; 28px inputs on mobile; multi-column forms; OTP that blocks paste; masks that fight the user; counters that appear only at the limit; red border with no message; error not linked by `aria-describedby`.

**Diagnostic.** Fill the form using only Tab and a screen reader: is the label announced, the error announced, and the value preserved after failure?

---

## 3. Selection controls

**Job.** Capture a choice with the least ambiguity about what is selected and when it takes effect.

- **Checkbox:** independent binary or multiple selection. 16px box, 2px radius, 8px gap to label, whole row clickable, 24px minimum target (44px touch). States: unchecked, checked, indeterminate, disabled, focus, error. `aria-checked="mixed"` for indeterminate.
- **Radio:** exactly one of a set. 16px circle, 8px gap; arrow keys move and select; one tab stop; clicking the selected radio never deselects.
- **Switch:** immediate on/off effect. 32×18 or 36×20px, 14–16px thumb, 2px inset; label left, switch right; optimistic update with rollback. Never use a switch for a change that requires Save.
- **Slider:** approximate value. 4px track, 16–20px thumb, 24px hit area, value bubble on drag, min/max labels; arrows ±1, Page ±10, Home/End. Use a stepper when precision matters.
- **Stepper:** precise numeric value. 32px tall, 28px − / + buttons, direct entry, clamping, long-press repeat.
- **Select:** native for fewer than ~7 options and on mobile; custom listbox for search or multi-select. 32px tall, 8px padding, 16px chevron; menu max-height 320px, 8 items visible, 32–36px rows, typeahead, optional groups.
- **Multiselect:** chips inside the field, "+N" overflow, "Select all," and a "3 selected" summary that can be expanded.

**States.** Default, hover, focus-visible, checked/selected, indeterminate, disabled, error, loading (async options).

**Numbers.** Checkbox/radio 16px with 8px label gap; switch 32×18 or 36×20; slider track 4px, thumb 16–20px; stepper 32px; select row 32–36px; all targets ≥24px, 44px on touch; 8px between independent choices, 4px between tightly related ones.

**Psychology.** Hick (fewer visible choices), default effect (pre-selection is powerful and ethically dangerous), recognition over recall, loss aversion (opt-out framing), direct manipulation (slider), feedback (switch moves immediately).

**Failure modes.** Switch for a save-required setting; checkbox for an immediate effect; radio with no default; a 200-option select with no search; custom select that loses typeahead; multiselect that hides the selection; slider for exact values; stepper without direct input; 14px checkbox with 2px gaps; label not clickable; color-only selection; indeterminate not exposed to assistive tech.

**Diagnostic.** Without clicking, can you tell what is selected, what takes effect immediately, and what needs saving?

---

## 4. Date, time, and file input

**Date picker.** Job: enter a date with confidence. Anatomy: text input, calendar trigger, popover with month navigation, 7-column grid, today marker, clear. Numbers: input 32–40px; calendar 280–320px; day cells 32–36px (never below 24); 4px gaps; 8px offset. Keyboard: arrows move days, PageUp/Down change months, Enter selects, Escape closes; `role="grid"`, `aria-selected`. Psychology: recognition over recall, spatial memory, error prevention (disable invalid dates), Fitts. Failures: ambiguous formats (03/04/05), calendar-only birthdates, no typed input, timezone confusion, no min/max. Diagnostic: can a keyboard user type `2026-12-03` without opening the calendar?

**Time picker.** 12/24-hour locale awareness, typed input, stepper or list; avoid scroll-wheel traps; state the timezone when it matters.

**File upload/dropzone.** Job: get a file in with minimal friction. Anatomy: dropzone, browse button, per-file row, progress, remove, retry, size/type hints. States: idle, dragover, uploading, success, error, too large, wrong type. Numbers: dropzone min 120px tall, 2px dashed border, 8px radius, 24px icon; file row 40–48px; progress 4px; state the max size before upload. Psychology: direct manipulation, feedback, error prevention, Fitts. Failures: no dragover state, no per-file progress or retry, a clear button that cancels everything, client-only `accept`, no image paste. Diagnostic: drop a 50MB PDF — do you know it is too large before waiting 30 seconds?

---

## 5. Labels, help, and validation

**Job.** Tell the user what to enter, how to enter it, and what went wrong — without making them remember anything.

**Anatomy.** Label (external, persistent), optional marker, help text, control, inline error/success, counter, and a form-level summary.

**Rules.**
- **Labels** are sentence case, 12–13px medium, 6–8px above the field, programmatically associated, and clickable. Never inside the field as the only label.
- **Placeholders** are examples only ("e.g. jane@acme.com"), never instructions, and meet 4.5:1. They disappear; labels do not.
- **Helper text** is 12px, muted but ≥4.5:1, always visible for format rules, and linked with `aria-describedby`.
- **Validation timing:** validate format on blur, required on submit, and clear the error on the next keystroke after correction. Never validate an empty field on first focus. Use positive validation (a check) on high-stakes fields.
- **Error messages** say what happened, why, and how to fix it: "Enter a date after today," not "Invalid input." Preserve every value; never blame the user.
- **Summary errors** sit at the top of long forms, list each error as an anchor link, and move focus to the first invalid field; inline messages stay adjacent to their field.
- **Required indicators:** if most fields are required, mark the optional ones; otherwise use an asterisk plus a visible legend. Never rely on color or the asterisk alone.
- **Character counts** appear within 20% of the limit or always for hard limits ("82/100"); announce politely, not per keystroke.
- **Read-only vs disabled:** read-only is focusable, selectable, and copyable; disabled is not and needs a reason.

**Numbers.** Form width 400–560px, single column; field gap 16–24px; section gap 32–48px; label 12–13px; help/error 12px; summary 14px; error icon 14–16px; error border 1px plus a 2px ring.

**Psychology.** Gestalt proximity (label-field-help-error is one unit), error prevention, feedback timing, cognitive load, loss aversion (never lose input), peak-end (recovery defines the memory).

**Failure modes.** Placeholder-only labels; validation on the first keystroke; summary without links; focus not moved to the first error; generic messages; red-only errors; asterisks with no legend; disabled submit; multi-column layouts; reset buttons; CAPTCHA with no alternative.

**Diagnostic.** Submit an empty form: can you find every error, fix it without blind scrolling, and is your data still there?

---

## 6. Links, breadcrumbs, tabs, and disclosure

**Links vs buttons.** A link navigates to a URL; a button performs an action. Links go in the tab order, support middle-click and open-in-new-tab, and show a URL on hover. Buttons do not. In prose, links are underlined (color alone fails WCAG 1.4.1); in navigation, underline on hover plus a persistent active state is enough. Never use `<a href="#">` with an onClick.

**Breadcrumbs.** 13–14px, 8px separators, home icon optional, collapse the middle with an ellipsis menu, current page is text not a link, `aria-label="Breadcrumb"` plus structured data. Failures: history instead of hierarchy; every crumb the same weight; no current-page state.

**Tabs.** Switch views in place. 32–40px tall, 2px active indicator, 8–12px gaps, roving tabindex, arrows + Home/End, `aria-selected`, panel labelled by its tab. Overflow: horizontal scroll with a fade and a "More" menu — never wrap. Five to seven tabs maximum. If the tab changes the URL and should be shareable, it is navigation and should be a link, not a tab.

**Segmented control.** Two to five mutually exclusive views in the same context. 28–32px tall, 2–3px inner padding, selected segment raised or filled. Not page navigation; not more than five.

**Accordion/disclosure.** Progressive disclosure of secondary content. 40–48px header, 16px chevron rotating 180°, `aria-expanded`, content after the trigger in the DOM. One open for FAQs, many for settings. Never hide critical information or the only path to an action; deep links open the relevant item.

**Psychology.** Information scent, spatial memory (tabs preserve position), Hick (limit visible tabs), progressive disclosure, Jakob's law, Gestalt common region.

**Failure modes.** Tabs that navigate; accordions holding primary content; 12 tabs; wrapping tabs; no arrow keys; active tab indicated only by color; breadcrumbs as history; link styled as a button; button that navigates; "click here."

**Diagnostic.** Middle-click every tab: does it open a new page (link) or nothing (tab)? The behavior must match the visual promise.

---

## 7. Tooltips, popovers, menus, and command palettes

**Tooltip.** Names or describes an icon or truncated text. 300–500ms hover delay, 0ms on keyboard focus, 8px offset, max 240–280px, 12px text, `role="tooltip"`, `aria-describedby`; Escape dismisses. Never interactive, never the only label, never essential information.

**Popover.** Interactive floating panel: click trigger, focus moves in, Escape closes, focus returns, 8px offset, 320–400px max, collision detection. For filters, small forms, and pickers — not content that deserves a page.

**Hovercard.** Preview on hover: 300–500ms delay, dismiss on mouseleave/Escape, never the only path to critical actions, never on touch-only devices.

**Context menu.** Right-click or Shift+F10. 32–36px rows, 8px padding, 16px icons, destructive items separated at the bottom, arrow-key navigation, `role="menu"`.

**Dropdown menu.** Trigger plus menu: 32–36px rows, 8–10 visible before scrolling, groups and separators, checkable items, submenus on hover/Right, Escape closes all levels, one tab stop with arrow navigation, typeahead. For commands, not navigation.

**Command palette.** ⌘K or Ctrl+K. 640px wide, 48px input, 36–40px rows, grouped fuzzy results, 8–10 visible, recent items, a helpful empty state, full keyboard operation. It should search actions and objects, not just pages. Show the shortcut next to each command; this is how users learn the keyboard layer.

**Psychology.** Hick (search beats scanning), recognition over recall (visible command names), Fitts (large rows), progressive disclosure, flow (keyboard keeps hands in place), change blindness (transient overlays need contrast).

**Failure modes.** Tooltip as the only label; hover-only actions; 30-item menus; no keyboard support; popovers that trap focus; palettes that only navigate; no empty state; hijacking the native context menu; tooltips that never dismiss on touch; z-index wars; menus clipped by `overflow: hidden`.

**Diagnostic.** Unplug the mouse: can you open, navigate, and dismiss every overlay with the keyboard alone?

---

## 8. Status, progress, and feedback

**Badges.** Counts or status: 20px tall, 11–12px text, 4–6px padding, 999px radius, cap at "99+"; color plus text, never color alone; `aria-label` for counts.

**Tags/pills.** Categorical metadata: 24–28px tall, 4–6px gaps, removable with a 16px × and a 24px hit area. Clickable tags need a hover state; otherwise they are labels.

**Avatars.** 20/24/32/40/48px, initials fallback, 1px ring, 8px presence dot with a 2px surface ring, stacked overlap −8px, `aria-label` with the name.

**Status dots.** 6–8px, always paired with a label or tooltip, ≥3:1 against the background.

**Progress bar.** 4–8px tall, determinate with `aria-valuenow/min/max`, indeterminate loop 1.5–2s, label above ("Uploading 3 of 12"), never animate from 0 when the value is known. Determinate for >10s or known steps; indeterminate only when duration is genuinely unknown.

**Spinner.** 14–16px inline, 20–24px section, 32–40px page. Delay 300–1000ms before showing to avoid a flash; `aria-busy`; add "Loading…" text after 2s. No spinner under 300ms.

**Skeleton.** Match the final layout's geometry (line lengths, image blocks, card shapes), 3–5 block types, 1.5–2s shimmer, no shimmer under reduced motion, only for <10s loads. A frame-only skeleton is a spinner with extra steps.

**Toast.** Bottom-right desktop, top mobile, 360–420px max, 5s default, pause on hover/focus, errors persist until dismissed, maximum 3 stacked, `role="status"` or `role="alert"` (sparingly), optional action. A toast is a notification, not an error channel.

**Inline alert/banner.** Info, success, warning, danger: icon + title + body + action, 12–16px padding, 6–8px radius, `aria-live` for dynamic updates, not dismissible when critical.

**Psychology.** Visibility of system status, change blindness (transient toasts), memory decay (persistent errors), Von Restorff (status color), goal gradient (progress), peak-end (final confirmation), Doherty threshold.

**Failure modes.** Toast-only errors; unlabeled spinners; infinite spinners; mismatched skeletons; progress that jumps backward; a success toast covering the next action; color-only status; errors that auto-dismiss in 3s.

**Diagnostic.** Trigger a failure, look away for 10 seconds: is the error still discoverable and actionable when you look back?

---

## 9. Dialogs, drawers, and confirmation

**Modal dialog.** Blocks the page and focuses attention. Max width 480–560px (400 small, 720 large), 24px padding, 16–18px title, 14px body, footer right-aligned with primary on the right and 8px gaps. Overlay 40–60% black. Focus trap, Escape closes, focus returns to the trigger, `aria-modal="true"`, scroll lock, initial focus on the title or first field — never on a destructive button. Only for decisions that genuinely block the flow.

**Drawer/sheet.** 320–480px side panel, or a bottom sheet at 60–90vh. For detail and contextual editing without losing the page. Same focus rules. A visible drag handle for sheets; swipe-to-dismiss with a cancel path. Never nest drawers.

**Confirmation dialog.** Only for destructive, irreversible, or high-cost actions. Title names the action ("Delete 3 repositories?"), body states the consequence and what cannot be undone, the primary repeats the verb ("Delete repositories"), Cancel is the safe default and receives initial focus, and high-severity actions require typed confirmation. For reversible actions, prefer undo.

**Psychology.** Interruption cost, loss aversion, focal attention, Hick (two choices maximum), error prevention, peak-end.

**Failure modes.** A modal for every edit; nested modals; no focus trap; focus lost on close; Escape not working; backdrop click closing a destructive dialog; "Are you sure?" with no consequence; default focus on Delete; red for reversible actions; a drawer covering the thing it edits.

**Diagnostic.** Open the dialog, press Escape, then Tab: where is focus, and did anything change without confirmation?

---

## 10. Tables, lists, cards, and pagination

**Table.** 32px compact, 40px default, 48px comfortable rows; 32–40px sticky header with an opaque background; 8–12px cell padding; numerics right-aligned with `tabular-nums`; a 12px sort indicator; hover row; selected row tint plus checkbox; sticky first column with a scroll shadow; 8px column-resize handles; a density toggle; explicit loading, empty, and error states; a caption for screen readers.

**Selection.** The header checkbox is tri-state. Shift-click selects a range. When anything is selected, a bulk bar replaces the toolbar, states the count ("3 selected"), separates destructive actions, avoids layout shift, and always offers clear selection. Distinguish "select all on this page" from "select all 340 matching" — a classic destructive ambiguity.

**Pagination.** 20/25/50/100 per page, a page-size selector, "1–25 of 340," previous/next plus page numbers, disabled at the bounds, sort and filters preserved in the URL. Prefer it for tables, admin, and goal-directed lists.

**Lists and cards.** Lists: 40–56px rows, leading icon/avatar, primary and secondary text, trailing metadata or action, hover and selected states, keyboard navigation. Cards: 8px radius, 1px border, 12–16px padding; the whole card is clickable only if it has one action, otherwise link the title; hover lift 1–2px; never nest interactive elements.

**Data grid.** Editable cells, arrow-key navigation, Enter to edit, Escape to cancel, Tab to commit, roving tabindex, `role="grid"`, virtualization above ~100 rows.

**Infinite scroll.** Only for feeds and exploration. Keep the footer reachable, use "Load more" for goal-directed lists, preserve scroll on back, announce new items, virtualize above ~100 rows. Infinite scroll plus filters is a trap: users lose their place and cannot tell what they have seen.

**Psychology.** Gestalt common region (rows), proximity (columns), similarity (status), F-pattern scanning, Hick (column choice), goal gradient (pagination progress), sense of control (load more beats infinite).

**Failure modes.** Div tables; missing `scope`; sort with no indicator; selection lost on page change; sticky headers without backgrounds; truncated cells with no tooltip; horizontal scroll with no affordance; pagination that resets filters.

**Diagnostic.** Sort, select three rows, change page, come back: are your selection, sort, and scroll position still intelligible?

---

## 11. Micro-affordances

**Tri-state checkbox.** The parent shows mixed when some children are selected. Clicking a mixed parent selects all; it should not cycle unpredictably. Indeterminate is set programmatically.

**Drag handles.** 16px grip with six dots, `cursor: grab`/`grabbing`, 24px hit area, a keyboard alternative (move up/down with announcements), and a live position announcement. `aria-grabbed` is deprecated; use grabbed state plus instructions.

**Resize handles.** 8px hit area, 1px visual line, `cursor: col-resize`, double-click to reset, arrow keys to resize. A 2px hit area is a bug.

**Scrollbars.** 8–10px, thumb ≥3:1 against the track, never hidden on desktop; custom scrollbars must preserve wheel and keyboard behavior.

**Truncation and overflow.** CSS ellipsis; a tooltip only when truncation actually occurs; middle truncation for IDs and paths; never truncate the only label; keep the full value in `aria-label`. Overflow tabs scroll with a fade plus a "More" menu; never wrap. An unrecoverable ellipsis is data loss.

**Psychology.** Affordance (grip dots signal draggability), direct manipulation, Fitts, feedback (cursor change), recognition (truncation indicator).

**Failure modes.** Drag-only reordering; 2px resize handles; hidden scrollbars; truncation with no tooltip; ellipsis on the wrong side; a "…" that is not clickable.

**Diagnostic.** Try to reorder and resize using only the keyboard: if you cannot, it is not done.

---

## 12. Empty, error, and permission states

**Empty (zero-data).** Explain what will appear, why it is valuable, and the one primary action to create it; offer a template. "No data" is not an empty state. Distinguish first-run empty (onboarding) from cleared empty (success) and filtered empty (no results).

**No results.** Echo the query, show active filters as removable chips, suggest a broader search, and offer a way out.

**Error.** Say what happened, why, what to do next, and provide retry plus an error code and support path. Preserve state and input. Distinguish user error (fixable) from system error (not the user's fault).

**Permission denied.** State which permission or role is required, who can grant it, and a "Request access" action. Do not disguise it as a 404 unless security requires it; a blank page is never acceptable.

**Loading empty.** Use a skeleton, not the empty state, while the first fetch is in flight — otherwise users see "nothing here" and leave.

**Psychology.** Goal gradient (the first step), Zeigarnik (incomplete setup pulls at memory), loss aversion (never lose work), feedback, cognitive load.

**Failure modes.** "No data" with no action; an empty state that looks like a bug; an error that blames the user; permission denied as a blank page; no retry; a meaningless error code; three competing CTAs.

**Diagnostic.** New account, zero data, denied permission: in each, do you know what this is, why, and the one next step?

---

## 13. Iconography

**Job.** Compress meaning and speed recognition without requiring recall.

**Numbers.** 16px dense, 20px default, 24px navigation; 1.5px stroke at 16–20px, 2px at 24px; 24px grid with 2px padding; consistent corner radius; optical alignment to the text baseline.

**Rules.** Icon + label is the default. Icon-only is allowed only for universal metaphors (search, close, menu, chevron, trash, plus) and always needs an `aria-label` plus a tooltip. Decorative icons get `aria-hidden="true"`. One family, one stroke weight, one corner language. Filled variants may indicate selected state, but do not mix arbitrarily.

**Psychology.** Recognition over recall, dual coding (icon + word), metaphor ambiguity (a floppy disk means save only to people who used one; a heart means like or favorite depending on the product), perceptual constancy.

**Failure modes.** Mixed stroke weights; five icon sizes; icon-only for ambiguous actions; missing `aria-label`; decorative icons announced; icons misaligned with text; emoji as UI icons.

**Diagnostic.** Hide all labels: can a new user predict every icon's action? If not, the labels stay.

---

## 14. Focus management

**Focus ring.** 2px solid, 2px offset, ≥3:1 against adjacent colors. On variable backgrounds, use a two-color ring (inner light, outer dark). Never `outline: none` without an equivalent replacement. Use `:focus-visible`, not `:focus`, so pointer users do not see rings on click.

**Tab order.** DOM order is the source of truth; no positive `tabindex`; one tab stop per composite with roving tabindex or `aria-activedescendant`; a skip link is the first focusable element.

**Route changes.** Move focus to the main heading or main region, update the document title, and announce the change. Do not silently reset scroll.

**Overlays.** Trap focus, set initial focus deliberately, return focus to the trigger on close. On delete, move focus to the next item or the previous one — never to `<body>`.

**Focus not obscured.** Sticky headers and footers must not cover the focused element; use `scroll-padding-top` equal to the header height.

**Psychology.** Continuity, spatial memory, predictability, feedback, perceived control.

**Failure modes.** Focus lost to body; focus jumping to the top; removed outlines; rings clipped by `overflow: hidden`; focus hidden behind a sticky header; tabbing into visually hidden content; modals without traps.

**Diagnostic.** Tab through the entire app: can you always see focus, and does it ever land somewhere invisible?

---

## 15. Compact spec table

| Component | Default size | Padding / gap | Radius | Type | Target | Critical rule |
|---|---|---|---|---|---|---|
| Button | 32h (28/36/40) | 12px h; 6–8 icon gap | 6 | 13–14 | 44 touch | One primary per view |
| Icon button | 32×32 | 8 | 6 | icon 16/20 | 44 touch | `aria-label` + tooltip |
| Input | 32–40h | 8–12 h | 6 | 14 (16 mobile) | 44 touch | Persistent external label |
| Checkbox | 16 box | 8 label gap | 2 | 14 | 24 / 44 | Whole row clickable |
| Radio | 16 circle | 8 | 999 | 14 | 24 / 44 | Arrows move + select |
| Switch | 32×18 / 36×20 | 8 | 999 | 14 | 44 | Immediate effect only |
| Select | 32h | 8–12 | 6 | 14 | 44 | Search above ~7 options |
| Tabs | 32–40h | 8–12 | 0 | 13–14 | 44 | Arrows, roving tabindex |
| Menu | 32–36 row | 8 | 6 | 13–14 | 24 | Arrows, Escape, typeahead |
| Toast | 360–420 max | 12–16 | 8 | 13–14 | 44 action | Never sole error channel |
| Modal | 480–560 max | 24 | 12 | 14 | 44 | Trap, Escape, return focus |
| Table row | 32/40/48 | 8–12 cell | 0 | 13 | 24 | Real table semantics |
| Badge | 20h | 4–6 | 999 | 11–12 | — | Cap at 99+ |
| Progress | 4–8h | — | 999 | 12 | — | Label + value |

---

## 16. Where conventions conflict

- **Density.** Material uses 56dp filled fields and 48dp targets; Carbon defaults to 40px; Linear and Radix size 2 use 32px; Primer uses 28–32px. Choose by input modality and density, not brand: pointer-first desktop 32 default, 28 compact, 40 standalone forms; touch 44–48.
- **Labels.** Material's floating label saves space; NN/g favors persistent external labels. Use external labels for complex forms; floating only for obvious search/login fields.
- **Overlays.** Apple favors sheets, web favors centered dialogs. Use a drawer for contextual editing, a modal for a blocking decision, and inline editing for everything else.
- **Focus.** Browser defaults are inconsistent and often too subtle. Use a custom 2px ring plus a transparent outline fallback for forced-colors mode.
- **Toasts.** Material uses bottom-center, most web products bottom-right or top. Pick one, keep it clear of the primary action, and never make it the only error channel.
- **Validation.** Real-time feels responsive but punishes incomplete input; on-blur is slower but less hostile. Validate on blur, clear on keystroke, add positive validation for high-stakes fields.
- **Pagination vs infinite.** Pagination supports comparison, return, and completion; infinite scroll supports browsing. Tables and search get pagination; feeds get infinite scroll.

---

## 17. Rapid diagnostic

1. Is there exactly one primary action per view, and is it visually obvious when squinting?
2. Can you complete the core task with the keyboard alone, including every overlay?
3. Is every input labeled externally, with errors announced and values preserved?
4. Does every target meet 24×24, every touch target 44×44, and every text/UI contrast threshold?
5. Are loading, empty, error, and permission-denied states all designed?
6. After a destructive action, is there confirmation or undo, and does focus land somewhere sensible?

---

## Citations

- WCAG 2.2, Target Size (Minimum) 2.5.8: https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html
- WCAG 2.2, Focus Appearance 2.4.13: https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance.html
- WCAG 2.2, Contrast (Minimum) 1.4.3: https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
- WCAG 2.2, Non-text Contrast 1.4.11: https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html
- WCAG 2.2, Error Identification 3.3.1: https://www.w3.org/WAI/WCAG22/Understanding/error-identification.html
- WAI-ARIA APG, Developing a Keyboard Interface: https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/
- WAI-ARIA APG, Dialog (Modal): https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/
- WAI-ARIA APG, Combobox: https://www.w3.org/WAI/ARIA/apg/patterns/combobox/
- WAI-ARIA APG, Tabs: https://www.w3.org/WAI/ARIA/apg/patterns/tabs/
- WAI-ARIA APG, Menu Button: https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/
- NN/g, Placeholders in Form Fields Are Harmful: https://www.nngroup.com/articles/form-design-placeholders/
- NN/g, Response Times: The 3 Important Limits: https://www.nngroup.com/articles/response-times-3-important-limits/
- NN/g, Progress Indicators Make a Slow System Less Insufferable: https://www.nngroup.com/articles/progress-indicators/
- NN/g, Skeleton Screens 101: https://www.nngroup.com/articles/skeleton-screens/
- NN/g, Infinite Scrolling: When to Use It, When to Avoid It: https://www.nngroup.com/articles/infinite-scrolling-tips/
- NN/g, Modal & Nonmodal Dialogs: https://www.nngroup.com/articles/modal-nonmodal-dialog/
- NN/g, Fitts's Law: https://www.nngroup.com/articles/fitts-law/
- NN/g, Hick's Law: https://www.nngroup.com/articles/hick-hyman-law/
- NN/g, Recognition and Recall: https://www.nngroup.com/articles/recognition-and-recall/
- Baymard, Usability Testing of Inline Form Validation: https://baymard.com/blog/inline-form-validation
- Baymard, Required and Optional Form Fields: https://baymard.com/blog/required-optional-form-fields
- Material Design 3, Text fields: https://m3.material.io/components/text-fields/specs
- Material Design 3, Buttons: https://m3.material.io/components/buttons/specs
- IBM Carbon, Button: https://carbondesignsystem.com/components/button/usage/
- Apple Human Interface Guidelines, Layout: https://developer.apple.com/design/human-interface-guidelines/layout
- Radix Themes, Spacing: https://www.radix-ui.com/themes/docs/theme/spacing
- Sara Soueidan, A guide to designing accessible focus indicators: https://www.sarasoueidan.com/blog/focus-indicators/
