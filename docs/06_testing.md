# T6. Testing, security and quality improvement

## 1. How tests are run

```bash
npm ci && pip install -r requirements.txt && python3 -m playwright install chromium   # once
python3 tools/build.py
npm run lint                                        # ESLint (JS), Stylelint (CSS), html-validate (all 14 built pages)
npm test                                            # Node unit tests for the form rules, then the Python suite
python3 tools/lighthouse.py                         # Lighthouse scores -> docs/evidence/lighthouse/scores.md
AMINA_BASE_URL=https://YOURNAME.free.nf python3 -m unittest discover -s tests -p "test_browser.py" -v   # same browser tests on the live site (T16 runs with JavaScript off and can be stopped by the host's cookie check)
python3 tests/deployed_check.py https://YOURNAME.free.nf                              # launch checks L-01..L-08
```

Tools: Python `unittest`, Playwright 1.x with Chromium (desktop 1280 px, tablet 768 px, phone 360 and 390 px), axe-core 4.10.2 (WCAG 2.1 A and AA rules), fontTools (glyph coverage). Node's built-in test runner (`node:test`) for the form module. The same commands run in GitHub Actions on every push (`.github/workflows/ci.yml`). Full log of the last run: `docs/evidence/test_run.txt` (50 Python tests and 6 Node tests, OK).

## 2. Automated tests

| Test | File | What it checks | Category |
|---|---|---|---|
| T01 | test_static.py | Same keys in kk/ru/en/ko, no empty strings, no untranslated strings except a fixed list of names | multilingual |
| T02 | test_static.py | All 14 pages, `.htaccess`, `robots.txt`, favicon are built | deployed-site prep |
| T03 | test_static.py | `lang`, UTF-8, translated title and description per page; Kazakh letters present | multilingual |
| T04 | test_static.py | Every internal link, anchor and asset (HTML and CSS) resolves | links |
| T05 | test_static.py | CSP on every page, no external resources, no executable inline script, `noopener` on new-tab links, no secrets or raw template text, safe JSON block, no student ID, phone or GPA on the site, and no student ID (any letter case) in any tracked file of the repository | security, privacy |
| T06 | test_fonts.py | Fallback fonts contain Ә Ғ Қ Ң Ө Ұ Ү Һ І; every character of kk/ru content is covered (Korean uses system fonts, ADR 0008) | multilingual |
| T07 | test_browser.py | Menu links scroll to their sections; CV link and back link work | navigation |
| T08 | test_browser.py | Language menu on all 12 pages with correct targets; switch keeps page and section (also after plain scrolling); root remembers choice | language switching |
| T09 | test_browser.py | No horizontal scroll at 360, 768, 1280 px on 14 pages; language menu visible on a phone | responsive |
| T10 | test_browser.py | No 4xx/5xx responses and no script errors while loading and scrolling every page | links, error handling |
| T11 | test_browser.py | Form errors in each language, focus on first error, `aria-invalid`; valid submit builds the mailto link; 6 validation unit cases incl. HTML-like input | forms |
| T12 | test_browser.py | axe-core: 0 serious or critical violations on 14 pages at 1280 and 390 px, plus the animated page in all 4 languages (`test_axe_animated`) | accessibility |
| T13 | test_static.py | Every image has `alt`; more than 40 meaningful alt texts | accessibility |
| T14 | test_browser.py | First Tab stop is the skip link, focus outline visible, Enter on "next page" turns a diary page, intro overlay closes with any key | accessibility, keyboard |
| T15 | test_browser.py | Reduced motion: no page-turn animation (diary shown as a grid), folders standing, video paused | accessibility |
| T16 | test_browser.py | Without JavaScript the diary, study section, email and language menu are readable, and the form is hidden so no data can go into the URL | error handling, dependability |
| T17 | test_browser.py | Unknown URL returns 404 with the four-language page; its links work | error handling |
| T18 | test_browser.py | CV print view hides the toolbar and keeps all sections; PDF is produced | browser compatibility (print) |
| T19 | test_browser.py | Email is not plain text in HTML and is assembled correctly by script | privacy |
| T20 | test_browser.py | First load stays under 3 MB; more than 40 images load lazily | performance |
| T21 | test_static.py | Content rules: markup only in `_html` keys with allowed tags, no empty English strings, paired list lengths (same functions as the build) | maintainability, security |
| T22 | test_browser.py | Camcorder: no live region, pause button works, choosing a tape stops rotation (WCAG 2.2.2) | accessibility |
| T23 | test_browser.py | Diary flipbook runs in every language at 1280 px and in Korean on a 390 px phone; next and previous buttons turn pages and the counter changes; no sideways scroll | feature, multilingual |
| T24 | test_static.py | Web manifest is valid and its icons exist; schema.org Person data on home and CV pages in every language, translated job title, no e-mail | findability, privacy |
| T25 | test_browser.py | Depth effects run on desktop (desk tilts with the pointer, film frames turn, triptych active) without errors or sideways scroll, and are all off with reduced motion | feature, accessibility |
| T26 | test_browser.py | Diary intro: waits closed and tilted below the middle of the screen, opens and riffles by itself when centred, ends flat on the first spread; a click during the intro stops it at once | feature, user control |
| T27 | test_browser.py | Section titles rise out of a mask and then lose it; buttons lean towards the mouse; cross-page view transitions declared; none of it with reduced motion | feature, accessibility |
| T28 | test_static.py | Every required content item (education, school, current and completed subjects, learning portfolio, work, achievements, projects, hobbies, plans, contact form) is on the built home page of every language; the privacy page has all sections, the removal request section and the address | content completeness, privacy |
| U01-U06 | tests/js/form-validate.test.js | Node unit tests of the form module: valid input, required fields, e-mail format, length boundaries 10 and 1000, HTML-like text encoded in the link, CRLF mail body | forms (unit) |
| L01 | npm run lint | ESLint (no `innerHTML`, no unused code), Stylelint (CSS errors), html-validate (HTML errors and accessibility rules on built pages) | static analysis |
| P01 | tools/lighthouse.py | Lighthouse performance, accessibility, best practices and SEO for 4 pages, mobile and desktop | performance |
| L-01..L-08 | deployed_check.py (launch checks; L = live, to keep them apart from defects D-xx) | HTTPS redirect, all pages 200 over HTTPS with the right language, Kazakh glyphs and font on the server, all assets 200, real 404, CSP, no third-party requests, no horizontal scroll and screenshots | deployed-site checks |

