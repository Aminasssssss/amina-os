# T7. Repository, AI workflow and agentic code review

## 1. AI workflow

| Exchange | Date | Activity | Tool and model | Prompt summary | Output used |
|---|---|---|---|---|---|
| E0 | 18 Nov 2026 | First generation | Claude (claude.ai) | Initial prompt: a Gen Z, dreamy portfolio like Higgsfield Soul, from her GitHub, achievements and reference videos; leave out joint client work | First version (pastel desktop), rejected in E1; not kept in the repository |
| E1 | 18 Nov 2026 | Design (redesign) | Claude (claude.ai) | Amina rejected the first look ("not the vibe I wanted") and chose a mood; the assistant rebuilt the page from her references | Prototype v3 (`6a9f2a6`) |
| E2 | 4 Dec 2026 | Implementation | Claude, configured model `claude-opus-5-5` | Add the SOUL CAMP final and the Hixwood project | SOUL CAMP section (`0de67f7`) |
| E3 | 4 Dec 2026 | Implementation | same | Add 3D: opening diary, photo tiles, folders | 3D pass (`841a160`) |
| E4 | 4 Dec 2026 | Planning and refactoring (prototype split into content, templates, CSS, JS: `2f25f5b`) | same | Make the portfolio the TSIS #01 project at a professional level, meeting every requirement, and keep all ideas | Requirements, architecture, trilingual build plan |
| E5 | 4-5 Dec 2026 | Testing and debugging | same, with Playwright and axe-core | Test failures and screenshots given to the assistant as input | Fixes D-01..D-07 |
| E6 | 5 Dec 2026 | Review | separate Claude agent instance (read-only) | Review against requirements, security, accessibility, maintainability | 15 findings, decisions below |
| E7 | 6 Dec 2026 | Change requests, implementation, testing | Claude, configured model `claude-opus-5-5`, with Playwright, axe-core, Lighthouse | Korean as extra language; realistic page-turn diary; more depth in her style; senior-level quality | Korean pages, flipbook, depth effects, CI/CD, linters, unit tests, ADRs (D-14..D-24) |
| E8 | 6 Dec 2026 | Change request, implementation | same | Opening animation for the diary when it reaches the middle of the screen; more animation like top specialists | Diary intro, title reveal, magnetic buttons, view transitions (D-25) |
| RV2 | 6 Dec 2026 | Second review (grading) | separate Claude agent instance (read-only) | Check the work task by task against the TSIS slides, verify claims, list gaps by importance | 14 findings: 10 accepted and fixed (the course list still needs facts from Amina), 1 rejected after checking, 2 left to Amina, 1 noted (`docs/evidence/grading_review.md`) |
| RV3 | 6 Dec 2026 | Third review (grading) | new separate Claude agent instance (read-only) | Same task as RV2 (it could read the RV2 record in the repository, but had not seen how the work was produced) | 11 findings: 9 accepted and fixed, 1 noted, 1 group left to Amina (`docs/evidence/grading_review.md`) |
| RV4 | 6 Dec 2026 | Fourth review (grading) | new separate Claude agent instance (read-only) | Same task; could read the earlier records | 10 findings: 7 accepted and fixed, 1 accepted pending Amina's decision (stage photo), 1 noted, 1 group left to Amina (`docs/evidence/grading_review.md`) |
| RV5 | 6 Dec 2026 | Fifth review (grading) | new separate Claude agent instance (read-only) | Same task; could read the earlier records | 9 findings in the repository: 7 accepted and fixed, 2 left to Amina (`docs/evidence/grading_review.md`) |
| RV6 | 6 Dec 2026 | Sixth review (grading) | new separate Claude agent instance (read-only) | Look only for what the assistant can still fix | 6 findings: 5 accepted and fixed, 1 accepted pending Amina's confirmation (`docs/evidence/grading_review.md`) |
| RV7 | 6 Dec 2026 | Seventh review (grading) | new separate Claude agent instance (read-only) | Look only for what the assistant can still fix | 3 findings, all accepted and fixed (`docs/evidence/grading_review.md`) |
| E9 | after deploy | Deployment and deployed checks | Claude Code on Amina's Mac | Create the GitHub repository, push, run deployed checks | Repository created and pushed, CI green, release v1.0.0; live checks L-01..L-08 PASS, browser tests 27/30 (3 fail only because of the host's cookie check, see docs/08 section 3) |

IDs: E0-E9 are exchanges with the assistant; RV2-RV7 are the grading reviews by separate agent instances (the first review, the agentic code review, is E6). Finding IDs inside the code review (R1, S1, A1, M1, ...) belong to that review only; risks in docs/01 use the form R-01.

The exact prompts and the responses (exact, or labelled where summarised) with Amina's evaluation are in `03_AI_Evidence.pdf`.

## 2. Context engineering

Amina's own messages were short and informal (see the exact prompts in 03_AI_Evidence). The structure came from context that was built once and then given with every step: the requirements and conventions were written as files early in the TSIS work (by the assistant, checked by Amina), and every later step worked from them:
- **Requirements**: the 55-page TSIS #01 slides, then `docs/01_requirements.md` with FR, NFR and AC IDs.
- **Repository map**: the folder layout in `README.md` and `AGENTS.md`, and the build and test commands.
- **Constraints**: `AGENTS.md` conventions (text only in content files, no inline scripts, no private data, no invented facts, no em dashes).
- **Relevant files**: only the files to change, plus test output and screenshots as evidence.
- **Facts**: Amina's own statements (education, work, hackathon, plans) and her files (pitch deck, photos), saved in the content files.

