# 0007. StPageFlip for the diary page-turn effect

Date: 2026-12-06 · Status: Accepted

## Context
The first diary was a CSS cover that rotated open. Feedback from Amina: it looked too simple; she wanted pages that bend and turn like in animated films. A realistic page curl needs geometry for the fold, the shadow and dragging with a finger, which is a lot of code to write and test.

## Decision
Use StPageFlip 2.0.7 (MIT licence, no dependencies, ~40 KB) in HTML mode. The pages stay normal HTML in the template, so text remains selectable, translatable and readable by screen readers. The library file is vendored in `src/js/vendor/` with its licence. It loads only on the home page, after the main content (`defer`). With reduced motion or without JavaScript the diary pages are shown as a normal grid.

## Consequences
- Plus: real page curl with shadows, drag and swipe; buttons and a page counter for keyboard users (test T23 checks both in all languages and on a phone).
- Minus: one more third-party file to keep updated; the version and licence are recorded here, next to the file and in `docs/04_implementation.md`.
- Rejected: turn.js (needs jQuery, licence not clear for new versions); writing our own (time and risk before the deadline).