## 3. Requirements traceability

| Acceptance criterion | Requirement | Test(s) | Result |
|---|---|---|---|
| AC-01.1 root intro + 4 language buttons | FR-01 | T02, T08 (`/index.html?choose` has 4 links), L-02 | Pass (local); L-02 after deploy |
| AC-01.2 menu scrolls to sections | FR-02 | T07 | Pass |
| AC-02.1 CV opens in same language | FR-10 | T07 (`test_cv_and_back`), T08 | Pass |
| AC-02.2 CV prints cleanly | FR-10 | T18 | Pass |
| AC-03.1 empty fields: errors in page language, focus first error | FR-09 | T11 | Pass |
| AC-03.2 invalid email / short message errors | FR-09 | T11 | Pass |
| AC-03.3 valid form prepares email | FR-09 | T11 | Pass |
| AC-04.1 no horizontal scroll at 360 px, language menu visible | NFR-01 | T09, L-08, M-02 | Pass (local) |
| AC-05.1 all content in kk/ru (and ko) | FR-02, FR-14 | T01, T06, T23, M-03, M-07 | Pass (automated); M-03 Kazakh review by Amina; M-07 Korean review open |
| AC-05.2 lang, title, description, UTF-8 | FR-02 | T03, L-03 | Pass |
| AC-05.3 switch keeps page and section, remembered | FR-02 | T08 (3 tests) | Pass |
| AC-05.4 alt text, no serious a11y problems | NFR-02 | T12, T13, T22 | Pass |
| AC-05.5 keyboard use | NFR-02 | T14, T23 | Pass |
| AC-06.1 http → https | NFR-04 | L-01 | After deploy |
| AC-06.2 all required content in 4 languages | FR-03..FR-11 | T01, T16, T28, content inventory in docs/02 | Pass |
| AC-06.3 no private data or secrets | NFR-03, NFR-04 | T05, T16 (no data in URL), T21 | Pass |
| AC-06.4 no broken links or assets | NFR-05 | T04, T10, L-04 | Pass (local) |
| AC-06.5 four-language 404 | FR-12 | T17, L-05 | Pass (local) |
| AC-06.6 CSP, no third parties | NFR-04 | T05, L-06, L-07 | Pass (local) |
| AC-07.1 other faces blurred | NFR-03 | M-04 (manual photo review) | Pass (all photos reviewed; faces of other people blurred in 16) |
| AC-07.2 removal contact in privacy page | FR-11 | T28 (removal section and address on the privacy page in every language), M-04 | Pass |
| NFR-01 reduced motion | NFR-01 | T15, T25, T27 | Pass |
| FR-13 page-turn diary and intro | FR-13 | T14, T23, T26 | Pass |
| NFR-06 maintainability (lint, CI, metadata) | NFR-06 | L01, U01-U06, T24, CI workflow | Pass |
| NFR-05 lazy loading, works without JS | NFR-05 | T16, T20, P01 | Pass |
| NFR-07 Safari, Firefox, phones | NFR-07 | M-01, M-02 | To do by Amina |

## 4. Manual tests (to be done by Amina, results recorded here)

