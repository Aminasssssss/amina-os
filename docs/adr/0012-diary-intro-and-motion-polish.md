# 0012. Diary intro sequence and motion polish

Date: 2026-12-06 · Status: Accepted

## Context
After the page-turn diary (ADR 0007) Amina asked for a real opening moment: when the diary reaches the middle of the screen, the first page should open and the pages should turn like an animation. She also asked for the kind of motion details that strong portfolio sites use today, without losing her style.

## Decision
- **Diary intro.** The closed book waits tilted on the "desk" (CSS 3D transform on the stage around the library). When its centre is within 20 % of the screen centre, it lifts, the cover opens slowly (1.25 s) while the book slides from "cover centred" to "spread centred", then the pages riffle forward and back (about 0.5 s each) and stop on the first spread. The sequence is driven by the library's own `changeState` events, so each turn starts only when the previous one has finished. Any pointer down, button press or arrow key stops the sequence at once and gives control to the visitor. It runs once per visit and never with reduced motion or in test mode.
- **Section titles** rise out of a mask (`clip-path`) the first time they come into view; the mask is removed afterwards, so the titles behave like normal text.
- **Magnetic buttons**: buttons lean a few pixels towards the mouse (precise pointers only), using the CSS `translate` property so it does not fight the existing hover transform.
- **Cross-page transitions**: `@view-transition { navigation: auto; }` gives a soft cross-fade when switching language or opening the CV; the menu and language switch keep their place. Browsers without support simply load the page as before.

## Consequences
- Plus: the diary now has a clear "wow" moment that also teaches the visitor that the pages turn.
- Plus: every effect is optional and tested (T26, T27); the page is complete without them.
- Minus: about 4 seconds of motion the first time the diary is seen; a click ends it immediately.
- Minus: the title reveal needed a marker element, because a fully clipped element is never reported as visible (defect D-25).
