# Deployed site checks

URL: https://aminas.freedev.app  
Run: 2026-12-06 18:05 (local time of the machine that ran the script)

| Check | Result | Detail |
|---|---|---|
| L-01 HTTP redirects to HTTPS | PASS | https://aminas.freedev.app/?choose |
| L-02 / | PASS | status 200, lang en |
| L-02 /kk/index.html | PASS | status 200, lang kk |
| L-02 /ru/index.html | PASS | status 200, lang ru |
| L-02 /en/index.html | PASS | status 200, lang en |
| L-02 /ko/index.html | PASS | status 200, lang ko |
| L-02 /kk/cv.html | PASS | status 200, lang kk |
| L-02 /ru/cv.html | PASS | status 200, lang ru |
| L-02 /en/cv.html | PASS | status 200, lang en |
| L-02 /ko/cv.html | PASS | status 200, lang ko |
| L-02 /ko/privacy.html | PASS | status 200, lang ko |
| L-02 /kk/privacy.html | PASS | status 200, lang kk |
| L-02 /ru/privacy.html | PASS | status 200, lang ru |
| L-02 /en/privacy.html | PASS | status 200, lang en |
| L-03 Kazakh letters render on the deployed page | PASS | ә ғ қ ң ө ұ ү і found |
| L-03b Kazakh fallback font loaded | PASS | Archivo, Caveat, Cormorant, Courier Prime, IBM Plex Mono, Instrument Serif, Jacquard 12, Onest, Permanent Marker, Tiny5, VT323 |
| L-04 assets (images, CSS, JS, fonts, video) | PASS | 72 checked |
| L-05 unknown URL shows the four-language 404 page | PASS | status 404, language blocks 4 |
| L-06 CSP active (header or meta) | PASS | header |
| L-06 header x-content-type-options | INFO | nosniff |
| L-06 header referrer-policy | INFO | strict-origin-when-cross-origin |
| L-06 header x-frame-options | INFO | DENY |
| L-07 no third-party requests | PASS | none |
| L-08 kk at 1280px no horizontal scroll | PASS | scrollWidth 1280 |
| L-08 kk at 390px no horizontal scroll | PASS | scrollWidth 390 |
| L-08 ru at 1280px no horizontal scroll | PASS | scrollWidth 1280 |
| L-08 ru at 390px no horizontal scroll | PASS | scrollWidth 390 |
| L-08 en at 1280px no horizontal scroll | PASS | scrollWidth 1280 |
| L-08 en at 390px no horizontal scroll | PASS | scrollWidth 390 |
| L-08 ko at 1280px no horizontal scroll | PASS | scrollWidth 1280 |
| L-08 ko at 390px no horizontal scroll | PASS | scrollWidth 390 |
