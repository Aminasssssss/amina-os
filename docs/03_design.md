# T3. Software design and UML

## 1. Sitemap

Source: `docs/diagrams/sitemap.mmd` (Mermaid). Every language folder has the same three pages and the same section ids, so a language switch can keep the page and the section.

![Sitemap](diagrams/sitemap.png)

## 2. Wireframes

Low-fidelity wireframes for the portfolio page: desktop (900 px drawing of a 1280 px screen) and mobile (390 px). Source: `docs/wireframes/make_wireframes.py`.

**Desktop (1280 px):**

![Desktop wireframe](wireframes/desktop.png)

**Phone (390 px):**

<img src="wireframes/mobile.png" alt="Mobile wireframe" style="width:45%">

Main layout rules: two columns on desktop become one column below 980 px; the language menu stays visible at the top right on every width; the menu scrolls sideways on phones; the diary is a flipbook: a two-page spread on desktop and single pages on phones (8 pages in total); with reduced motion or without JavaScript its pages are shown as a grid.

## 3. UML

**Sequence diagram: language choice, switch and contact form.** Source: `docs/diagrams/sequence_language.mmd`.

![Sequence diagram](diagrams/sequence_language.png)

**Component diagram: build time and run time.** Source: `docs/diagrams/components.mmd`.

![Component diagram](diagrams/components.png)

## 4. Architecture

amina.os is a static website generated at build time.

- **Content** lives in `content/`. `site.json` holds data that does not depend on language (image names, links, layout positions, technology tags). `kk.json`, `ru.json`, `en.json` and `ko.json` hold every visible string: navigation, headings, body text, alt text, button labels, form messages and page metadata. The four files have exactly the same keys; the build stops if a key is missing or empty.
- **Presentation** lives in `src/templates` (Jinja2), `src/css` and `src/js`. Templates contain no user-facing text, only references like `{{ t.contact.f_name }}`. Values are HTML-escaped by default; only fields that end in `_html` (short, trusted markup such as `<em>`) are inserted as HTML.
- **Build**: `python3 tools/build.py [--base-url https://...]` checks the language files, renders 12 language pages (3 pages × 4 languages), the root chooser and the 404 page, converts photos to responsive WebP sizes, copies assets, and writes `.htaccess`, `manifest.webmanifest`, `robots.txt` and `sitemap.xml` into `dist/`. Each home and CV page also carries schema.org `Person` data (JSON-LD).
- **Quality gates**: ESLint, Stylelint and html-validate (`npm run lint`), Node unit tests for the form rules and the Python/Playwright suite (`npm test`) run locally and in GitHub Actions on every push (`.github/workflows/ci.yml`).
- **Hosting**: the contents of `dist/` are uploaded to `htdocs` on InfinityFree, by hand or by the gated deploy workflow (`.github/workflows/deploy.yml`, ADR 0010). Apache serves files; `.htaccess` forces HTTPS, sets the 404 page and adds security headers.
- **Run time**: `site.js` reads the strings it needs from a JSON block in the page (`<script type="application/json" id="i18n">`), so the script itself has no language-specific text. All dynamic output uses `textContent`.

### Page and component structure

| Page | Sections and components |
|---|---|
| `/index.html` | Introduction in 4 languages, language chooser, automatic redirect to the saved language |
| `/{lang}/index.html` | Hero photo desk, lore (then/now slider, camcorder), posters (triptych that opens on scroll), diary flipbook (8 pages that turn like paper, with a one-time opening animation), study (passes, planner, learning portfolio), camera roll (curved film strip), work (media player, member cards), on stage (timer, setlist, tickets), SOUL CAMP (video, pipeline, funnel), projects (3D poster, filters, folders), stack (receipt, paint), sims, plans (board, boarding pass), contact (links, form), footer |
| `/{lang}/cv.html` | One-page CV with print styles |
| `/{lang}/privacy.html` | Privacy statement |
| `/404.html` | Not-found message in 4 languages |

### Navigation

A fixed menu with one link per section plus a "CV" link; a fixed language menu (ҚАЗ, РУС, ENG, KOR) on every page; a skip link as the first keyboard stop; "back to the portfolio" on the CV and privacy pages; links to CV and privacy in the footer.

### Language-switching mechanism

Each language has its own URL (`/kk/`, `/ru/`, `/en/`, `/ko/`). The language links point to the same file in the other folder (`../ru/index.html`). When clicked, `site.js` saves the choice in `localStorage` and adds the current section hash, so the visitor lands on the same section. The root page reads the saved language and redirects; `/?choose` always shows the chooser. Each page declares `lang`, a translated title and description, `og:locale`, and (when the base URL is set) `hreflang` alternates and a canonical link.

