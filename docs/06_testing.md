# T6. Testing, security and quality improvement

## 1. How tests are run

```bash
python3 tools/build.py
python3 -m unittest discover -s tests -v           # 37 automated tests, local build
AMINA_BASE_URL=https://YOURNAME.free.nf python3 -m unittest tests/test_browser.py -v   # same browser tests on the live site (T16 runs with JavaScript off and can be stopped by the host's cookie check)
python3 tests/deployed_check.py https://YOURNAME.free.nf                              # launch checks D-01..D-08
```

Tools: Python `unittest`, Playwright 1.x with Chromium (desktop 1280 px, tablet 768 px, phone 360 and 390 px), axe-core 4.10.2 (WCAG 2.1 A and AA rules), fontTools (glyph coverage). Full log of the last run: `docs/evidence/test_run.txt` (37 tests, OK).

## 2. Automated tests

| Test | File | What it checks | Category |
|---|---|---|---|
| T01 | test_static.py | Same keys in kk/ru/en, no empty strings, no untranslated strings except a fixed list of names | three-language |
| T02 | test_static.py | All 11 pages, `.htaccess`, `robots.txt`, favicon are built | deployed-site prep |
| T03 | test_static.py | `lang`, UTF-8, translated title and description per page; Kazakh letters present | three-language |
| T04 | test_static.py | Every internal link, anchor and asset (HTML and CSS) resolves | links |
| T05 | test_static.py | CSP on every page, no external resources, no executable inline script, `noopener` on new-tab links, no secrets or raw template text, safe JSON block, no student ID, phone or GPA | security, privacy |
| T06 | test_fonts.py | Fallback fonts contain Ә Ғ Қ Ң Ө Ұ Ү Һ І; every character of kk/ru content is covered | three-language |
| T07 | test_browser.py | Menu links scroll to their sections; CV link and back link work | navigation |
| T08 | test_browser.py | Language menu on all 9 pages with correct targets; switch keeps page and section (also after plain scrolling); root remembers choice | three-language switching |
| T09 | test_browser.py | No horizontal scroll at 360, 768, 1280 px on 11 pages; language menu visible on a phone | responsive |
| T10 | test_browser.py | No 4xx/5xx responses and no script errors while loading and scrolling every page | links, error handling |
| T11 | test_browser.py | Form errors in each language, focus on first error, `aria-invalid`; valid submit builds the mailto link; 6 validation unit cases incl. HTML-like input | forms |
| T12 | test_browser.py | axe-core: 0 serious or critical violations on 11 pages at 1280 and 390 px, plus the animated page in 3 languages (`test_axe_animated`) | accessibility |
| T13 | test_static.py | Every image has `alt`; more than 40 meaningful alt texts | accessibility |
| T14 | test_browser.py | First Tab stop is the skip link, focus outline visible, diary opens with Enter, intro overlay closes with any key | accessibility, keyboard |
| T15 | test_browser.py | Reduced motion: diary open, folders standing, video paused | accessibility |
| T16 | test_browser.py | Without JavaScript the diary, study section, email and language menu are readable, and the form is hidden so no data can go into the URL | error handling, dependability |
| T17 | test_browser.py | Unknown URL returns 404 with the trilingual page; its links work | error handling |
| T18 | test_browser.py | CV print view hides the toolbar and keeps all sections; PDF is produced | browser compatibility (print) |
| T19 | test_browser.py | Email is not plain text in HTML and is assembled correctly by script | privacy |
| T20 | test_browser.py | First load stays under 3 MB; more than 40 images load lazily | performance |
| T21 | test_static.py | Content rules: markup only in `_html` keys with allowed tags, no empty English strings, paired list lengths (same functions as the build) | maintainability, security |
| T22 | test_browser.py | Camcorder: no live region, pause button works, choosing a tape stops rotation (WCAG 2.2.2) | accessibility |
| D-01..D-08 | deployed_check.py | HTTPS redirect, all pages 200 over HTTPS with the right language, Kazakh glyphs and font on the server, all assets 200, real 404, CSP, no third-party requests, no horizontal scroll and screenshots | deployed-site checks |

## 3. Requirements traceability

