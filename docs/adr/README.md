# Architecture Decision Records

Short records of the important decisions in this project: the context, the decision, and what it costs.
Format: Michael Nygard's ADR template. A decision is never edited after it is accepted; a new ADR replaces it.

| No. | Decision | Status |
|---|---|---|
| [0001](0001-static-site-generator.md) | Static site built by a small Python + Jinja2 generator | Accepted |
| [0002](0002-url-per-language.md) | One URL per language (`/kk/`, `/ru/`, `/en/`, `/ko/`) | Accepted |
| [0003](0003-mailto-contact-form.md) | Contact form opens the visitor's mail app (mailto), no server | Accepted |
| [0004](0004-self-hosted-fonts.md) | Self-hosted OFL fonts, no Google Fonts or CDNs | Accepted |
| [0005](0005-strict-csp-no-inline-js.md) | Strict Content Security Policy, no inline JavaScript | Accepted |
| [0006](0006-playful-site-plus-plain-cv.md) | Keep the playful design, add a plain CV page for recruiters | Accepted |
| [0007](0007-flipbook-library.md) | StPageFlip for the diary page-turn effect | Accepted |
| [0008](0008-korean-system-fonts.md) | Korean as the fourth language, with system fonts | Accepted |
| [0009](0009-responsive-images.md) | Responsive WebP images generated at build time | Accepted |
| [0010](0010-ci-and-ftp-deploy.md) | GitHub Actions for tests, FTP deploy only after tests pass | Accepted |
| [0011](0011-depth-effects-progressive.md) | 3D effects as progressive enhancement | Accepted |
| [0012](0012-diary-intro-and-motion-polish.md) | Diary intro sequence and motion polish | Accepted |
