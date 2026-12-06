# RV2: second independent review, grading against the TSIS #01 slides (6 Dec 2026)

A separate Claude agent instance, which had not seen how the work was produced, read the 55-page TSIS #01 slides, the repository, the draft PDFs and the built site (read-only), checked 14 claims against code and site, and checked the work task by task (T1-T8) against the slides.

Its main conclusion: the biggest open item was deployment (no public URL yet), followed by the student-only items; the findings it could check in the repository are listed below.

| Finding | Reviewer's evidence | Decision | Action |
|---|---|---|---|
| 03_AI_Evidence.pdf stopped in the middle of E6; tables printed as raw text | Literal `<script>` in the review notes became a real tag; Markdown inside response blocks was not rendered | Accepted | `md_in_html` and a guard against script tags in `tools/build_report.py`; PDF now contains E0-E9 |
| The real initial prompt and first output of iteration 0 were missing | docs/04 quoted a follow-up message as the "initial prompt" | Accepted | E0 added with the exact initial prompt and first response from the 18 Nov chat; docs/04 corrected |
| E1 "complete" response looked like an English translation of a Russian reply | Other replies are in Russian | Rejected after checking | The original chat shows the rebuild reply was written in English; label now says so |
| Several responses were summaries but labelled "complete" (E4, E5, E7, E8) | Labels | Accepted | Exact final replies added for E7 and E8; E4 and E5 relabelled honestly |
| Privacy statement said every photo shows Amina | Five SOUL CAMP photos show the event, not her | Accepted | Text corrected in all four languages |
| Docs named the role of the person whose face is blurred | docs/02, E4 | Accepted | Removed from docs/02; redacted in E4 with a note |
| Launch check IDs D-01..D-08 clashed with defect IDs | docs/06 | Accepted | Renamed L-01..L-08 |
| "12 pinned dev packages" was wrong | 20 packages, 8 with `^` | Accepted | All 20 pinned to exact versions; text corrected |
| Blur on the person next to Amina in the Pizza Pitch photo was weak | `pizza.jpg` | Accepted | Stronger blur on all three other people (D-27) |
| Smaller stale items: T-08 vs T05, "3 languages", CR and exchange order, CI only on main, `markdown` missing from requirements | Various | Accepted | Corrected |
| Only one completed course; hobbies not labelled as such; menu labels "next" and "mail" unclear | Content | Accepted | Hobbies: Amina listed them; added to the creative section and the CV in four languages; English menu says "plans" and "contact" (D-28). Completed courses: waiting for Amina's list |
| Teammates named on the site without recorded permission | SOUL CAMP chip | Open | Amina to confirm her teammates agree |
| Not deployed; reflection, user test, Safari/phone tests, language review, checkpoint feedback empty | docs/06, docs/08 | Student-only | Amina does these; nothing is written for her |
| Git history is compressed into two days; strong engineering extras must be explained at the demo | git log | Noted | Commit dates and order are kept as they are; Amina prepares to explain the architecture. (Later, the history was cleaned for privacy only: D-29, D-30, D-31) |

# RV3: third independent review (6 Dec 2026, after the fixes above)

A new agent instance, which had not seen how the work was produced (it could read the record of the second review above), repeated the grading. Its main conclusion again: deployment and the student-only items are the largest open items.

| Finding | Decision | Action |
|---|---|---|
| Unblurred original photos, the friends' photo-booth strips, the student ID and GPA were still in the local git history (`prototype/media/`, an old test) | Accepted | History cleaned before the first push (D-29, `history_cleanup.md`); privacy test uses generic patterns; student ID kept in a git-ignored file |
| Sitemap and component diagrams still showed 3 languages and missed iteration 4 | Accepted | Diagrams updated and re-rendered; design text about the diary updated |
| "The assistant did not work from vague prompts" contradicts the exact prompts | Accepted | Section rewritten: the short prompts worked because the context files were built once and given with every step |
| Stale numbers (37 tests in iteration 2, D-14..D-22, Lighthouse 98, "GitHub repository", `release.zip` kept with the submission, iteration 3 "released", "three languages" in test docstrings, ADR 0003 claim about the slides) | Accepted | Corrected; the Lighthouse number inside an exact quote is kept and explained with a note |
| AC-06.2 and AC-07.2 mapped to tests that do not check them | Accepted | New test T28 checks every required content item and the privacy removal section in all languages |
| Descriptive project tags shown in English on all language pages | Accepted | Translated per language (`projects.tag_names`) |
| Korean hero mixed informal 나는 with polite endings | Accepted | Korean made polite (저는, 제); "내 메일 앱" (my mail app) corrected to the visitor's mail app; three titles were still informal and were fixed later (RV4, D-33) |
| E1 printed a raw tool call; no separate refactoring exchange | Accepted | E1 questions formatted as text; E1 relabelled as redesign, refactoring linked to E4 and its commit |
| `axe_report.json` contained only `{}` | Accepted | The report now records tool, rules, pages, widths and the (empty) list of violations |
| Final commit hash on the title pages will go stale | Noted | PDFs are rebuilt last, after the launch commit (TSIS_TASK step 7) |
| Deployment, reflection, user test, language review, checkpoint feedback, own evaluations, course list, teammates' permission | Student-only | Left for Amina |