| Acceptance criterion | Requirement | Test(s) | Result |
|---|---|---|---|
| AC-01.1 root intro + 3 language buttons | FR-01 | T02, T08 (`/index.html?choose` has 3 links), D-02 | Pass (local); D-02 after deploy |
| AC-01.2 menu scrolls to sections | FR-02 | T07 | Pass |
| AC-02.1 CV opens in same language | FR-10 | T07 (`test_cv_and_back`), T08 | Pass |
| AC-02.2 CV prints cleanly | FR-10 | T18 | Pass |
| AC-03.1 empty fields: errors in page language, focus first error | FR-09 | T11 | Pass |
| AC-03.2 invalid email / short message errors | FR-09 | T11 | Pass |
| AC-03.3 valid form prepares email | FR-09 | T11 | Pass |
| AC-04.1 no horizontal scroll at 360 px, language menu visible | NFR-01 | T09, D-08, M-02 | Pass (local) |
| AC-05.1 all content in kk/ru | FR-02 | T01, T06, M-03 | Pass (automated); M-03 Kazakh review by Amina |
| AC-05.2 lang, title, description, UTF-8 | FR-02 | T03, D-03 | Pass |
| AC-05.3 switch keeps page and section, remembered | FR-02 | T08 (3 tests) | Pass |
| AC-05.4 alt text, no serious a11y problems | NFR-02 | T12, T13, T22 | Pass |
| AC-05.5 keyboard use | NFR-02 | T14 | Pass |
| AC-06.1 http → https | NFR-04 | D-01 | After deploy |
| AC-06.2 all required content in 3 languages | FR-03..FR-11 | T01, T16, content inventory in docs/02 | Pass |
| AC-06.3 no private data or secrets | NFR-03, NFR-04 | T05, T16 (no data in URL), T21 | Pass |
| AC-06.4 no broken links or assets | NFR-05 | T04, T10, D-04 | Pass (local) |
| AC-06.5 trilingual 404 | FR-12 | T17, D-05 | Pass (local) |
| AC-06.6 CSP, no third parties | NFR-04 | T05, D-06, D-07 | Pass (local) |
| AC-07.1 other faces blurred | NFR-03 | M-04 (manual photo review) | Pass (reviewed 7 photos) |
| AC-07.2 removal contact in privacy page | FR-11 | T04 (page exists, links), M-04 | Pass |
| NFR-01 reduced motion | NFR-01 | T15 | Pass |
| NFR-05 lazy loading, works without JS | NFR-05 | T16, T20 | Pass |
| NFR-07 Safari, Firefox, phones | NFR-07 | M-01, M-02 | To do by Amina |

## 4. Manual tests (to be done by Amina, results recorded here)

| ID | Test | Steps | Expected | Result |
|---|---|---|---|---|
| M-01 | Safari on Mac | Open the live site in Safari; switch languages; open CV; submit the form | Same as in Chrome; fonts and 3D work | |
| M-02 | Real phone | Open the live site on an iPhone (Safari) or Android (Chrome); scroll the whole page; switch language from the bottom of the page | No sideways scroll; diary flips up; language menu always visible | |
| M-03 | Kazakh and Russian review | Read every Kazakh and Russian text on the portfolio, CV and privacy pages | No wrong or unnatural words; fix any line in content/kk.json or ru.json | |
| M-04 | Photo review | Look at every photo | No recognizable person other than Amina without permission | Done: 7 photos blurred |
| M-05 | User test with another person | See section 5 | | |

## 5. Manual user test with another person (template)

Tester: ____________ (name or role, with permission)  Date: ________  Device: ________  Language: ________

Tasks (the tester thinks aloud, Amina only watches and takes notes):
1. Open the site and choose your language. Who is this person and what does she do?
2. Find where Amina studies and what she studied at school.
3. Find one project about machine learning and open its link.
4. Switch the language while you are in the projects section.
5. Find the CV and save it as PDF.
6. Write a test message in the contact form, first with a wrong email.
7. Find what the site stores about you.

| Task | Done without help? | Time | Problems seen | Fix |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |
| 6 | | | | |
| 7 | | | | |

Tester comments: ______________________________

## 6. Defects and corrections

All defects found by tests, visual checks and the agentic review are in `docs/defects.md` with how each was found, fixed and verified.

## 7. Security and dependability review

| Area | Status | Evidence |
|---|---|---|
| HTTPS | `.htaccess` redirects HTTP to HTTPS (needs the free InfinityFree certificate installed) | src/htaccess.txt; D-01 |
| Input validation | Form fields are trimmed and checked (required, email pattern, 10 to 1000 characters, `maxlength`); values are never inserted as HTML, only URL-encoded into a `mailto:` link | site.js `validate`; T11 incl. `<script>`-like input |
| Output encoding | Jinja2 autoescape for all content; `_html` keys only for trusted short markup; JSON block escapes `<`, `>`, `&`; run-time text set with `textContent` | build.py `js_json`; T05 |
| Content Security Policy | `default-src 'self'`, `script-src 'self'` (no inline scripts, no eval), `object-src 'none'`, `base-uri 'self'`; header version also sets `frame-ancestors 'none'`. `style-src` allows inline styles because layout positions are written as `style` attributes (documented trade-off) | T05; T12 note D-06 (CSP blocked test injection) |
| Third parties | None: fonts, images, scripts are self-hosted; external links only as `<a>` with `noopener noreferrer` | T05, D-07 |
| Secrets | No API keys or passwords exist in this project; secret scan in T05; hosting and GitHub passwords are never written in the repository or submission | T05 |
| Authentication | Not used (no private content); so there is no login page to attack | Requirements §5 |
| Graceful failure | Works without JavaScript; storage errors caught; video autoplay failure caught; mail app missing → copy button and visible address; unknown URLs → 404 page | T16, T17, site.js |
| Backup of source files | Git history in GitHub; `release.zip` of the built site kept with the submission; build is reproducible from source with one command | README |
| Dependencies | No runtime dependencies. Dev tools pinned in `package.json` (fonts, axe-core) | package.json |
