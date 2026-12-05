"""Launch checks on the deployed website (T8). Uses a real browser because InfinityFree answers
plain HTTP clients with a JavaScript cookie check.

    pip3 install playwright && python3 -m playwright install chromium
    python3 tests/deployed_check.py https://YOURNAME.free.nf

Writes docs/evidence/deployed_check.md and screenshots in docs/evidence/deployed/."""
import datetime, pathlib, re, sys
from urllib.parse import urljoin, urlparse

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = ["/", "/kk/index.html", "/ru/index.html", "/en/index.html", "/ko/index.html", "/kk/cv.html", "/ru/cv.html", "/en/cv.html", "/ko/cv.html", "/ko/privacy.html",
         "/kk/privacy.html", "/ru/privacy.html", "/en/privacy.html"]


def main(base):
    base = base.rstrip("/")
    host = urlparse(base).netloc
    out_dir = ROOT / "docs" / "evidence" / "deployed"
    out_dir.mkdir(parents=True, exist_ok=True)
    rows, ok_all = [], True

    def rec(check, ok, detail):
        nonlocal ok_all
        ok_all &= ok
        rows.append((check, "PASS" if ok else "FAIL", detail))
        print(("PASS " if ok else "FAIL ") + check + ": " + detail)

    with sync_playwright() as pw:
        b = pw.chromium.launch()
        ctx = b.new_context(viewport={"width": 1280, "height": 860})
        p = ctx.new_page()
        p.goto(base + "/?choose", wait_until="networkidle")  # pass the host's cookie check once

        # L-01 HTTP goes to HTTPS
        r = p.goto("http://" + host + "/?choose", wait_until="networkidle")
        rec("L-01 HTTP redirects to HTTPS", p.url.startswith("https://"), p.url)

        # L-02/L-03 pages load over HTTPS with the right language
        assets = set()
        for path in PAGES:
            r = p.goto(base + path, wait_until="networkidle")
            if path == "/":
                p.goto(base + "/?choose", wait_until="networkidle")
            status = r.status if r else 0
            lang = p.evaluate("document.documentElement.lang")
            expect = path.split("/")[1] if path != "/" else "en"
            rec(f"L-02 {path}", status == 200 and p.url.startswith("https://") and lang == expect, f"status {status}, lang {lang}")
            for u in p.evaluate("[...document.querySelectorAll('img[src],link[href],script[src],video[src],video[poster]')].map(e => e.src || e.href || e.poster)"):
                if urlparse(u).netloc == host:
                    assets.add(u.split("#")[0])
        p.goto(base + "/kk/index.html", wait_until="networkidle")
        text = p.inner_text("body")
        rec("L-03 Kazakh letters render on the deployed page", all(c in text for c in "әғқңөұүі"), "ә ғ қ ң ө ұ ү і found")
        fonts = p.evaluate("[...document.fonts].filter(f => f.status === 'loaded').map(f => f.family)")
        rec("L-03b Kazakh fallback font loaded", any("Onest" in f for f in fonts), ", ".join(sorted(set(fonts))))

        # L-04 every asset answers 200
        bad = []
        for u in sorted(assets):
            resp = ctx.request.get(u)
            if resp.status != 200:
                bad.append(f"{resp.status} {u}")
        rec("L-04 assets (images, CSS, JS, fonts, video)", not bad, f"{len(assets)} checked" + ("; " + "; ".join(bad[:5]) if bad else ""))

        # L-05 404 page
        r = p.goto(base + "/no-such-page-" + datetime.date.today().isoformat(), wait_until="networkidle")
        n = p.locator(".nf-lang").count()
        rec("L-05 unknown URL shows the four-language 404 page", (r.status == 404) and n == 4, f"status {r.status}, language blocks {n}")

        # L-06 headers
        r = p.goto(base + "/en/index.html", wait_until="networkidle")
        h = {k.lower(): v for k, v in r.headers.items()}
        csp_meta = p.evaluate("!!document.querySelector('meta[http-equiv=\"Content-Security-Policy\"]')")
        rec("L-06 CSP active (header or meta)", "content-security-policy" in h or csp_meta, "header" if "content-security-policy" in h else "meta tag")
        for name in ("x-content-type-options", "referrer-policy", "x-frame-options"):
            rows.append((f"L-06 header {name}", "INFO", h.get(name, "not sent by host")))

        # L-07 no third-party requests
        third = []
        p2 = ctx.new_page()
        p2.on("request", lambda req: third.append(req.url) if urlparse(req.url).netloc not in (host, "") and not req.url.startswith(("data:", "blob:")) else None)
        p2.goto(base + "/ru/index.html", wait_until="networkidle")
        p2.evaluate("window.scrollTo(0, document.body.scrollHeight)")
        p2.wait_for_timeout(1500)
        third = [u for u in third if not re.search(r"infinityfree|free\.nf|aes\.js", u)]
        rec("L-07 no third-party requests", not third, ", ".join(third[:5]) or "none")

        # L-08 mobile layout and screenshots
        for lang in ("kk", "ru", "en", "ko"):
            for w, h_ in ((1280, 860), (390, 844)):
                c2 = b.new_context(viewport={"width": w, "height": h_}, device_scale_factor=1)
                q = c2.new_page()
                q.goto(base + "/?choose", wait_until="networkidle")
                q.goto(f"{base}/{lang}/index.html", wait_until="networkidle")
                sw = q.evaluate("document.documentElement.scrollWidth")
                rec(f"L-08 {lang} at {w}px no horizontal scroll", sw <= w, f"scrollWidth {sw}")
                q.screenshot(path=str(out_dir / f"{lang}_{w}.png"))
                c2.close()
        b.close()

    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    md = [f"# Deployed site checks", "", f"URL: {base}  ", f"Run: {now} (local time of the machine that ran the script)", "",
          "| Check | Result | Detail |", "|---|---|---|"] + [f"| {a} | {b_} | {c} |" for a, b_, c in rows]
    (ROOT / "docs" / "evidence" / "deployed_check.md").write_text("\n".join(md) + "\n")
    print("ALL PASS" if ok_all else "SOME CHECKS FAILED")
    sys.exit(0 if ok_all else 1)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
