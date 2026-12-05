# Lighthouse scores

Lighthouse 13.7.0, local server (no CDN, no HTTP/2), built site from `dist/`.

| Page | Mode | Perf | A11y | Best pr. | SEO | LCP | TBT | CLS |
|---|---|---|---|---|---|---|---|---|
| en/index.html | mobile | 96 | 100 | 100 | 100 | 1.7 s | 190 ms | 0.004 |
| en/index.html | desktop | 100 | 100 | 100 | 100 | 0.4 s | 10 ms | 0.014 |
| kk/index.html | mobile | 94 | 100 | 100 | 100 | 1.7 s | 250 ms | 0 |
| kk/index.html | desktop | 100 | 100 | 100 | 100 | 0.5 s | 50 ms | 0.03 |
| ko/index.html | mobile | 86 | 100 | 100 | 100 | 1.7 s | 510 ms | 0 |
| ko/index.html | desktop | 100 | 100 | 100 | 100 | 0.4 s | 0 ms | 0.002 |
| ru/cv.html | mobile | 100 | 100 | 100 | 100 | 1.4 s | 0 ms | 0.017 |
| ru/cv.html | desktop | 100 | 100 | 100 | 100 | 0.3 s | 0 ms | 0 |

Variance: mobile Performance on a local machine moves by up to 10 points between runs, mostly through Total Blocking Time (simulated 4x CPU slowdown). Two extra runs of ko/index.html mobile on the same build gave 85 (TBT 530 ms) and 94 (TBT 230 ms). An attempt to start the diary library later (only near the diary) was rejected: before the library starts, the diary is a tall grid of pages, so the page would jump when it turns into a book (layout shift).

Baseline before the performance work (6 Dec 2026, same tool and settings): en/index.html mobile Performance 71 (Total Blocking Time 1730 ms, render-blocking stylesheets, full-size photos); accessibility, best practices and SEO were already 100. Changes: defect D-14, ADR 0009.

Full HTML reports are kept for the mobile runs (`*_mobile.report.html`); desktop reports are left out to keep the repository small.

Note: local scores are an upper bound. On InfinityFree the first visit also waits for the host's cookie check and a slower server, so run Lighthouse again on the live URL after deployment.