| ID | Test | Steps | Expected | Result |
|---|---|---|---|---|
| M-01 | Safari on Mac | Open the live site in Safari; switch languages; open CV; submit the form | Same as in Chrome; fonts and 3D work | Done 6 Dec 2026 by Amina: iPhone 15 Pro Max, Safari; pages open, interface clear, easy to read |
| M-02 | Real phone | Open the live site on an iPhone (Safari) or Android (Chrome); scroll the whole page; switch language from the bottom of the page | No sideways scroll; diary pages turn with a swipe; language menu always visible | Done 6 Dec 2026 by Amina: iPhone 15 Pro Max; everything opens, interface clear and easy to read |
| M-03 | Kazakh and Russian review | Read every Kazakh and Russian text on the portfolio, CV and privacy pages | No wrong or unnatural words; fix any line in content/kk.json or ru.json | Kazakh text read by Amina on 6 Dec 2026: correct, no changes needed |
| M-04 | Photo review | Look at every photo | No recognizable person other than Amina without permission | Done: 16 photos blurred |
| M-05 | User test with another person | See section 5 | | Done 6 Dec 2026 with Asylzhan (see section 5): 7 of 7 tasks done without help; 1 problem found and fixed (D-37) |
| M-06 | Desktop effects feel | On a laptop, move the mouse over the hero, scroll through the posters and the camera roll, turn the diary pages by dragging a corner | Smooth, no jumps, text stays readable; nothing feels dizzy | |
| M-07 | Korean review | A native Korean speaker reads the /ko/ pages | Natural, polite text; fix lines in content/ko.json | |

## 5. Manual user test with another person (template)

Tester: Asylzhan Zhumatayeva (Amina's sister, agreed to be named)  Date: 6 Dec 2026  Device: Huawei laptop  Language: Russian
Total time: about 10 minutes for all tasks including writing notes (time per task was not measured).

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
| 1 Choose language, who is Amina | Yes | not measured | None. Described her correctly: Bilim-Innovation Lyceum, then KBTU, works as a developer, exchange semester in Ostrava, plans a master's in Korea | - |
| 2 Where she studies and studied | Yes | not measured | None | - |
| 3 Find an ML project | Yes | not measured | None (found the Tengizchevroil anomaly-detection project) | - |
| 4 Switch language in the projects section | Yes | not measured | The language changed and was kept, but the page then scrolled by itself to the section, which felt like being thrown back | D-37: arrive at the section without a visible scroll |
| 5 Save the CV as PDF | Yes | not measured | None | - |
| 6 Form with a wrong, then a correct email | Yes | not measured | None: the wrong email showed a warning, the correct one worked | - |
| 7 What the site stores | Yes | not measured | None: found the privacy page; understood that the site collects nothing about the visitor and that everything is explained there | - |

Tester comments (translated from Russian): "Captivating from the first second, the photos fall in so nicely. Very creative; everything about Amina is easy to find and understand."

## 6. Defects and corrections

All defects found by tests, visual checks and the agentic review are in `docs/defects.md` with how each was found, fixed and verified.

## 7. Security and dependability review

| Area | Status | Evidence |
|---|---|---|
| HTTPS | `.htaccess` redirects HTTP to HTTPS (needs the free InfinityFree certificate installed) | src/htaccess.txt; L-01 |
| Input validation | Form fields are trimmed and checked (required, email pattern, 10 to 1000 characters, `maxlength`); values are never inserted as HTML, only URL-encoded into a `mailto:` link | `src/js/form-validate.js`; T11 incl. `<script>`-like input; U01-U06 |
| Output encoding | Jinja2 autoescape for all content; `_html` keys only for trusted short markup; JSON block escapes `<`, `>`, `&`; run-time text set with `textContent` | build.py `js_json`; T05 |
| Content Security Policy | `default-src 'self'`, `script-src 'self'` (no inline scripts, no eval), `object-src 'none'`, `base-uri 'self'`; header version also sets `frame-ancestors 'none'`. `style-src` allows inline styles because layout positions are written as `style` attributes (documented trade-off) | T05; T12 note D-06 (CSP blocked test injection) |
| Third parties | None: fonts, images, scripts are self-hosted; external links only as `<a>` with `noopener noreferrer` | T05, L-07 |
| Secrets | No API keys or passwords exist in this project; secret scan in T05; hosting and GitHub passwords are never written in the repository or submission | T05 |
| Authentication | Not used (no private content); so there is no login page to attack | Requirements §5 |
| Graceful failure | Works without JavaScript; storage errors caught; video autoplay failure caught; mail app missing → copy button and visible address; unknown URLs → 404 page | T16, T17, site.js |
| Backup of source files | Git history (pushed to GitHub at launch); `release.zip` of the built site is made at release (docs/08 step 5) and kept by Amina; build is reproducible from source with one command | README |
| Dependencies | One runtime file: StPageFlip 2.0.7 (MIT), vendored and served from the site. Dev tools pinned in `package.json` and `package-lock.json`; Python tools pinned in `requirements.txt`; CI uses `npm ci` | package.json, requirements.txt |
| Release safety | Deploy workflow runs only for a tag or by hand, rebuilds with the public URL, runs lint and all tests on that exact build, then uploads and runs the launch checks; FTP data only in GitHub secrets | .github/workflows/deploy.yml, ADR 0010 |
