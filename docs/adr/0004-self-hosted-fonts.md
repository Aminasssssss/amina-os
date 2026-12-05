# 0004. Self-hosted OFL fonts

Date: 2026-12-04 · Status: Accepted

## Context
The design uses several display fonts. Google Fonts would share every visitor's IP address with Google (a GDPR problem in the EU, where Amina plans to study) and adds a third-party request that the CSP would have to allow. Some fonts in the original prototype had no Kazakh letters (Ә, Ғ, Қ, Ң, Ө, Ұ, Ү, Һ, І).

## Decision
Download fonts from Fontsource (npm, SIL Open Font License) with `tools/vendor_fonts.py`, keep only the needed subsets, and serve them from `/assets/fonts/`. Every font stack has a fallback with full Kazakh coverage; test T06 checks the glyphs with fontTools.

## Consequences
- Plus: no third-party requests, `font-src 'self'` in the CSP, Kazakh text never falls back to a random font.
- Minus: font files are in the repository (about 1.3 MB); updating a font means running the script again.
