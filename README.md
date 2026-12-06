# amina.os

Personal website of **Amina Zhumatayeva**, Information Systems student at KBTU (Almaty): full-stack and ML engineering, hackathons, study and plans. Kazakh, Russian and English, plus Korean as the extra language. Built for Software Engineering **TSIS #01 (Vibe-Coded Personal Website)** with an AI coding assistant (Claude by Anthropic) and documented as one traceable engineering process.

- Public site: see `04_Demo.txt` in the submission (InfinityFree HTTPS subdomain)
- Report and evidence: `docs/`

## What is inside

```
content/          all text: kk.json, ru.json, en.json, ko.json (same keys) + site.json (images, links, layout, CSP)
src/templates/    Jinja2 templates: base, index, cv, privacy, root (language chooser), notfound (404), macros
src/css/          site.css (layout, 3D and depth effects), fonts.css (generated)
src/js/           site.js (portfolio page), form-validate.js (form rules, also unit-tested in Node),
                  page.js (CV and privacy), root.js (language chooser), vendor/page-flip.js (diary page turns, MIT)
src/fonts/        self-hosted OFL fonts with Kazakh Cyrillic coverage (see LICENSES.md); Korean uses system fonts
src/icons/        app icons for the web manifest (tools/make_icons.py)
src/media/        photos (faces of other people blurred), Hixwood demo video
src/htaccess.txt  Apache rules: HTTPS redirect, 404 page, security headers, caching
tools/build.py    builds dist/: 12 language pages + root + 404, responsive WebP images, manifest, robots, sitemap
tools/lighthouse.py  Lighthouse audit -> docs/evidence/lighthouse/scores.md
tests/            Python unittest + Playwright + axe-core suite; tests/js/ Node unit tests
.github/workflows ci.yml (build, lint, test on every push), deploy.yml (FTP deploy only after tests pass)
docs/             requirements, privacy review, design and UML, implementation, testing, AI workflow, deployment
docs/adr/         Architecture Decision Records 0001-0012 (why the project is built this way)
prototype/        iteration 0-1: the original one-file page from the first vibe-coding session
AGENTS.md         instructions for AI coding agents working in this repository
```

## Commands

Requirements: Python 3.11+, Node.js 20+.

```bash
pip install -r requirements.txt && python3 -m playwright install chromium
npm ci                               # dev tools: fonts, page-flip, axe-core, linters, Lighthouse
python3 tools/build.py               # build into dist/
python3 tools/build.py --base-url https://YOURNAME.free.nf   # build for release (canonical, hreflang, sitemap)
python3 -m http.server -d dist 8000  # open http://localhost:8000
npm run lint                         # ESLint + Stylelint + html-validate
npm test                             # Node unit tests, then all Python/Playwright tests (needs dist/)
python3 tools/lighthouse.py          # performance, accessibility, best practices, SEO
python3 tests/deployed_check.py https://YOURNAME.free.nf      # checks on the live site
```

To change text, edit the four files in `content/` and rebuild; the build stops if a key is missing in one language. To change fonts, run `npm ci` and `npm run fonts`.

## Quality gates

| Gate | Tool | Where |
|---|---|---|
| Content | i18n key, markup and length checks | `tools/build.py` (every build) |
| Static analysis | ESLint, Stylelint, html-validate | `npm run lint`, CI |
| Unit tests | Node `node:test` (form rules) | `npm run test:unit`, CI |
| Site tests | unittest + Playwright + axe-core (WCAG 2.1 AA) | `npm test`, CI |
| Performance | Lighthouse | `python3 tools/lighthouse.py` |
| Release | build with public URL, all tests, FTP upload, live checks | `.github/workflows/deploy.yml` |

## Deploy (InfinityFree)

Automatic: set the secrets `FTP_SERVER`, `FTP_USERNAME`, `FTP_PASSWORD` and the variable `SITE_URL` in the GitHub repository, then push a tag (`git tag v1.1.0 && git push --tags`). The deploy workflow tests the exact build before uploading.

By hand:

1. Build with `--base-url` set to the HTTPS subdomain.
2. HTTPS needs no setup: InfinityFree covers free subdomains with its system-wide certificate. Check that `https://<subdomain>` shows the lock icon.
3. **File Manager** → `htdocs` → upload everything from `dist/`, including the hidden `.htaccess` file (or upload `release.zip` with "Upload & Unzip").
4. Run `python3 tests/deployed_check.py https://YOURNAME.free.nf`.

Full guide: `docs/08_deployment.md`.

## Licenses

Code: MIT (see `LICENSE`). Text, photos and the Hixwood video are not covered by the MIT license: © Amina Zhumatayeva and Team 12. Fonts: SIL Open Font License 1.1 (`src/fonts/LICENSES.md`). StPageFlip: MIT (`src/js/vendor/page-flip.LICENSE.txt`).
