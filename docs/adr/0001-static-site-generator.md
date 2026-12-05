# 0001. Static site built by a small Python + Jinja2 generator

Date: 2026-12-04 · Status: Accepted

## Context
The hosting is InfinityFree: static files and PHP only, no Node server, no build step on the server. The site has four languages and the same layout in each, so copying HTML by hand would quickly drift apart. TSIS asks for a maintainable, testable structure.

## Decision
Write all text in `content/{kk,ru,en,ko}.json` and shared data in `content/site.json`. A script of about 220 lines, `tools/build.py`, renders Jinja2 templates into plain HTML in `dist/`. The build also checks that every language has the same keys, that only allowed tags appear in `_html` strings, and that short labels are not too long.

## Consequences
- Plus: the output is plain HTML/CSS/JS that works on any static host; no framework to learn or update.
- Plus: one template per page, so a fix lands in all languages at once.
- Minus: no hot reload; after a change the build must run again (about 2 seconds, more the first time images are converted).
- Rejected: React/Next.js (needs Node hosting or a heavy static export for a one-person site); hand-written HTML per language (drift between languages).
