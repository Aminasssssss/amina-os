"""Lighthouse audit of the built site (performance, accessibility, best practices, SEO).
Serves dist/ on localhost, audits the main pages with mobile and desktop settings and writes
docs/evidence/lighthouse/scores.md plus one HTML report per run.

    python3 tools/build.py && python3 tools/lighthouse.py
Needs `npm ci` (Lighthouse is a dev dependency) and a Chromium; CHROME_PATH can point to one."""
import functools, http.server, json, os, pathlib, subprocess, sys, threading

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIST, OUT = ROOT / "dist", ROOT / "docs" / "evidence" / "lighthouse"
PAGES = ["en/index.html", "kk/index.html", "ko/index.html", "ru/cv.html"]
CATS = ["performance", "accessibility", "best-practices", "seo"]


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def main():
    if not (DIST / "index.html").exists():
        sys.exit("build first: python3 tools/build.py")
    OUT.mkdir(parents=True, exist_ok=True)
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(DIST)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{srv.server_address[1]}/"
    rows = []
    for page in PAGES:
        for preset in ("mobile", "desktop"):
            name = page.replace("/", "_").replace(".html", "") + "_" + preset
            # ?anim=1: measure the real animated page, not the still test mode used by automated browsers
            cmd = ["npx", "lighthouse", base + page + "?anim=1", "--quiet", "--output=json", "--output=html",
                   f"--output-path={OUT / name}", "--only-categories=" + ",".join(CATS),
                   "--chrome-flags=--headless=new --no-sandbox"]
            if preset == "desktop":
                cmd.append("--preset=desktop")
            subprocess.run(cmd, check=True, cwd=ROOT, env=os.environ.copy())
            rep = json.loads((OUT / f"{name}.report.json").read_text())
            sc = {c: round(rep["categories"][c]["score"] * 100) for c in CATS}
            au = rep["audits"]
            rows.append((page, preset, sc, au["largest-contentful-paint"]["displayValue"],
                         au["total-blocking-time"]["displayValue"], au["cumulative-layout-shift"]["displayValue"]))
            (OUT / f"{name}.report.json").unlink()  # keep the readable HTML report only, and only for mobile
            if preset == "desktop":
                (OUT / f"{name}.report.html").unlink()
            print(page, preset, sc)
    srv.shutdown()
    lines = ["# Lighthouse scores", "", f"Lighthouse {rep['lighthouseVersion']}, local server (no CDN, no HTTP/2), built site from `dist/`.", "",
             "| Page | Mode | Perf | A11y | Best pr. | SEO | LCP | TBT | CLS |", "|---|---|---|---|---|---|---|---|---|"]
    for page, preset, sc, lcp, tbt, cls in rows:
        lines.append(f"| {page} | {preset} | {sc['performance']} | {sc['accessibility']} | {sc['best-practices']} | {sc['seo']} | {lcp} | {tbt} | {cls} |")
    (OUT / "scores.md").write_text("\n".join(lines) + "\n")
    print("written", OUT / "scores.md")


if __name__ == "__main__":
    main()
