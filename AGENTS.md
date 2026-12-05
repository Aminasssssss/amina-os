# AGENTS.md: instructions for AI coding agents

This repository is the personal website of Amina Zhumatayeva (TSIS #01). Read this file before changing anything.

## Scope

- Static website only: HTML generated from Jinja2 templates, CSS and plain JavaScript. No frameworks, no server code, no build tools other than `tools/build.py`. The only browser library is StPageFlip (vendored, MIT); do not add others without an ADR in `docs/adr/`.
- Four languages: Kazakh (`kk`), Russian (`ru`), English (`en`) and Korean (`ko`, the extra language). Every visible string lives in `content/{kk,ru,en,ko}.json`.
- Out of scope: login, analytics, cookies, third-party scripts or fonts, server-side forms.

## Commands

```bash
python3 tools/build.py                         # build dist/
npm run lint                                   # ESLint, Stylelint, html-validate; must be clean
npm test                                       # Node unit tests + all Python tests; must pass before any commit
python3 -m http.server -d dist 8000            # preview
```

## Conventions

1. **Text**: never write user-facing text in templates or JavaScript. Add a key to all four language files with the same path. The build fails if a key is missing or empty in one language.
2. **HTML in content**: only keys that end in `_html` may contain markup, and only `<em>`, `<br>`, `<span class="...">`, `<small>`. All other values are escaped.
3. **JavaScript**: read strings from the `#i18n` JSON block; output with `textContent` or DOM methods, never `innerHTML` with data. Wrap `localStorage` and `sessionStorage` in `try/catch`.
4. **Security**: no inline `<script>` that executes, no inline event handlers (`onclick=`), no external hosts in `src`/`href` of resources. External links use `target="_blank" rel="noopener noreferrer"`.
5. **Accessibility and motion**: every `<img>` has `alt` (empty only if decorative); interactive elements are buttons or links; keep focus styles; respect `prefers-reduced-motion`. New visual effects are progressive enhancement: wrap them in `safe()`, use only transform/opacity/filter, and switch them off with reduced motion (ADR 0011).
6. **Privacy**: never add a phone number, home address, student ID, GPA or grades. Photos with other recognizable people must have their faces blurred unless written permission is recorded in `docs/02_content_privacy_ethics.md`.
7. **Facts**: do not invent achievements, numbers, roles or dates. If a fact is not in `content/` or confirmed by Amina, ask.
8. **Style**: no em dashes in text; plain B1 English in docs; colors from CSS variables; pink text on light backgrounds uses `--hot-ink` (contrast 5.67:1).
9. **Git**: small commits with clear messages. Never force-push. Never commit `dist/`, `node_modules/` or secrets.

## Acceptance criteria

The acceptance criteria are in `docs/01_requirements.md` (AC-01.1 to AC-07.2) and are mapped to tests in `docs/06_testing.md`. A change is done when:
- `python3 tools/build.py` finishes without i18n errors;
- all tests pass, including axe-core with 0 serious or critical violations;
- `npm run lint` is clean;
- the change is visible and correct in all four languages at 360 px and 1280 px.

Significant decisions (a new library, a new language, a change of hosting) get a short ADR in `docs/adr/`.
