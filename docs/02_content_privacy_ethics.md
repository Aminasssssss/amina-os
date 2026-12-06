# T2. Content, privacy and ethical review

## 1. Content inventory (all four languages)

All visible text is stored per language in `content/kk.json`, `content/ru.json`, `content/en.json` and `content/ko.json` (same keys, checked by the build and by test T01). Counts are per language.

| Area | Items | kk | ru | en | ko | Source of facts |
|---|---|---|---|---|---|---|
| Page metadata | titles and descriptions for portfolio, CV, privacy, 404 | ✓ | ✓ | ✓ | ✓ | written for the site |
| Navigation and UI | 11 section links, CV link, language menu label, skip link, buttons, toasts, player and video labels | ✓ | ✓ | ✓ | ✓ | written for the site |
| Hero and lore | headline, role, 6 polaroid captions and alt texts, then/now slider, 6 childhood captions | ✓ | ✓ | ✓ | ✓ | Amina |
| Diary | 8 turning pages: cover, inside cover, 6 paragraphs on two lined pages, photo collage, next-chapter link, signature, back cover; page-turn labels and counter | ✓ | ✓ | ✓ | ✓ | Amina |
| Education | KBTU (major, years, exchange), Bilim-Innovation Lyceum (2019 to 2024), 5 current courses (fall 2026), 3 completed courses (Computer Networks, Machine Learning, Web Development), 3 learning portfolio items | ✓ | ✓ | ✓ | ✓ | Amina's earlier statements |
| Camera roll | 31 captions and alt texts | ✓ | ✓ | ✓ | ✓ | Amina's photos |
| Work | 4 work items, 3 member cards | ✓ | ✓ | ✓ | ✓ | Amina |
| On stage | setlist (6), olympiad tickets (4), note | ✓ | ✓ | ✓ | ✓ | Amina |
| SOUL CAMP | lead, 3 chips, 9 demo steps, 7 pipeline steps, 6 funnel labels, insight | ✓ | ✓ | ✓ | ✓ | Amina + Team 12 pitch deck |
| Projects | 12 folders, filters | ✓ | ✓ | ✓ | ✓ | Amina's GitHub |
| Stack, hobbies, sims | 14 receipt lines, 4 creative tiles, hobbies line (painting, travel, vocals and dombra, swimming), 5 actions, 6 needs | ✓ | ✓ | ✓ | ✓ | Amina |
| Plans | 4 rows, boarding pass | ✓ | ✓ | ✓ | ✓ | Amina (chat of 4 Dec 2026): exchange in Europe in spring, then a master's in Europe or Korea in ML, data science or AI |
| Contact | links, form labels, 4 topics, 5 validation messages, success text | ✓ | ✓ | ✓ | ✓ | written for the site |
| CV page | summary, 3 experience items, 3 education items, 5 projects, 6 achievements, skills, languages, plans | ✓ | ✓ | ✓ | ✓ | Amina |
| Privacy page | 8 sections | ✓ | ✓ | ✓ | ✓ | written for the site |
| 404, root | messages | ✓ | ✓ | ✓ | ✓ | written for the site |

Brand and technology names (amina.os, Hixwood, Enactus KBTU, Python, FastAPI and similar) stay in Latin letters in every language on purpose; test T01 allows only a fixed list of such strings to be identical to English.

**Translation review.** Kazakh and Russian texts were drafted with AI assistance and must be read by Amina before release (risk R-01). Review status: Russian: confirmed by Amina on 6 Dec 2026; Kazakh: confirmed by Amina on 6 Dec 2026. Korean was drafted with AI assistance in polite 해요체 style and should be read by a native speaker (manual test M-07).

## 2. Photos, icons and external items

| Item | Where | Source and owner | Other people | Decision |
|---|---|---|---|---|
| 31 personal photos (`river`, `hanbok`, `locks`, `park`, `mosaic`, `mosaic2`, `orange`, `polka`, `chair`, `green`, `bows`, `autumn`, `painting`, `umbrella`, `olive`, `amina`, `lake`, `floral`, `levis`, `amber`, `sunny`, `cardigan`, `wallpaper`, `gingham`, `yellowcafe`, `car`, `beanie`, `rug`, `exit`, `stage`, `stage-face`) | hero, camera roll, posters, sims, CV | Amina, own photos | Strangers in the background only; their faces are blurred in `yellowcafe.jpg`, `olive.jpg`, `green.jpg`, `beanie.jpg`, `painting.jpg` and `cardigan.jpg` (D-31, D-34, D-36) | Public |
| `pizza.jpg` (Pizza Pitch) | on stage, camera roll | Amina | One person next to Amina, two people behind | Faces of the other people blurred; can be restored if the person gives permission |
| 7 childhood photos (`kid-*`) | lore | Amina's family archive | Other children and an adult in `kid-cake`, `kid-lilac`, `kid-penguin`, `kid-tiara`, `kid-yellow` | Other faces blurred; Amina is the subject |
| SOUL CAMP photos (`soul-booth`, `soul-stage`, `soul-bag`, `soul-room`, `soul-generate`) | SOUL CAMP | Amina, taken at the event | Booth screen with small faces; crowd seen from behind | Booth screen blurred; crowd not recognizable. One photo with prize winners on stage was left out because it could suggest that Amina won a prize. The photo strip with friends was left out (no permission). |
| Hixwood demo video, pixel dinosaur, poster frame | SOUL CAMP | Team 12 (Elvira, Amina, Aitalina), from the team's pitch deck | No people | Public; teammates named by first name only, as on the final slide, with their permission (confirmed by Amina on 6 Dec 2026) |
| Icons and stickers (stars, gems, plumbob, folder clips, player buttons) | everywhere | drawn in inline SVG for this site | none | Own work |
| Fonts | everywhere | Fontsource, SIL OFL 1.1 | none | Licensed, see `src/fonts/LICENSES.md` |
| Certificates and documents | none published | | | The participant certificate visible in `pizza.jpg` is not readable at web size; no scans of certificates, diplomas or IDs are published |

