# Pre-flight Audit Checklist

Run before shipping any screen. Items marked **A** are accessibility gates: a failure caps overall quality at 2/4.

## Structure
- [ ] Region order matches the job order.
- [ ] One primary action; secondary actions recede.
- [ ] Primary action is in the platform-expected location.
- [ ] Content is not hidden behind fixed headers/footers.
- [ ] Works at 320 / 768 / 1440 / 1920px.
- [ ] No more than two container nesting levels.

## Hierarchy
- [ ] Squint test: one dominant region, one title, one action.
- [ ] ≤4 type sizes and ≤3 weights per view.
- [ ] One accent hue; status colors only for status.
- [ ] Grayscale test preserves hierarchy and status.
- [ ] Metadata recedes but remains readable.

## Rhythm
- [ ] All spacing on the 4px-based scale (2px steps only for optical detail).
- [ ] In-group gap ≤ ½ between-group gap.
- [ ] One radius family by role.
- [ ] Borders before shadows; one overlay elevation.
- [ ] Alignment spine: ≤2 left edges per region.

## Interaction
- [ ] Every control has default / hover / focus-visible / active / disabled / loading.
- [ ] Feedback within 100ms; progress beyond 1s.
- [ ] Reversible actions have undo; irreversible ones confirm and name the consequence.
- [ ] Errors are adjacent, specific, recoverable, and preserve input.
- [ ] Empty states explain + offer an action + show an example.
- [ ] No hover-only affordance without keyboard/touch equivalent.
- [ ] Double-submit prevented.

## Accessibility **A**
- [ ] Text ≥4.5:1; large text and UI ≥3:1.
- [ ] Targets ≥24×24; 44×44 on touch.
- [ ] Visible focus on every interactive element.
- [ ] Full keyboard path, no traps, logical order.
- [ ] Native semantics; every input programmatically labeled.
- [ ] Heading order and landmarks.
- [ ] Reflow at 320px and 400% zoom.
- [ ] No color-only meaning.
- [ ] `prefers-reduced-motion` respected.
- [ ] Dynamic changes announced.
- [ ] Images have meaningful alt (or empty alt if decorative).

## Content
- [ ] Labels are verbs/specific nouns, sentence case.
- [ ] No placeholder-as-label.
- [ ] Realistic data: long names, huge numbers, zero, null.
- [ ] Copy survives 30–40% expansion and RTL.
- [ ] No jargon the user would not use.

## States
- [ ] Empty, loading, partial, error, success, permission, offline specified.
- [ ] Error state tested with real failure.
- [ ] Session expiry and back/refresh behavior defined.
- [ ] Offline/degraded behavior defined.

## System
- [ ] Uses tokens, not one-off values.
- [ ] Matches existing patterns; differences are intentional.
- [ ] Icon set and stroke weight consistent.
- [ ] Copy voice consistent.
- [ ] Dark mode verified independently (not just inverted).

## Final
- [ ] Five questions answerable in ≤2s.
- [ ] Walk-the-path: interrupt, error, return, repeat ×20.
- [ ] What works has been explicitly protected.