# RV4: fourth independent review (6 Dec 2026)

A new agent instance repeated the check. Main conclusion: deployment and the student-only items are the largest open items; one serious repository problem remained.

| Finding | Decision | Action |
|---|---|---|
| Student ID still in the repository in lower case (docs/08 example subdomain, and its history); the cleanup record claimed otherwise | Accepted | Removed; second history pass; repository-wide case-insensitive scan in T05; record corrected (D-30) |
| One informal Korean form left (내가) | Accepted | 제가 (two more were found by RV5, D-33) |
| "Requirements before code" contradicted by git order | Accepted | docs/01 now states the real order |
| Screenshots, wireframes, DD-01 and one review row out of date | Accepted | Screenshots retaken, wireframes regenerated, texts corrected |
| Deploy workflow would fail on the release tag without secrets | Accepted | Job skipped until `SITE_URL` is set |
| Stage photo shows company growth figures while docs/02 said revenue is omitted | Accepted, needs Amina | Documented as an exception to confirm; figures will be blurred if the company prefers |
| D-29 credited to the wrong review; IDs wrapping in report tables; Lighthouse possibly measured the still test page | Accepted | Corrected; first table column no longer wraps; Lighthouse now loads `?anim=1` and was re-run |
| Grade estimates and "full-mark" titles read as optimising for the grader | Accepted | Percentages removed from the review records; exchange title neutral |
| Old ~90 MB zip copies may still hold the old history | Noted | Amina deletes older copies of `amina-os.zip` and uses only the newest |
| Deployment, reflection, tests with people, language review, checkpoint feedback, own evaluations, course list, teammates' permission | Student-only | Left for Amina |

# RV5: fifth independent review (6 Dec 2026)

A new agent instance repeated the check (it could read the earlier records). Main conclusion: deployment and the student-only items are the largest open items. Privacy across the whole history passed (ID in any case, GPA, phone, unblurred photos).

| Finding | Decision | Action |
|---|---|---|
| Photo table in the report PDF cut off at the right edge | Accepted | Table cells wrap; only short IDs stay on one line (D-32) |
| Background faces fairly clear in `yellowcafe.jpg` | Accepted | Blurred, also in history (D-31) |
| Korean titles with 내가 contradict the RV4 claim | Accepted | Fixed (D-33) |
| AI-evidence PDF title promised "complete responses" | Accepted | Title says exact or labelled where summarised |
| Acceptance criteria printed as run-on text; wireframes too small in the PDF | Accepted | Lists render as lists; wireframes shown one under the other |
| RV2 record said "history left as it is", which contradicts the cleanup; iteration 3 dates; ID collisions R1/R-01/review numbers | Accepted | Wording corrected; dates 4-6 Dec; reviews renamed RV2-RV5 with an ID note in docs/07 |
| Stage photo figures, teammates' permission, plan used, course list, own evaluations, deployment and tests with people | Student-only | Left for Amina |

# RV6: sixth independent review (6 Dec 2026)

A new agent instance repeated the check, asked to look only for problems the assistant can still fix. Privacy of the ID, GPA, phone and the earlier photos passed across all commits.

| Finding | Decision | Action |
|---|---|---|
| Bystanders recognisable in `olive.jpg` and `green.jpg`, borderline in `beanie.jpg` | Accepted | Blurred, plus `painting.jpg` found in a full photo review; history cleaned (D-34) |
| "7 photos blurred" out of date | Accepted | Now 12 everywhere (docs/02, docs/06, 04_Demo) |
| "R2" left in docs/07; review headings without RV IDs | Accepted | Fixed |
| Third-party company name in a project description not classified | Accepted, needs Amina | Row added to docs/02 for Amina to confirm (no NDA) |
| Photo cards covering the hero headline on phones | Accepted | Fixed (D-35) |
| Mac model named in the Claude Code task | Accepted | Removed |

# RV7: seventh independent review (6 Dec 2026)

| Finding | Decision | Action |
|---|---|---|
| Recognisable woman in the foreground of `soul-stage.jpg`; small faces in `stage.jpg` and `cardigan.jpg` | Accepted | Blurred; a full-size check of all 46 images then found two more (`soul-booth.jpg` reflection, `soul-room.jpg`); history cleaned; count now 16 (D-36) |
| "All 37 photos" overstated the D-34 check (44 photos in total, thumbnail size) | Accepted | Wording corrected; all 46 images re-checked at full size |
| Narrow columns split words ("hig h") and an inline bullet list in the evidence PDF | Accepted | Cells wrap only between words; lists render as lists |

# Update from Amina after RV7

Amina listed her other completed courses (Machine Learning, Web Development) and a fifth current course (Fundamentals of Business for Information Systems). They were added in all four languages; the study section now shows five current courses (3 + 2) and three completed courses in one row, so the layout stays even. The course descriptions are kept short and general because only the course names were given.

On 6 Dec 2026 Amina confirmed consent for the teammates' names, the Tengizchevroil mention and the stage-photo figures; docs/02 records it, and these items are closed.
