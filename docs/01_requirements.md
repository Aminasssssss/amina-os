# T1. Requirements baseline and Agile plan

## 1. Context

amina.os is the personal website of Amina Zhumatayeva, an Information Systems student at KBTU. It started as a one-file English portfolio made in a vibe-coding session on 18 November 2026 (iteration 0). For TSIS #01 it was rebuilt as a static three-language website (Kazakh, Russian, English) with a documented engineering process.

## 2. Target audience and user goals

| Audience | What they want from the site | What they must find quickly |
|---|---|---|
| Recruiters and hiring managers (internships, junior ML or full-stack roles) | Decide in under a minute if Amina fits a role | Role, experience, skills, projects, CV, contact |
| Admissions and exchange coordinators (Europe, Korea) | Check education and study plans | University, major, school, courses, future plans |
| Hackathon organizers and teammates | See what she can build and how she presents | Hackathons, pitches, Hixwood, GitHub |
| Course instructor and teaching assistants | Check every TSIS requirement | All required content, 3 languages, privacy, working links |
| Family and friends in Kazakhstan | Read about Amina in their language | Kazakh and Russian versions |

## 3. Scope

In scope: a home page with introduction and language selector; education; completed and current subjects; learning portfolio; achievements, hobbies and extracurricular activities; work experience; projects with filters and safe links; future plans; contact with a validated form; a one-page CV for recruiters; a privacy statement; a 404 page; full Kazakh, Russian and English versions; desktop and mobile layouts; deployment on InfinityFree over HTTPS.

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
| FR-01 | The root page shows a short introduction in all three languages and a clear language selector. | Must |
| FR-02 | Every main page (portfolio, CV, privacy) is available in Kazakh, Russian and English, and has a language switcher that opens the same page in the other language, keeps the current section and remembers the choice. | Must |
| FR-03 | The education section shows KBTU, the major (Information Systems), years, and the previous school. | Must |
| FR-04 | The site lists completed and current subjects with accurate short descriptions and a small learning portfolio. | Must |
| FR-05 | The site presents achievements (olympiads, debate, hackathons, pitches), hobbies and extracurricular activities. | Must |
| FR-06 | The projects section lists projects with description, technologies and safe external links, and can be filtered by category. | Must |
| FR-07 | The work section presents professional experience in an interactive player. | Should |
| FR-08 | The site presents future study and career plans. | Must |
| FR-09 | The contact section shows the email (with a copy button), LinkedIn and GitHub, and a contact form that validates input in the page language and prepares an email. | Must |
| FR-10 | A one-page CV ("recruiter view") is available in all three languages and prints cleanly to A4. | Should |
| FR-11 | A privacy statement explains what is stored, what is not collected and how photos are handled. | Must |
| FR-12 | Unknown addresses show a 404 page in all three languages with links back home. | Should |

## 8. Non-functional requirements

| ID | Category | Requirement | Measure |
|---|---|---|---|
| NFR-01 | Responsiveness and motion | Works from 360 px phones to 1440 px desktops; respects reduced-motion settings. | No horizontal scroll at 360, 768, 1280 px on all pages; with reduced motion the diary is open and no video autoplays |
| NFR-02 | Accessibility and usability | WCAG 2.1 AA level for automated checks; full keyboard use; meaningful alt text; skip link; language switch in one click on every page. | axe-core: 0 serious or critical violations on 11 pages at 2 widths |
| NFR-03 | Privacy | No student ID, phone, address, grades or documents; other people's faces blurred; no trackers; email not in plain HTML. | Static scan of all published files; manual photo review |
| NFR-04 | Security | HTTPS only; Content Security Policy without inline scripts; no third-party requests; untrusted text only through textContent; no secrets in the repository. | CSP present on every page; no external resources; secret scan clean; inline script injection blocked |
| NFR-05 | Performance and dependability | First screen loads without waiting for lower images; fonts are split by unicode range; content is readable without JavaScript. | Lazy images below the first screen; no-JS test passes |
| NFR-06 | Maintainability | Content is separated from presentation; one build command; documented commands and conventions. | All text in content/*.json; `python3 tools/build.py`; README and AGENTS.md |
| NFR-07 | Compatibility | Latest Chrome, Safari and Firefox on desktop; Safari on iPhone and Chrome on Android. | Automated tests in Chromium; manual checks in Safari and on a phone |

## 9. User stories and acceptance criteria

**US-01 Recruiter, first look.** As a recruiter, I want to understand who Amina is and switch to my language, so that I can decide quickly if she fits.
- AC-01.1 Given I open the root address, when the page loads, then I see an introduction in three languages and three language buttons.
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
- AC-06.2 Given the site, when I look for education, subjects, achievements, activities, projects, plans, contact and privacy, then each one is present in all three languages.
- AC-06.3 Given the published files, when they are scanned, then they contain no student ID, phone number, grades or secrets.
- AC-06.4 Given any page, when it loads, then no link or asset returns an error.
- AC-06.5 Given an unknown address, when I open it, then a 404 page in three languages with links home is shown.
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

## 11. Iterations and supervision checkpoints

| Iteration | Dates | Goal | Result |
|---|---|---|---|
| 0 | 18 Nov 2026 | First vibe-coded portfolio from Amina's references | English one-file page, published as a private web page |
| 1 | 4 Dec 2026 | Add the SOUL CAMP final and 3D effects after Amina's feedback | Hixwood section, opening diary, 3D tiles and folders |
| 2 | 4-5 Dec 2026 | Meet TSIS requirements: three languages, missing content, privacy, accessibility, tests | Static multi-page site, 37 automated tests passing |
| 3 | 5-6 Dec 2026 | Agentic review, deployment, launch evidence | Release v1.0.0 on InfinityFree |

| Checkpoint | What was prepared | Teacher feedback | What changed after it |
|---|---|---|---|
| #01 Requirements approval | This document: scope, public/private content, stories, criteria, backlog | (Amina fills in) | (Amina fills in) |
| #02 Design approval | docs/03_design.md: sitemap, wireframes, UML, architecture, language plan | (Amina fills in) | (Amina fills in) |
| #03 Prototype review | Iteration 0 and 1 pages, repository structure, risk list | (Amina fills in) | (Amina fills in) |
| #04 Quality review | Traceability, executed tests, defect log, agentic review | (Amina fills in) | (Amina fills in) |
| #05 Launch review | Public URL, final evidence, reflection, demo | (Amina fills in) | (Amina fills in) |

Changes driven by the student's own review between iterations are recorded in docs/defects.md and in the commit history.
