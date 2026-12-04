# T5. Multilingual and accessible experience

## 1. Three complete versions

| Item | kk | ru | en | How it is checked |
|---|---|---|---|---|
| Essential content (all sections, CV, privacy, 404, root) | ✓ | ✓ | ✓ | T01: same keys, no empty or untranslated strings |
| Navigation labels and language menu | ✓ | ✓ | ✓ | T08 |
| Buttons, toasts, player and video labels | ✓ | ✓ | ✓ | T01 |
| Form labels, topics, validation and success messages | ✓ | ✓ | ✓ | T11 compares shown errors with each language file |
| Alt texts and ARIA labels | ✓ | ✓ | ✓ | T01, T13 |
| Page metadata: title, description, `og:locale`, `lang` | ✓ | ✓ | ✓ | T03 |

Consistent structure: the three pages per language have the same sections, ids and order, so a visitor who switches language sees the same place. Consistent terminology: one glossary is used in each language:

| English | Kazakh | Russian |
|---|---|---|
| projects | жобалар | проекты |
| CV / recruiter view | түйіндеме / рекрутер нұсқасы | резюме / версия для рекрутера |
| privacy | құпиялылық | конфиденциальность |
| study / education | оқу / білім | учёба / образование |
| machine learning | машиналық оқыту | машинное обучение |
| AI | ЖИ (жасанды интеллект) | ИИ |
| e-signature (EDS) | ЭЦҚ | ЭЦП |
| tech track | техникалық бағыт | техническое направление |

## 2. Switching languages without getting lost

The language menu (ҚАЗ · РУС · ENG) is fixed at the top right of every page, also on phones (T09). The current language is marked with `aria-current` and a lime background. Each link has `hreflang` and `lang` attributes and a full language name as tooltip. Switching keeps the page and the section (T08).

## 3. Encoding and characters

All pages declare `<meta charset="utf-8">` and the server sends `AddDefaultCharset UTF-8`. Kazakh letters Ә Ғ Қ Ң Ө Ұ Ү Һ І are covered by the self-hosted fallback fonts (T06); after deployment D-03 checks that they render and that the Onest font is loaded from the server.

## 4. Translation review

Automated translation helped with the first drafts. Untranslated or misleading text counts as an incomplete requirement, so Amina reads every line (manual test M-03) and changes `content/kk.json` and `content/ru.json` where needed. Names of brands, events and technologies stay in Latin letters on purpose.

## 5. Accessibility

- axe-core finds 0 serious or critical WCAG 2.1 A/AA violations on all 11 pages at desktop and phone width (T12). The first run found 158 contrast problems, fixed with a darker accessible pink `#C2187A` (D-04).
- Keyboard: skip link first, visible focus outline, diary cover is a button with `aria-expanded`, filters and player use `aria-pressed`, film strip is focusable (T14, D-05).
- Screen readers: alt text for every meaningful photo in all three languages; decorative images have `alt=""` or `aria-hidden`; the split-flap board has a hidden plain-text copy; the camcorder caption is `aria-live`.
- Motion: `prefers-reduced-motion` turns off animations, opens the diary and stops autoplay (T15).
- Without JavaScript the content stays readable (T16).
