# 0011. 3D effects as progressive enhancement

Date: 2026-12-06 · Status: Accepted

## Context
Amina asked for more depth and "wow" moments, but in her own style, not a generic template look. 3D effects can hurt performance, cause motion sickness and break on touch screens.

## Decision
Every depth effect is added by JavaScript on top of a page that is already complete:
- desk parallax in the hero (photos at different heights, the desk tilts towards the pointer): only with a precise pointer (mouse or trackpad);
- curved film strip in the camera roll (frames turn away towards the edges): only on wide screens, where the strip is pinned;
- poster triptych that opens while scrolling in;
- holographic tickets and glossy cards that follow the pointer;
- real page-turn diary (ADR 0007) with its intro (ADR 0012).
Each effect uses only `transform`, `filter` and `opacity` (GPU-friendly), is skipped under `prefers-reduced-motion`, and is wrapped in a `safe()` guard so one failure does not stop the rest of the page. Test T25 checks that the effects run on desktop and are off with reduced motion.

## Consequences
- Plus: the page stays fast, readable and usable everywhere; the extra effects are a reward, not a requirement.
- Minus: phones see fewer effects than laptops (on purpose).
