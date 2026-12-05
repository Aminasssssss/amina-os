# 0006. Keep the playful design, add a plain CV page

Date: 2026-12-04 · Status: Accepted

## Context
The site has a strong personal style (polaroids, diary, tickets, Y2K details). This is memorable, but a recruiter with two minutes may want facts in a standard order, and a printed copy must be readable.

## Decision
Keep the creative home page as it is, and add `cv.html` in every language: one column, standard sections, print stylesheet, linked as "recruiter view" from the hero and the menu.

## Consequences
- Plus: the site shows both creativity and the ability to write clear, structured content.
- Minus: facts exist in two places (home and CV); both come from the same JSON files to limit drift.
