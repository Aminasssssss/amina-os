# T5. Multilingual and accessible experience

## 1. Four complete versions

Kazakh, Russian and English are the required languages. Korean was added as the extra language the instructor asked for (change request CR-01 in docs/01, ADR 0008).

| Item | kk | ru | en | ko | How it is checked |
|---|---|---|---|---|---|
| Essential content (all sections, CV, privacy, 404, root) | ✓ | ✓ | ✓ | ✓ | T01: same keys, no empty or untranslated strings; the build stops on a missing key |
| Navigation labels and language menu | ✓ | ✓ | ✓ | ✓ | T08 |
| Buttons, toasts, player, video and diary labels | ✓ | ✓ | ✓ | ✓ | T01, T23 |
| Form labels, topics, validation and success messages | ✓ | ✓ | ✓ | ✓ | T11 compares shown errors with each language file |
| Alt texts and ARIA labels | ✓ | ✓ | ✓ | ✓ | T01, T13 |
| Page metadata: title, description, `og:locale`, `lang`, schema.org data | ✓ | ✓ | ✓ | ✓ | T03, T24 |

Consistent structure: the three pages per language have the same sections, ids and order, so a visitor who switches language sees the same place. Consistent terminology: one glossary is used in each language:

| English | Kazakh | Russian | Korean |
|---|---|---|---|
| projects | жобалар | проекты | 프로젝트 |
| CV / recruiter view | түйіндеме / рекрутер нұсқасы | резюме / версия для рекрутера | 이력서 / 채용 담당자용 보기 |
| privacy | құпиялылық | конфиденциальность | 개인정보 |
| learning portfolio | оқу портфолиосы | учебное портфолио | 학습 포트폴리오 |
| machine learning | машиналық оқыту | машинное обучение | 머신러닝 |
| AI | ЖИ (жасанды интеллект) | ИИ | AI |
| e-signature (EDS) | ЭЦҚ | ЭЦП | 전자서명(EDS) |
| tech track | техникалық бағыт | техническое направление | 기술 트랙 |

Korean uses the polite 해요체 style everywhere (friendly but respectful, the usual tone of personal websites), and Korean words are never broken in the middle (`word-break: keep-all`).

## 2. Switching languages without getting lost

The language menu (ҚАЗ · РУС · ENG · KOR) is fixed at the top right of every page, also on phones (T09). The current language is marked with `aria-current="page"` and a lime background. Each link has `hreflang` and `lang` attributes and a full language name as tooltip. Switching keeps the page and the section (T08).

## 3. Encoding, characters and fonts

All pages declare `<meta charset="utf-8">` and the server sends `AddDefaultCharset UTF-8`. Kazakh letters Ә Ғ Қ Ң Ө Ұ Ү Һ І are covered by the self-hosted fallback fonts (T06). Korean (Hangul) uses the system fonts of the device (Apple SD Gothic Neo, Malgun Gothic, Noto Sans KR), so Korean pages download no extra font files. After deployment the launch check opens all four languages and takes screenshots.

## 4. Translation review

Automated translation helped with the first drafts. Untranslated or misleading text counts as an incomplete requirement, so Amina reads every Kazakh and Russian line (manual test M-03) and changes `content/kk.json` and `content/ru.json` where needed. The Korean text should be read by a native Korean speaker before the final release (open item, manual test M-07). Names of brands, events and technologies stay in Latin letters on purpose.

## 5. Accessibility

- axe-core finds 0 serious or critical WCAG 2.1 A/AA violations on all 14 pages at desktop and phone width, and on the animated home page in every language (T12). The first run found 158 contrast problems, fixed with a darker accessible pink `#C2187A` (D-04).
- Keyboard: skip link first, visible focus outline; the diary has "previous page" and "next page" buttons and a page counter announced politely to screen readers; filters and player use `aria-pressed`; the camcorder rotation has a pause button; the film strip is focusable when it scrolls sideways (T14, T22, T23, D-05).
- Screen readers: alt text for every meaningful photo in all four languages; decorative images have `alt=""` or `aria-hidden`; the split-flap board has a hidden plain-text copy; the camcorder caption is not a live region, so it does not interrupt (review finding A1).
- Motion: `prefers-reduced-motion` turns off animations, shows the diary pages as a plain grid, switches off all depth effects and stops autoplay (T15, T25).
- Without JavaScript the content stays readable, including every diary page (T16).
- Depth effects (desk parallax, curved film, poster triptych, glossy cards, diary intro, title reveal, magnetic buttons) use only transforms, opacity and clipping, never hide content for longer than the animation, and the diary intro stops on the first click, touch or key (WCAG 2.2.2, ADR 0011 and 0012).