The reviewer agent got the same context: AGENTS.md, requirements, design, and the list of files to read, with a strict read-only rule.

## 3. Agentic code review

**Prompt (summary).** A separate agent instance reviewed commit `435038f` read-only from four views: requirements, security, accessibility and maintainability. It had to give ID, severity, file and line, evidence, a fix, and say which suggestions the student might reasonably reject. Full prompt and full output: `03_AI_Evidence.pdf`, exchange E6; raw output saved in `docs/evidence/agent_review.md`.

**Independent verification.** Before changing anything, the important findings were reproduced with a browser script (`docs/evidence/review_verification_before.txt`):

```
S1 URL after no-JS submit: .../en/index.html?name=Test+User&email=t%40example.com&topic=Internship+or+job&message=hello+there+amina
R1 URL after switching from #plans by scrolling: .../ru/index.html
A1 camCap aria-live: polite | changed without user action: True
A4 boot visible after Tab then Escape (within 2 s): True
```

All four were confirmed. The other findings were checked by reading the cited lines.

## 4. Decisions

| Finding | Severity | Decision | Reason and evidence | Change and verification |
|---|---|---|---|---|
| A1 Camcorder caption is a live region that changes every 3.2 s; no pause (WCAG 2.2.2) | high | **Accepted** | Reproduced: caption changed with no user action and `aria-live="polite"` | Removed `aria-live`; rotation only while visible; pause button with `aria-pressed`; choosing a tape stops rotation. New test T22 |
| S1 Without JS the form submits by GET and puts name, email and message into the URL | medium | **Accepted** | Reproduced: URL contained the personal data, against the privacy note | Form hidden without JS (`html:not(.js) .letter`), the `[at]` address stays visible. T16 now checks it |
| R1 Language switch keeps the section only if the URL has a hash | medium | **Accepted** | Reproduced: scrolled to plans, switched, landed at the top | Script finds the section on screen when the link is clicked. New test in T08 |
| A2 Reduced motion still animates the hero photos and smooth scroll | medium | **Accepted** | CSS lines confirmed | Reduced-motion block turns off the drop animation, poster letters transition and smooth scroll |
| A3 Hidden table header "status" hard-coded in English | medium | **Accepted** | Line confirmed; T01 cannot see template strings | New key `ui.status_col` in the 3 languages of that time (Korean was added later with the same key) |
| M1 Test mode makes automated browsers see a different page | medium | **Corrected** | The reviewer's own advice was to keep the test mode; deleting it would make tests flaky. The real gap was that the animated page was never audited | Kept the test mode and added `test_axe_animated` (axe on the animated page with `?anim=1`, no reduced motion, after scrolling through all sections) |
| M2 One script block: one missing id stops all later features, including the form | medium | **Accepted** | Confirmed by reading `site.js` | Every feature runs in its own `safe()` block; the contact form is set up first |
| S2 HSTS missing; obsolete `interest-cohort`; photos cached 30 days | low | **Corrected** | Partly agreed. Removed `interest-cohort`; photo cache cut to 1 day so removal requests take effect quickly | HSTS not added: see rejected item below |
| S2a Add HSTS | low | **Rejected** | On a free subdomain where SSL is turned on by hand, HSTS can lock visitors out if the certificate lapses or renews late. AC-06.1 needs only the redirect, which is in place. The reviewer also listed this as a reasonable rejection | No change; documented in hosting limitations |
| S3 CSP written in 4 places, already drifting | low | **Corrected** | Agreed on the drift (root and 404 copies missed `media-src` and `form-action`) | CSP now defined once in `content/site.json` and rendered into all templates and `.htaccess` |
| S3a Remove `style-src 'unsafe-inline'` | low | **Rejected** | It would need about 50 `style` attributes rewritten (mostly CSS variables for positions). Scripts are already strict (`script-src 'self'`, no eval) and no visitor content reaches the page, so the gain is small for the risk of breaking layouts two days before the deadline | No change; listed as next improvement |
| R2 Privacy page does not show the contact address | low | **Accepted** | Confirmed | Address added at the end of the privacy page |
| R3 Copy fallback says "selected" but selects nothing | low | **Accepted** | Confirmed | Fallback now really selects the address and resets the label |
| A4 Intro overlay ignores Escape after a first Tab | low | **Accepted** | Reproduced | Any key closes the overlay; listener removed after closing. New test in T14 |
| A5 `touch-action:none` on hero photos | low | **Rejected** | The throwable photos are a core part of the design (DD-05); on a phone the page still scrolls when the swipe starts on the background or the text, which covers most of the hero | No change |
| M3 `_html` rule, empty English strings and list lengths not enforced | low | **Accepted** | Confirmed in `build.py` | Build now checks allowed tags and attributes, empty English values and list lengths. New test T21 |
| M4 Dead code and duplicated handlers | low/info | **Accepted** (partly) | Confirmed | Removed unused CSS (`.ctabs`, `.ctl`) and 3 unused keys; Play now toggles auto-advance; only the strings JS needs are shipped. The test hook `__aminaValidate` was kept: it holds no data and is used by T11 |
| Smaller items | info | **Accepted** | Confirmed | `aria-current="page"`; root page `h1`; one `h1` on the 404 page; film strip focusable only when it scrolls; `\r\n` in the mail body; language saved only when the visitor chooses it |

Summary: 12 accepted (M4 partly), 3 corrected (M1, S2, S3), 3 rejected (HSTS, unsafe-inline styles, touch-action), all with reasons and evidence.
