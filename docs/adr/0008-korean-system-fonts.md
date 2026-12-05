# 0008. Korean as the fourth language, with system fonts

Date: 2026-12-06 · Status: Accepted

## Context
The instructor asked for one extra language besides Kazakh, Russian and English (Korean or a European language). Amina plans a master's degree in Korea or Europe, so Korean is useful for her goal. Korean web fonts are large (several MB per weight) and the display fonts of the design have no Hangul.

## Decision
Add `content/ko.json` with every key (polite 해요체 style) and `/ko/` pages. For `html:lang(ko)` the CSS switches to the system Korean fonts (Apple SD Gothic Neo, Malgun Gothic, Noto Sans KR) and uses `word-break: keep-all` so Korean words are not broken in the middle.

## Consequences
- Plus: no extra download; Korean looks native on every phone and computer.
- Plus: the build checks that Korean has the same keys as English, so it cannot fall behind.
- Minus: the Korean text should still be reviewed by a native speaker; this is listed as an open item in `docs/05_multilingual_accessibility.md`.
