"""Build the submission PDFs from docs/*.md:

    python3 tools/build_report.py            -> submission/01_Report.pdf, submission/03_AI_Evidence.pdf

Needs: pip install markdown playwright && python3 -m playwright install chromium"""
import base64, os, datetime, html, json, pathlib, re, subprocess

import markdown
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
OUT = ROOT / "submission"
META = json.loads((DOCS / "report_meta.json").read_text(encoding="utf-8"))
# the student ID is needed on the submission title pages but must not be in the public repository:
# it comes from the git-ignored docs/report_meta.local.json or the AMINA_STUDENT_ID environment variable
_local = DOCS / "report_meta.local.json"
if _local.exists():
    META.update(json.loads(_local.read_text(encoding="utf-8")))
META.setdefault("student_id", os.environ.get("AMINA_STUDENT_ID", "(student ID)"))

CSS = """
@page { size: A4; margin: 18mm 16mm 18mm 16mm; }
body { font-family: "Times New Roman", Times, serif; font-size: 11.5pt; line-height: 1.38; color: #111; }
h1 { font-size: 19pt; margin: 0 0 8pt; page-break-before: always; } h1.first { page-break-before: avoid; }
h2 { font-size: 14pt; margin: 16pt 0 6pt; page-break-after: avoid; } h3 { font-size: 12pt; page-break-after: avoid; }
p, li { text-align: left; } table { border-collapse: collapse; width: 100%; margin: 6pt 0 10pt; font-size: 9.6pt; }
tr { page-break-inside: avoid; } th, td { border: 1px solid #666; padding: 3pt 5pt; vertical-align: top; text-align: left; }
th { background: #eee; } td { overflow-wrap: break-word; } td.id { white-space: nowrap; overflow-wrap: normal; } code { font-family: "DejaVu Sans Mono", monospace; font-size: 8.8pt; }
pre { font-family: "DejaVu Sans Mono", monospace; font-size: 7.6pt; white-space: pre-wrap; word-break: break-word; border: 1px solid #aaa; padding: 6pt; background: #fafafa; }
img { max-width: 100%; max-height: 225mm; } figure { margin: 8pt 0 12pt; text-align: center; page-break-inside: avoid; } figcaption { font-size: 9.5pt; color: #333; }
td img { max-height: 160mm; }
.title { text-align: center; padding-top: 45mm; page-break-after: always; } .title p { text-align: center; } .title h1 { font-size: 24pt; page-break-before: avoid; } .title p { font-size: 13pt; margin: 4pt 0; }
.toc li { margin: 2pt 0; } .small { font-size: 9.5pt; color: #333; }
.gallery figure { display: inline-block; width: 48%; vertical-align: top; margin: 4pt 0.8%; } .gallery img { border: 1px solid #999; }
.q { border-left: 4px solid #C2187A; background: #fff5fa; padding: 6pt 8pt; margin: 6pt 0; white-space: pre-wrap; font-family: "DejaVu Sans", sans-serif; font-size: 9.2pt; }
.a { border-left: 4px solid #555; background: #f6f6f6; padding: 6pt 8pt; margin: 6pt 0; font-size: 9.6pt; }
"""


def embed_images(html_text, base):
    def rep(m):
        src = m.group(1)
        p = (base / src).resolve()
        if not p.exists():
            return m.group(0)
        data, mime = p.read_bytes(), ("image/png" if p.suffix == ".png" else "image/jpeg")
        if p.suffix == ".png" and len(data) > 300_000 and "diagrams" not in str(p) and "wireframes" not in str(p):
            import io
            from PIL import Image
            buf = io.BytesIO()
            Image.open(p).convert("RGB").save(buf, "JPEG", quality=78, optimize=True)
            data, mime = buf.getvalue(), "image/jpeg"
        return m.group(0).replace(src, f"data:{mime};base64,{base64.b64encode(data).decode()}")
    return re.sub(r'<img[^>]+src="([^"]+)"', rep, html_text)


