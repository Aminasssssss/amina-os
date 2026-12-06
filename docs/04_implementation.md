# T4. Vibe-coded implementation

## 1. Tool

Vibe-coding platform: **Claude by Anthropic (claude.ai web app, agentic mode with a cloud workspace)**. The configured model for the TSIS session was `claude-opus-5-5` (the serving model can differ; the platform shows only the configured name). Deployment steps on Amina's Mac use **Claude Code**. Plan used: the free Claude plan; usage limits made the work slower (see the reflection).

## 2. Initial prompts and first usable outputs

The full prompts and responses are in `03_AI_Evidence.pdf`. Short version:

| Iteration | Initial prompt (exact excerpt, Russian; full text in 03_AI_Evidence) | First usable output | Where it is saved |
|---|---|---|---|
| 0 (18 Nov) | «...тебе надо теперь мне сделать классный портфолио прям gen z aesthetic прям dreamy vibes как soul higgsfield ... то что мы с тобой делали сюда не выкладывай ... больше то что я fullstack ml engineer ...» (with five reference videos and Pinterest screenshots; full text in 03_AI_Evidence, E0) | First version: a pastel "desktop" page with Windows-style windows (badge, Sims actions, experience.exe, project files, achievements board). Amina rejected the look in her next message; it was not kept in the repository, only its description (E0) | none (replaced) |
| 0 (18 Nov) | Follow-up after the first version: the look did not match her references (exact words in E1) | First usable output: the scrapbook rebuild where each section copies one object from her moodboard (diary cover, media player, folders, receipt, tickets, Sims scene, mailbox) | commit `6a9f2a6`, `prototype/index.html` |
| 1 (4 Dec) | «...была на хигсфилд хакатоне для девочек в алматы прошла на финал среди 100 девушек по тех направлению защитила свой проект который сделала на их supercomputer вот его тоже надо добавить в мой портфолио...» | SOUL CAMP section with the Hixwood demo video | commit `0de67f7` |
| 1 (4 Dec) | «...добавим 3d что то например чтобы там дневник открывался и еще чтобы the projects issue там моя фотка ... из квадратиков ... 3d ... с файлами тоже можно поиграться...» | 3D diary, tile poster, folders, holo tickets | commit `841a160` |
| 2 (4 Dec) | «прям чтобы по тсис я набрала фулку ... это портфолио которое буду показывать например гугл ...», then «давай там чтобы фуллку брать все делай» | Trilingual static build from content files; first build screenshot showed 3 defects (D-01..D-03) | commits `42d7ed7` to `adef2e0` |
| 4 (6 Dec) | «и еще дневник может как то реалистично открываться чтобы типа прям листы как в мультиках перелистывались ...», «он говорил чтобы мы еще на каком то допол языке делали кроме kaz rus eng корейский либо какой то европейский», «...чтобы прям на уровне рил сениора было» | Flipbook diary, Korean pages, depth effects, quality gates; screenshots showed 2 visual defects (D-19, D-20) | commits after `301d166` |

## 3. Code structure

- Semantic HTML: `header`, `main`, `section` with headings, `nav` for menus, `article` for project folders and school passes, `figure`/`figcaption` for photos, `form` with `label`s, `table` for the plans board.
- Maintainable CSS: one stylesheet with CSS variables for colors and fonts; sections grouped and commented; responsive rules at 980 px and 620 px; reduced-motion rules; a Korean block (`html:lang(ko)`). Checked by Stylelint.
- JavaScript only where it adds behaviour (desk physics and parallax, slider, camcorder, curved film, poster triptych, player, 3D effects, form). Each feature runs inside a `safe()` guard, so one error cannot stop the others. The form rules are a separate module (`src/js/form-validate.js`) used by the page and by Node unit tests. One library: StPageFlip 2.0.7 (MIT) for the diary page turns, vendored in `src/js/vendor/` with its licence (ADR 0007). Checked by ESLint, which also forbids `innerHTML`.
- Content separate from presentation: all text in `content/*.json`, templates only reference keys.

## 4. Repository

Git repository with meaningful commits (see `git log`; pushed to GitHub at launch, see docs/08), `README.md` (purpose, structure, commands, deploy, licenses), `AGENTS.md` (scope, commands, conventions, acceptance criteria), Architecture Decision Records in `docs/adr/`, and GitHub Actions workflows in `.github/workflows/` (CI on every push, deploy only after tests pass).

## 5. Inspection of generated files

| What was checked | Finding | Action |
|---|---|---|
| Unused code and third-party loads | The prototype loaded seven font families from Google Fonts (third-party request, blocked by a strict CSP) and had all CSS and JS inline in one file | Fonts self-hosted; CSS and JS moved to separate files so the CSP can forbid inline scripts |
| Placeholder text | None left; test T05 fails on raw `{{`, `{%` or "undefined" in pages | — |
| Fabricated claims | The first SOUL CAMP draft was checked against Amina's words: "finalist", "among 100 participants", "tech track"; a stage photo with prize cheques was not used because it could suggest a win | Wording kept to "finalist"; photo left out |
| Exposed secrets | No keys or passwords in the project; T05 secret scan | — |
| Unnecessary packages | One runtime file (the vendored page-flip library); all other packages are dev tools: fonts, axe-core, linters, Lighthouse | 20 dev packages in package.json, all pinned to exact versions, plus package-lock.json; CI installs with `npm ci` |
| Prototype bug | Ticket note class `tn` clashed with the then/now frame (D-02) | Fixed |
| Template bug | `ui.copy` key collided with Python `dict.copy` (D-01) | Fixed |
