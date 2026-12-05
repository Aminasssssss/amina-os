# 0009. Responsive WebP images generated at build time

Date: 2026-12-06 · Status: Accepted

## Context
The first Lighthouse run gave Performance 71 on mobile for the home page; most of the weight was full-size JPEG photos shown in small frames.

## Decision
`tools/build.py` creates WebP versions of every photo at 480, 960 and 1400 px (and 112 px thumbnails for the camcorder tape list), cached in `.cache/media`. Templates use `<picture>` with `srcset`/`sizes`, explicit `width`/`height` against layout shift, `loading="lazy"` below the fold and `fetchpriority="high"` for the first photo.

## Consequences
- Plus: phones download small files; results are in `docs/evidence/lighthouse/scores.md`.
- Minus: the first build takes longer (image conversion); later builds reuse the cache.