### Storage approach

There is no database and no server-side storage. The browser stores only two values: `lang` in `localStorage` (language choice) and `aminaBoot` in `sessionStorage` (intro animation already shown). Both are wrapped in `try/catch`, so the site works when storage is blocked. The contact form stores nothing; it builds a `mailto:` link.

## 5. Design decisions and trade-offs

| ID | Decision | Alternatives | Why | Trade-off |
|---|---|---|---|---|
| DD-01 | Static site generated by a Python build script | PHP pages with `?lang=` on InfinityFree; client-side translation with JavaScript | No server code means a smaller attack surface and nothing to break on free hosting. Each language gets real HTML with correct `lang`, title and metadata, which works without JavaScript and for search engines. | Every content change needs a rebuild and a new upload. Four copies of each page in `dist/` (one per language). |
| DD-02 | One URL per language and the same section ids in all languages | One page that swaps text at run time | Links can be shared in a specific language; the switch keeps the section; no flash of the wrong language. | The visitor's current scroll position inside a long section is not kept exactly, only the section. |
| DD-03 | Contact form that prepares a `mailto:` link | PHP `mail()` on the host; a third-party form service | No personal data passes through the site or a third party; nothing to store or protect; no spam bot target. | Depends on the visitor having a mail app. The page shows the address and a "copy text" button as a fallback. |
| DD-04 | Self-hosted fonts with Kazakh-capable fallbacks | Google Fonts links | No request to Google (privacy), works under a strict CSP, and every Latin display font falls back to a face that has Ә Ғ Қ Ң Ө Ұ Ү Һ І. | 1.3 MB of font files in the repository (the browser downloads only the subsets a page uses). |
| DD-05 | Keep the playful 3D design, add a restrained CV page | Replace the design with a minimal one | The design is Amina's own identity and the strongest part of the prototype; the "recruiter view" gives a calm one-page version, like the teacher's reference sites. | Two layouts to maintain. |
| DD-06 | Page-turn library (StPageFlip) in HTML mode for the diary | CSS-only rotating cover; turn.js; canvas rendering | Real page curl with drag and swipe while the pages stay normal, translatable, accessible HTML (ADR 0007). | 44 KB extra JavaScript on the home page, one more licence to track. |
| DD-07 | Korean with system fonts | Self-hosted Noto Sans KR | Hangul fonts are several MB; every modern device already has a good Korean font (ADR 0008). | The Korean text looks slightly different on Apple and Windows devices. |
| DD-08 | Depth effects only as progressive enhancement | Always-on 3D; a WebGL scene | Effects use only transform/filter/opacity, run only with a precise pointer or wide screen, and stop with reduced motion (ADR 0011). | Phones see fewer effects than laptops. |

Full records with context and consequences: `docs/adr/` (ADR 0001 to 0012).

## 6. Reuse and licenses

| Component | Source | License | How it is used |
|---|---|---|---|
| Archivo, Onest, Instrument Serif, Cormorant, Permanent Marker, Caveat, Courier Prime, IBM Plex Mono, Jacquard 12, Tiny5, VT323 | Fontsource npm packages | SIL Open Font License 1.1 | Copied to `src/fonts` by `tools/vendor_fonts.py`; see `src/fonts/LICENSES.md` |
| Jinja2 | PyPI | BSD-3-Clause | Build-time templates only |
| Pillow | PyPI | MIT-CMU (HPND) | Build-time image sizes, image preparation |
| Playwright | npm / PyPI | Apache-2.0 | Tests only |
| axe-core | npm | MPL-2.0 | Accessibility tests only, not shipped |
| fontTools | PyPI | MIT | Font coverage test only |
| StPageFlip (page-flip) 2.0.7 | npm | MIT | Diary page turns; vendored in `src/js/vendor/` with its licence |
| Lighthouse, ESLint, Stylelint, html-validate | npm | Apache-2.0 / MIT | Quality checks only, not shipped |
| Hixwood pixel dinosaur and demo video | Team 12 pitch deck (Amina's team) | Team's own work | Shown in the SOUL CAMP section |
| Photos | Amina's own photos | All rights reserved by Amina | Faces of other people blurred |

No JavaScript or CSS framework is shipped; the only third-party file in the browser is the page-turn library, served from the site itself. The site code is Amina's (generated with AI assistance) and is released under the MIT license; text and photos are not covered by that license.