## 3. Personal details classification

| Detail | Class | Where |
|---|---|---|
| Full name, photo | Public | everywhere |
| University, major, years of study | Public | study section, CV |
| City (Almaty) | Public | hero, CV |
| Previous school name and years | Public | study section, CV |
| Employer and role | Public | work section, CV |
| Exchange university and term | Public | study section, plans |
| Email | Public, but not in plain HTML | assembled by JavaScript from two parts; HTML shows "name [at] gmail.com" |
| LinkedIn, GitHub | Public | contact, CV |
| Olympiad and hackathon results | Public | on stage, CV |
| Student ID | Private, omitted | report only, not on the site |
| GPA and grades | Private, omitted | nowhere |
| Phone number, home address, date of birth | Private, omitted | nowhere |
| Exact class schedule, tutoring hours | Private, omitted | nowhere |
| Teammates' surnames, family members, friends | Omitted | not on the site |
| Third-party data named on the site | Public mention, confirmed | The ML-Process-Optimizer project says it used real Tengizchevroil sensor data. Amina confirmed on 6 Dec 2026 that she has permission to name the company and the data publicly. |
| Company internal details (clients, revenue, code) | Omitted from the site text | only public-level descriptions of work projects. Exception, confirmed: the stage photo `stage.jpg` shows Amina's pitch slide at AI & Digital Bridge 2026 with the growth figures (MRR) she presented publicly on stage. Amina confirmed on 6 Dec 2026 that she has permission to publish it. |

Test T05 (`test_no_private_identifiers`) scans every published HTML file for the student ID, phone patterns and GPA.

## 4. Privacy and ethical risk assessment

| Risk | What could go wrong | Controls in this site |
|---|---|---|
| Oversharing | Personal photos, schedule or location details help strangers find Amina; childhood photos reused out of context | Only city level location; no schedule; no phone or address; privacy note explains removal requests; photos chosen by Amina |
| Photos of other people | Publishing someone's face without consent | Faces blurred in 16 photos (7 with known people from the start, 9 more with bystanders: D-31, D-34, D-36); crowd photos from behind; a photo with friends left out; restore only after permission |
| Copyright | Using fonts, images or video without a license | OFL fonts with license file; own photos; team's own video and art; no stock images; reference designs from Pinterest only inspired the layout, nothing copied |
| False claims | AI text invents numbers, awards or roles | Every claim comes from Amina's own statements or files; SOUL CAMP wording says "finalist", not "winner"; numbers on the SOUL CAMP funnel come from the team's research and are labeled as such; work items are described without confidential details |
| Bias in generated text | AI writes stereotyped or exaggerated text, or Kazakh text that sounds unnatural | Amina reviews Kazakh, Russian and English, a native speaker is asked to review Korean; neutral professional tone on the CV; no gendered assumptions in UI text |
| Account security | Hosting, GitHub or email accounts taken over; secrets leaked in the repository | No passwords or tokens in the repository (test T05 secret scan); 2FA recommended for GitHub and InfinityFree; hosting password never shared in submissions; source backed up in GitHub |

## 5. Contact method

The contact section offers a copy-to-clipboard email address, LinkedIn and GitHub links, and a form that only prepares an email in the visitor's own mail app. No phone number, no address and no server-side form. The email address is not written as plain text in the HTML, which reduces scraping by spam bots.

**Repository history.** Before the first push the git history was cleaned so that no unblurred original photo, the unpublished photo-booth strips, the student ID or GPA exist in any commit (defect D-29, `docs/evidence/history_cleanup.md`).

**Permissions recorded (6 Dec 2026).** Amina confirmed that she has consent from everyone concerned for: the teammates' first names in the SOUL CAMP section (Team 12), the Tengizchevroil mention in the ML-Process-Optimizer project, and the growth figures visible on the pitch slide in `stage.jpg`.
