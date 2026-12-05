# 0005. Strict Content Security Policy, no inline JavaScript

Date: 2026-12-04 · Status: Accepted

## Context
A portfolio is a small target, but it shows employers how the author thinks about security. Free hosting may inject or allow unexpected scripts.

## Decision
One CSP string lives in `content/site.json` and is written both into a `<meta>` tag and into `.htaccess`: `script-src 'self'`, `object-src 'none'`, `base-uri 'self'`, `frame-ancestors 'none'` (header only). Data for scripts is passed in a `<script type="application/json">` block where `<`, `>` and `&` are escaped; structured data uses `application/ld+json` the same way. Scripts write text only with `textContent`; ESLint forbids `innerHTML`.

## Consequences
- Plus: an injected inline script cannot run; tests T05 check this on every page.
- Minus: `style-src` still allows `'unsafe-inline'` because templates set CSS custom properties (`--dl`, `--tc`) in `style` attributes. Moving them to classes is possible later.
- Minus: test tools need `bypass_csp` to inject axe-core (documented in defects D-06).
