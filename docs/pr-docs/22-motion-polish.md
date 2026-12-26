# PR 22: Motion Polish: Page Fade, Reading Line, List Focus, Card Edge Light

Status: underway

Branch: `feature/motion-polish`

## Goal

Add four small CSS-only effects from an outside design review: page changes cross-fade, posts show a reading line, the post list dims the rows that the pointer is not on, and the card edge light follows the pointer. No new script. Reduced motion keeps a still page.

## Context

The site already has most of the review: a pointer light on cards and buttons, an edge light on Book a call, a press state, a curve that draws itself, and a reduced motion switch. These four items are the gaps.

## Implementation Checklist

Ordered from least consequential/complex to highest blast radius. Follow TDD:
write the focused failing test before implementing changed behavior.

### Tier 1 — Quick wins

- [x] Post list focus: where a pointer can hover, the rows that the pointer is not on dim. Rows that wait for their reveal stay hidden.
- [x] Card edge light: the accent edge of a card shows only near the pointer. Reduced motion shows the full edge, as before.
- [x] Tests in `tests/test_alive_css.py` for both.

### Tier 2 — Integration

- [x] Page fade: same-site page changes cross-fade (`@view-transition`), only when the visitor allows motion. The header holds still.
- [x] Reading line: on a post, a 2 px accent line at the bottom of the header grows with scroll (`animation-timeline: scroll()`). Only browsers with scroll timelines show it. Reduced motion and print hide it.
- [x] Tests in `tests/test_alive_css.py` for both.
- [x] Update `docs/development.md` (Theme and motion).

## Smoke Tests

- [x] Desktop Chrome: Home → About → Resume. Each change cross-fades. Header does not move.
- [x] Desktop: open a post, scroll. Accent line under the header grows to full width at the end.
- [x] Desktop: hover a post row on Home. Other rows dim. Leave the list: all rows full again.
- [x] Desktop: move the pointer over a card. The accent edge is bright near the pointer only.
- [x] macOS Reduce motion on: no fade, no reading line, full card edge on hover.
- [x] Phone 390 px: no change to layout. No dim stays after a tap.

## Verification

- `make test`: 485 tests pass. `tests/test_alive_css.py` has 9 new tests, which failed before the CSS change.
- Chromium 156 (Playwright), 1440 px, dark + light, motion on + reduced:
  - Page fade: 8 hops (Home, About, Stuff, Resume and back). With motion on, every `pagereveal` has a view transition that finishes. With reduced motion, none has one. Each page clicks its own link, because a Playwright click during a hop stops the transition. The still header is not measured in pixels. A test checks its transition name.
  - Reading line: `scaleX` is 0, 0.5 and 1 at the top, middle and end of a post. Reduced motion: `display: none`.
  - List focus: row opacity is 1 at rest, 0.5 for the other rows on hover and 1 again after the pointer leaves.
  - Card edge: the mask centre follows the pointer (`radial-gradient(220px at 60px 51px ...)`). Reduced motion: `none`. Screenshots in dark and light show the edge only near the pointer.
- `ops site-check shots --long` (phone + desktop), Home and a post: pass. Phone tiles read one by one. The reading line is empty at the top and full at the end.
- 360, 390, 820 and 1440 px, light + dark, Home, a post, About, Resume, Stuff: no sideways scroll, no page errors (48 checks).
- The list dim sits inside the hover media query (test), so a tap on a phone cannot leave it on.

## Product Decisions

- Kept: page fade, reading line, list focus, edge light that follows the pointer. All CSS. No new script.
- Dropped: bento Work grid. At 2 columns, 3 cards under a wide card leave 1 card alone (`count-matches-grid`). The wide card would be the logo, the weakest picture.
- Dropped: glass panels (`rgba(255,255,255,0.03)`). The site has a light theme too, and colors must be tokens.
- Dropped: pulsing "available" dot. The main button already has its one cue (`one-ambient-cue`), and the dot is a claim to keep true.
- Dropped: Cmd+K jump box. Four pages, one click each. A second script is against `site/AGENTS.md`.
- Dropped: copy buttons. No email shows on the site by rule, and posts have few code blocks.
- Dropped: curve hover pills. The curve draws itself already. More text in a card breaks `least-text`.
- Dropped: title nudge on row hover. A transform on the title makes it the box of the row link, so the link would shrink under the pointer.
- Kept as is: the press state (`translateY(1px)`). It already gives feedback.

## Scope

- `site/styles/site.css`, `tests/test_alive_css.py`, `docs/development.md`.

## Non-Goals

- No change to markup, data, generators or `js/motion.js`.
- No shared-title morph from list to post. It needs one generated name per post on two pages.

## Related Docs

- [PR 9: Alive Motion](./archive/9-alive-motion.md)
