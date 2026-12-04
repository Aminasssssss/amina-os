# amina.os

Personal website of **Amina Zhumatayeva**, Information Systems student at KBTU (Almaty): full-stack and ML engineering, hackathons, study and plans. Kazakh, Russian and English. Built for Software Engineering **TSIS #01 (Vibe-Coded Personal Website)** with an AI coding assistant (Claude by Anthropic) and documented as one traceable engineering process.

- Public site: see `04_Demo.txt` in the submission (InfinityFree HTTPS subdomain)
- Report and evidence: `docs/`

## What is inside

```
content/        all text: kk.json, ru.json, en.json (same keys) + site.json (images, links, layout data)
src/templates/  Jinja2 templates: base, index, cv, privacy, root (language chooser), notfound (404)
src/css/        site.css (layout and 3D effects), fonts.css (generated)
src/js/         site.js (portfolio page), page.js (CV and privacy), root.js (language chooser)
src/fonts/      self-hosted OFL fonts with Kazakh Cyrillic coverage (see LICENSES.md)
src/media/      photos (faces of other people blurred), Hixwood demo video
src/htaccess.txt  Apache rules: HTTPS redirect, 404 page, security headers
tools/build.py  builds dist/ (9 language pages + root + 404 + robots + sitemap)
tools/vendor_fonts.py  copies fonts from node_modules/@fontsource
tests/          unittest + Playwright + axe-core test suite (37 tests)
docs/           requirements, privacy review, design and UML, testing, AI workflow, deployment
prototype/      iteration 0-1: the original one-file page from the first vibe-coding session
AGENTS.md       instructions for AI coding agents working in this repository
```

## Commands

Requirements: Python 3.11+, Node.js 18+.

```bash
pip install jinja2 pillow playwright fonttools brotli
npm install                          # fonts (Fontsource) and axe-core, dev only
python3 tools/build.py               # build into dist/
python3 tools/build.py --base-url https://YOURNAME.free.nf   # build for release (canonical, hreflang, sitemap)
python3 -m http.server -d dist 8000  # open http://localhost:8000
python3 -m unittest discover -s tests -v                      # all tests (needs dist/ and Chromium)
python3 tests/deployed_check.py https://YOURNAME.free.nf      # checks on the live site
```

To change text, edit the three files in `content/` and rebuild. To change fonts, run `npm install` and `python3 tools/vendor_fonts.py node_modules`.

## Deploy (InfinityFree)

1. Build with `--base-url` set to the HTTPS subdomain.
2. InfinityFree dashboard → account → **SSL Certificates** → install the free certificate for the subdomain.
3. **File Manager** → `htdocs` → upload everything from `dist/`, including the hidden `.htaccess` file (or upload `release.zip` with "Upload & Unzip").
4. Run `python3 tests/deployed_check.py https://YOURNAME.free.nf`.

Full guide: `docs/08_deployment.md`.

## Licenses

Code: MIT (see `LICENSE`). Text, photos and the Hixwood video are not covered by the MIT license: © Amina Zhumatayeva and Team 12. Fonts: SIL Open Font License 1.1 (`src/fonts/LICENSES.md`).
