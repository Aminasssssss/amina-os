# 0002. One URL per language

Date: 2026-12-04 · Status: Accepted

## Context
The site must work in Kazakh, Russian and English (later Korean). Switching text with JavaScript on one URL is simple, but search engines and link previews then see only one language, and the page does not work without JavaScript.

## Decision
Each language has its own folder: `/kk/`, `/ru/`, `/en/`, `/ko/`. Every page declares `lang`, `hreflang` alternates and a canonical URL. The root `/` is a small language chooser in all four languages. After a visitor picks a language once, the choice is remembered (localStorage, with try/catch) and the root opens that language directly; `/?choose` always shows the chooser.

## Consequences
- Plus: works without JavaScript, every language can be shared and indexed, screen readers get the right `lang`.
- Plus: the language switch keeps the current section (the link gets the section anchor).
- Minus: 12 HTML pages instead of 3; the build makes this free.
