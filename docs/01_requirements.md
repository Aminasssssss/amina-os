# T1. Requirements baseline and Agile plan

## 1. Context

amina.os is the personal website of Amina Zhumatayeva, an Information Systems student at KBTU. It started as a one-file English portfolio made in a vibe-coding session on 18 November 2026 (iteration 0). For TSIS #01 it was rebuilt as a static multilingual website with a documented engineering process: Kazakh, Russian and English as required, plus Korean as the extra language the instructor asked for (change request CR-01, section 12). Order of work, stated honestly: iteration 0 was an exploratory vibe-coding session without written requirements. On the evening of 4 December the requirements were worked out from the TSIS slides together with the first TSIS changes, so the first commits (the split into content, templates and a build script, the translations, the CV, privacy and 404 pages, the first tests) were committed about 15 minutes before this baseline (see `git log`). From the baseline on, every change is traced to a requirement, a change request or a defect, and the earlier commits were checked against it in the traceability table (docs/06).

## 2. Target audience and user goals

| Audience | What they want from the site | What they must find quickly |
|---|---|---|
| Recruiters and hiring managers (internships, junior ML or full-stack roles) | Decide in under a minute if Amina fits a role | Role, experience, skills, projects, CV, contact |
| Admissions and exchange coordinators (Europe, Korea) | Check education and study plans | University, major, school, courses, future plans |
| Hackathon organizers and teammates | See what she can build and how she presents | Hackathons, pitches, Hixwood, GitHub |
| Course instructor and teaching assistants | Check every TSIS requirement | All required content, kk/ru/en plus one extra language, privacy, working links |
| Family and friends in Kazakhstan | Read about Amina in their language | Kazakh and Russian versions |
| Korean universities and contacts (master's plans) | Read a short profile in Korean | Korean version |

## 3. Scope

In scope: a home page with introduction and language selector; education; completed and current subjects; learning portfolio; achievements, hobbies and extracurricular activities; work experience; projects with filters and safe links; future plans; contact with a validated form; a one-page CV for recruiters; a privacy statement; a 404 page; full Kazakh, Russian, English and Korean versions; desktop and mobile layouts; deployment on InfinityFree over HTTPS.

## 4. Constraints

- Free hosting only: InfinityFree hosting and a free InfinityFree subdomain. No paid host, domain or vibe-coding subscription.
- Static files only (HTML, CSS, JavaScript). InfinityFree free plans run PHP, but no server code is needed for this content.
- Deadline: 6 December 2026, 23:59.
- Work is individual. Amina is responsible for every claim and line of code.
- Only truthful information. No private identifiers, home address, phone number, grades or documents.

## 5. Exclusions

- No login or restricted area. The site has no private content, so authentication would add risk without value.
- No blog, CMS, comments, analytics, cookies or advertising.
- No server-side sending of the contact form (the form prepares an email in the visitor's mail app).
- No custom domain.

## 6. Risks

| ID | Risk | Likelihood | Impact | Response |
|---|---|---|---|---|
| R-01 | Machine translation into Kazakh sounds wrong or misleading | Medium | High (incomplete requirement) | Amina reviews every Kazakh and Russian string; review recorded in the report |
| R-02 | Photos of other people published without permission | High in the prototype | High | Faces of other people blurred; removal contact in privacy note |
| R-03 | InfinityFree blocks some .htaccess directives (500 error) | Medium | Medium | Header rules wrapped in IfModule; documented fallback: delete the block |
| R-04 | Heavy 3D effects slow down phones | Medium | Medium | Effects only on fine pointers; reduced motion turns them off; lazy images |
| R-05 | Generated text contains false claims | Medium | High | Every claim checked against Amina's own statements; no invented numbers |
| R-06 | Deadline pressure leads to untested release | Medium | High | Automated test suite runs before every release |
| R-07 | Free hosting downtime during grading | Low | High | Source in GitHub; release archive kept; local run instructions in README |

## 7. Functional requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-01 | The root page shows a short introduction in all four languages and a clear language selector. | Must |
| FR-02 | Every main page (portfolio, CV, privacy) is available in Kazakh, Russian, English and Korean, and has a language switcher that opens the same page in the other language, keeps the current section and remembers the choice. | Must |
| FR-03 | The education section shows KBTU, the major (Information Systems), years, and the previous school. | Must |
| FR-04 | The site lists completed and current subjects with accurate short descriptions and a small learning portfolio. | Must |
| FR-05 | The site presents achievements (olympiads, debate, hackathons, pitches), hobbies and extracurricular activities. | Must |
| FR-06 | The projects section lists projects with description, technologies and safe external links, and can be filtered by category. | Must |
| FR-07 | The work section presents professional experience in an interactive player. | Should |
| FR-08 | The site presents future study and career plans. | Must |
| FR-09 | The contact section shows the email (with a copy button), LinkedIn and GitHub, and a contact form that validates input in the page language and prepares an email. | Must |
| FR-10 | A one-page CV ("recruiter view") is available in all four languages and prints cleanly to A4. | Should |
| FR-11 | A privacy statement explains what is stored, what is not collected and how photos are handled. | Must |
| FR-12 | Unknown addresses show a 404 page in all four languages with links back home. | Should |
| FR-13 | The diary section turns its pages like a real book (drag, swipe or buttons) and shows the page number. It waits closed on the desk until it reaches the middle of the screen, then lifts, opens and riffles its pages once; any click, touch or key stops this intro. With reduced motion it is a plain grid of pages. | Could |
| FR-14 | Korean (`/ko/`) is a complete fourth language with the same content as the other three (CR-01). | Must |

## 8. Non-functional requirements

| ID | Category | Requirement | Measure |
|---|---|---|---|
| NFR-01 | Responsiveness and motion | Works from 360 px phones to 1440 px desktops; respects reduced-motion settings. | No horizontal scroll at 360, 768, 1280 px on all pages; with reduced motion the diary is a plain grid, 3D effects are off and no video autoplays |
| NFR-02 | Accessibility and usability | WCAG 2.1 AA level for automated checks; full keyboard use; meaningful alt text; skip link; language switch in one click on every page. | axe-core: 0 serious or critical violations on 14 pages at 2 widths |
| NFR-03 | Privacy | No student ID, phone, address, grades or documents; other people's faces blurred; no trackers; email not in plain HTML. | Static scan of all published files; manual photo review |
| NFR-04 | Security | HTTPS only; Content Security Policy without inline scripts; no third-party requests; untrusted text only through textContent; no secrets in the repository. | CSP present on every page; no external resources; secret scan clean; inline script injection blocked |
| NFR-05 | Performance and dependability | First screen loads without waiting for lower images; fonts are split by unicode range; content is readable without JavaScript. | Lazy images below the first screen; responsive WebP; no-JS test passes; Lighthouse scores recorded in docs/evidence/lighthouse |
| NFR-06 | Maintainability | Content is separated from presentation; one build command; documented commands and conventions. | All text in content/*.json; `python3 tools/build.py`; ESLint, Stylelint and html-validate clean; CI on every push; ADRs in docs/adr; README and AGENTS.md |
| NFR-07 | Compatibility | Latest Chrome, Safari and Firefox on desktop; Safari on iPhone and Chrome on Android. | Automated tests in Chromium; manual checks in Safari and on a phone |

## 9. User stories and acceptance criteria

**US-01 Recruiter, first look.** As a recruiter, I want to understand who Amina is and switch to my language, so that I can decide quickly if she fits.

- AC-01.1 Given I open the root address, when the page loads, then I see an introduction in four languages and four language buttons.
- AC-01.2 Given I am on the portfolio page, when I use a menu link, then the page scrolls to that section.

**US-02 Recruiter, CV.** As a recruiter, I want a short CV page, so that I can save it and share it with my team.

- AC-02.1 Given I am on the portfolio, when I click "CV" or "recruiter view", then the CV opens in the same language.
- AC-02.2 Given I am on the CV, when I print or save it as PDF, then the toolbar is hidden and all sections are included.

**US-03 Visitor, contact.** As a possible employer or teammate, I want to write to Amina from the site, so that I do not have to copy the address by hand.

- AC-03.1 Given I submit the form with empty fields, when I press the button, then each empty field shows an error in the page language and focus moves to the first error.
- AC-03.2 Given I enter an invalid email or a message shorter than 10 characters, when I submit, then I see the matching error message.
- AC-03.3 Given all fields are valid, when I submit, then an email with my topic, message and address is prepared in my mail app and a confirmation is shown.

**US-04 Phone visitor.** As a visitor on a phone, I want the site to fit my screen, so that I can read it without zooming or scrolling sideways.

- AC-04.1 Given a screen 360 px wide, when I open any page, then there is no horizontal scroll and the language menu is visible.

**US-05 Kazakh or Russian speaker.** As a Kazakh or Russian speaker, I want the whole site in my language, so that I understand everything.

- AC-05.1 Given any page, when I choose Kazakh or Russian, then all essential content, menus, buttons, form messages and page metadata are in that language.
- AC-05.2 Given a page in a language, when it loads, then the html lang attribute, title and description match that language and the page uses UTF-8.
- AC-05.3 Given I switch language on any page, when the new page opens, then I stay on the same page and section, and the root address remembers my choice.
- AC-05.4 Given a screen reader or automated checker, when it reads any page, then images have alt text and there are no serious or critical accessibility problems.
- AC-05.5 Given I use only a keyboard, when I press Tab, then the first stop is "skip to content", focus is visible, and the diary cover opens with Enter.

**US-06 Instructor.** As the instructor, I want the deployed site to be complete and safe, so that I can grade it.

- AC-06.1 Given the public URL, when I open it with http, then I am redirected to https.
- AC-06.2 Given the site, when I look for education, subjects, achievements, activities, projects, plans, contact and privacy, then each one is present in all four languages.
- AC-06.3 Given the published files, when they are scanned, then they contain no student ID, phone number, grades or secrets.
- AC-06.4 Given any page, when it loads, then no link or asset returns an error.
- AC-06.5 Given an unknown address, when I open it, then a 404 page in four languages with links home is shown.
- AC-06.6 Given any page, when it loads, then a Content Security Policy is active and no third-party server is contacted.

**US-07 Visitor who appears in a photo.** As a person in one of the photos, I want my face hidden or a way to ask for removal, so that my privacy is respected.

- AC-07.1 Given a photo with other recognizable people, when it is published, then their faces are blurred.
- AC-07.2 Given the privacy page, when I read it, then I see how to ask for removal.

## 10. Prioritized backlog

| ID | Item | Stories | Priority | Iteration | Status |
|---|---|---|---|---|---|
| B-01 | Prototype: hero desk, lore, diary, camera roll, work player, pitch, projects, stack, sims, mailbox | US-01 | Must | 0 | Done |
| B-02 | SOUL CAMP section with Hixwood demo | US-01 | Should | 1 | Done |
| B-03 | 3D: diary book, photo tiles, standing folders, holo cards | US-01 | Could | 1 | Done |
| B-04 | Split into content JSON, templates and build script | US-05 | Must | 2 | Done |
| B-05 | Kazakh and Russian content | US-05 | Must | 2 | Done (needs Amina's review) |
| B-06 | Education, subjects, learning portfolio | US-06 | Must | 2 | Done |
| B-07 | Future plans board | US-06 | Must | 2 | Done |
| B-08 | Contact form with validation | US-03 | Must | 2 | Done |
| B-09 | CV page and print styles | US-02 | Should | 2 | Done |
| B-10 | Privacy page, face blurring, no trackers, self-hosted fonts | US-07 | Must | 2 | Done |
| B-11 | Accessibility fixes (contrast, keyboard, alt text) | US-05 | Must | 2 | Done |
| B-12 | Automated tests and traceability | US-06 | Must | 2 | Done |
| B-13 | Agentic review and corrections | US-06 | Must | 3 | Done |
| B-14 | Deployment on InfinityFree, HTTPS, deployed checks | US-06 | Must | 3 | To do by Amina |
| B-15 | Manual test with another person, Safari and phone checks | US-04 | Must | 3 | To do by Amina |
| B-16 | Korean as the fourth language (CR-01) | US-05 | Must | 4 | Done (needs a native speaker's review) |
| B-17 | Realistic page-turn diary (StPageFlip) | US-01 | Could | 4 | Done |
| B-18 | Depth effects: desk parallax, curved film, poster triptych, glossy passes | US-01 | Could | 4 | Done |
| B-19 | Quality gates: linters, unit tests, CI/CD, Lighthouse, web manifest, structured data, ADRs | US-06 | Should | 4 | Done |

## 11. Iterations and supervision checkpoints

| Iteration | Dates | Goal | Result |
|---|---|---|---|
| 0 | 18 Nov 2026 | First vibe-coded portfolio from Amina's references | English one-file page, published as a private web page |
| 1 | 4 Dec 2026 | Add the SOUL CAMP final and 3D effects after Amina's feedback | Hixwood section, opening diary, 3D tiles and folders |
| 2 | 4-5 Dec 2026 | Meet TSIS requirements: three languages, missing content, privacy, accessibility, tests | Static multi-page site; 32 automated tests passing at the end of the iteration (37 after the review fixes in iteration 3) |
| 3 | 4-6 Dec 2026 | Agentic review, deployment, launch evidence | Review done and fixed; release v1.0.0 on InfinityFree planned after iteration 4 (launch record in docs/08) |
| 4 | 6 Dec 2026 | Change request CR-01 (Korean), Amina's feedback on effects, senior-level quality gates | Korean pages, flipbook diary, depth effects, CI/CD, linters, Lighthouse |

| Checkpoint | What was prepared | Teacher feedback | What changed after it |
|---|---|---|---|
| #01 Requirements approval | This document: scope, public/private content, stories, criteria, backlog | No written feedback recorded for this checkpoint | - |
| #02 Design approval | docs/03_design.md: sitemap, wireframes, UML, architecture, language plan | No written feedback recorded for this checkpoint | - |
| #03 Prototype review | Iteration 0 and 1 pages, repository structure, risk list | No written feedback recorded for this checkpoint | - |
| #04 Quality review | Traceability, executed tests, defect log, agentic review | No written feedback recorded for this checkpoint | - |
| #05 Launch review | Public URL, final evidence, reflection, demo | No written feedback recorded for this checkpoint | - |

Feedback the instructor gave in class (checkpoint number not recorded): add one more language besides Kazakh, Russian and English (Korean or a European language), and make the site show real effort at a professional level. What changed: CR-01 (Korean) and CR-03 (quality gates).


Changes driven by the student's own review between iterations are recorded in docs/defects.md and in the commit history.

## 12. Change requests

| ID | Date | From | Request | Decision | Effect |
|---|---|---|---|---|---|
| CR-01 | 6 Dec 2026 | Instructor (reported by Amina) | Add one more language besides Kazakh, Russian and English: Korean or a European language | Korean: it supports Amina's plan for a master's degree in Korea; Hangul uses system fonts, so no extra download (ADR 0008) | FR-14, B-16; `content/ko.json`; all tests now loop over four languages |
| CR-02 | 6 Dec 2026 | Amina (product owner) | The diary should open with pages that really turn, and the whole site should have more depth and effort, in her own style | Real page-turn library in HTML mode (ADR 0007); depth effects as progressive enhancement (ADR 0011) | FR-13, B-17, B-18; tests T23, T25 |
| CR-03 | 6 Dec 2026 | Amina, after the instructor's comment that the site should show real effort | Senior-level engineering quality | Linters, unit tests, CI/CD with gated FTP deploy, Lighthouse audit, web manifest, schema.org data, ADRs | B-19; NFR-05, NFR-06 measures |
| CR-04 | 6 Dec 2026 | Amina (product owner) | The diary should play an opening animation when it reaches the middle of the screen: the first page opens and the pages riffle; more animation and 3D details like top specialists use | Intro sequence with the page-turn library; section titles that rise out of a mask; magnetic buttons; cross-page view transitions; all progressive enhancement (ADR 0012) | FR-13 updated; tests T26, T27 |