def md(path):
    text = path.read_text(encoding="utf-8")
    # responses inside <div class="a"> contain Markdown (tables, code); md_in_html renders it,
    # so code like `<script>` is escaped instead of becoming a real tag that swallows the rest
    text = text.replace('<div class="a">', '<div class="a" markdown="1">')
    out = markdown.markdown(text, extensions=["tables", "fenced_code", "md_in_html"])
    out = re.sub(r"<script\b", "&lt;script", out)  # nothing in a document should ever run
    # short IDs in the first column (FR-01, D-12, AC-05.3, CR-04, E7) must not break over two lines
    out = re.sub(r"<tr>\s*<td>((?:[A-Z]{1,4}-?\d{1,3}(?:\.\d{1,2})?[a-z]?(?:\.\.[A-Z]{1,4}-?\d{1,3})?)|[A-Z]{1,4}\d{1,2})</td>", r'<tr>\n<td class="id">\1</td>', out)
    out = out.replace("<h1>", "<h1>", 1)
    return embed_images(out, path.parent)


def git(*args):
    try:
        return subprocess.check_output(["git", *args], cwd=ROOT, text=True, stderr=subprocess.DEVNULL).strip()
    except Exception:
        return ""


def pdf(doc, out):
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        pg.set_content(doc, wait_until="load")
        pg.pdf(path=str(out), format="A4", print_background=True, display_header_footer=True,
               header_template="<span></span>",
               footer_template="<div style='font-size:8pt;width:100%;text-align:center;color:#555'>Zhumatayeva Amina · TSIS #01 · <span class='pageNumber'></span> / <span class='totalPages'></span></div>",
               margin={"top": "16mm", "bottom": "18mm", "left": "16mm", "right": "16mm"})
        b.close()


def title(sub):
    m = META
    commit = git("rev-parse", "--short", "HEAD")
    return f"""<div class="title"><p>Kazakh-British Technical University · School of Information Technology and Engineering</p>
<h1 class="first">Software Engineering<br>TSIS #01: Vibe-Coded Personal Website</h1><p><b>{sub}</b></p><br>
<p>Student: {m['student']}</p><p>Student ID: {m['student_id']}</p><p>Class: {m['group']}</p>
<p>Public URL: {html.escape(m['url'] or 'to be added after deployment')}</p>
<p>Repository: {html.escape(m['repo'] or 'to be added after push')}</p>
<p>Final commit: {commit}</p><p>Vibe-coding platform: {m['platform']}</p>
<p>Date: {datetime.date.today().strftime('%d %B %Y')}</p></div>"""


