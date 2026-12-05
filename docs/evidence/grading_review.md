# Second independent review: grading against the TSIS #01 slides (6 Dec 2026)

A separate Claude agent instance, which had not seen how the work was produced, read the 55-page TSIS #01 slides, the repository, the draft PDFs and the built site (read-only), checked 14 claims against code and site, and estimated a grade per task T1-T8. The slides give no points per task, so the reviewer used 10 points per task as its own assumption.

Its estimate: about 60 % as the work stood (mainly because the site is not deployed yet and the student-only items are empty), about 81 % with the student-only items done, about 86 % with the repository fixes below as well.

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
| Git history is compressed into two days; strong engineering extras must be explained at the demo | git log | Noted | History is left as it is (no rewriting); Amina prepares to explain the architecture |