def report():
    parts = [("01_requirements.md", "1. Requirements baseline and Agile plan"), ("02_content_privacy_ethics.md", "2. Content, privacy and ethical review"),
             ("03_design.md", "3. Software design and UML"), ("04_implementation.md", "4. Vibe-coded implementation"),
             ("05_multilingual_accessibility.md", "5. Multilingual and accessible experience"), ("06_testing.md", "6. Testing, security and quality improvement"),
             ("defects.md", "6a. Defect log"), ("07_ai_workflow.md", "7. Repository, AI workflow and agentic code review"),
             ("08_deployment.md", "8. Deployment, launch evidence and reflection")]
    toc = "<h1 class='first'>Contents</h1><ul class='toc' style='list-style:none;padding-left:0'>" + "".join(f"<li>{t}</li>" for _, t in parts) + \
          "<li>Appendix A. Screenshots of the built site</li><li>Appendix B. Automated test log</li><li>Appendix C. Deployed site checks</li>" + \
          "<li>Appendix D. Lighthouse scores</li><li>Appendix E. Architecture Decision Records</li></ul>"
    body = [title("Report: requirements, ethics, design, tests, review, launch"), toc]
    for f, t in parts:
        p = DOCS / f
        if p.exists():
            h = md(p)
            h = re.sub(r"<h1>.*?</h1>", f"<h1>{t}</h1>", h, count=1)
            body.append(h)
    shots = sorted((DOCS / "evidence" / "screens").glob("*.png"))
    gal = "".join(f'<figure><img src="{s.relative_to(DOCS)}"><figcaption>{s.stem.replace("_", " ")}</figcaption></figure>' for s in shots)
    body.append(embed_images(f"<h1>Appendix A. Screenshots of the built site</h1><div class='gallery'>{gal}</div>", DOCS))
    log = (DOCS / "evidence" / "test_run.txt")
    body.append("<h1>Appendix B. Automated test log</h1><pre>" + html.escape(log.read_text() if log.exists() else "not run") + "</pre>")
    dep = DOCS / "evidence" / "deployed_check.md"
    dep_html = md(dep) if dep.exists() else "<p>Run <code>python3 tests/deployed_check.py https://...</code> after deployment.</p>"
    dep_html = re.sub(r"<h1>.*?</h1>", "", dep_html, count=1)
    dshots = sorted((DOCS / "evidence" / "deployed").glob("*.png")) if (DOCS / "evidence" / "deployed").exists() else []
    dgal = "".join(f'<figure><img src="{s.relative_to(DOCS)}"><figcaption>deployed {s.stem}</figcaption></figure>' for s in dshots)
    body.append(embed_images(f"<h1>Appendix C. Deployed site checks</h1>{dep_html}<div class='gallery'>{dgal}</div>", DOCS))
    lh = DOCS / "evidence" / "lighthouse" / "scores.md"
    if lh.exists():
        body.append(re.sub(r"<h1>.*?</h1>", "<h1>Appendix D. Lighthouse scores</h1>", md(lh), count=1))
    adrs = sorted((DOCS / "adr").glob("0*.md"))
    if adrs:
        body.append("<h1>Appendix E. Architecture Decision Records</h1>" + "".join(re.sub(r"<h1>(.*?)</h1>", r"<h2>\1</h2>", md(a), count=1) for a in adrs))
    doc = f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{''.join(body)}</body></html>"
    OUT.mkdir(exist_ok=True)
    pdf(doc, OUT / "01_Report.pdf")


def evidence():
    p = DOCS / "ai_evidence.md"
    doc = f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{title('AI evidence: exact prompts, responses (exact, or labelled where summarised) and evaluation')}{md(p)}</body></html>"
    pdf(doc, OUT / "03_AI_Evidence.pdf")


def demo():
    m = META
    lines = [
        f"Software Engineering - TSIS #01 - {META['student']} ({META['student_id']})",
        "",
        f"Public HTTPS URL: {m['url'] or '(not deployed yet)'}",
        f"Repository: {m['repo'] or '(not pushed yet)'}",
        f"Final commit: {git('rev-parse', 'HEAD')}",
        f"Release tag: {git('describe', '--tags', '--abbrev=0') or 'v1.0.0 (to be created)'}",
        f"Vibe-coding platform: {m['platform']}",
        "",
        "Test credentials: none. The site has no login.",
        "",
        "Pages: / (language chooser), /kk/, /ru/, /en/, /ko/ (portfolio; Korean is the extra language), /<lang>/cv.html (recruiter view), /<lang>/privacy.html, any unknown URL shows the 404 page.",
        "",
        "Known limitations:",
        "- Hosted on a free InfinityFree subdomain: can be slow at peak times; non-browser clients get a JavaScript cookie check.",
        "- Security headers in .htaccess depend on the host; the Content Security Policy is also set in a meta tag on every page.",
        "- HSTS is not enabled: the free subdomain uses the host's system-wide certificate, which the site owner cannot manage (see report sections 7 and 8).",
        "- The contact form prepares an email in the visitor's mail app; it does not send from the server.",
        "- Faces of other people in 16 photos are blurred until they give permission.",
        "- Automated tests run in Chromium; Safari and phone checks are manual (report section 6).",
    ]
    (OUT / "04_Demo.txt").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    report()
    evidence()
    demo()
    print("built", OUT / "01_Report.pdf", OUT / "03_AI_Evidence.pdf")
