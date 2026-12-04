"""Build the static site into dist/.

    python3 tools/build.py [--base-url https://example.free.nf]

Content lives in content/*.json, markup in src/templates, styles and scripts in src/css and src/js.
The build renders one page per language (kk, ru, en) for index, cv and privacy, plus the root
language chooser, the 404 page, robots.txt, sitemap.xml and .htaccess."""
import argparse, datetime, hashlib, json, pathlib, shutil, sys

from jinja2 import Environment, FileSystemLoader, StrictUndefined, select_autoescape
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC, CONTENT, DIST = ROOT / "src", ROOT / "content", ROOT / "dist"
PAGES = [("index", "index.html"), ("cv", "cv.html"), ("privacy", "privacy.html")]


def load(name):
    return json.loads((CONTENT / name).read_text(encoding="utf-8"))


def check_keys(ref, other, lang, path=""):
    """Every key and list length in en.json must exist in the other language files."""
    problems = []
    if isinstance(ref, dict):
        for k, v in ref.items():
            if k not in other:
                problems.append(f"{lang}: missing {path}{k}")
            else:
                problems += check_keys(v, other[k], lang, f"{path}{k}.")
    elif isinstance(ref, list):
        if not isinstance(other, list) or len(ref) != len(other):
            problems.append(f"{lang}: list length differs at {path[:-1]}")
        else:
            for i, (a, b) in enumerate(zip(ref, other)):
                problems += check_keys(a, b, lang, f"{path}{i}.")
    elif isinstance(other, str) and not other.strip() and str(ref).strip():
        problems.append(f"{lang}: empty string at {path[:-1]}")
    return problems


def js_json(obj):
    """JSON for a <script type="application/json"> block: '<' is escaped so '</script>' cannot appear."""
    return json.dumps(obj, ensure_ascii=False).replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base-url", default="", help="public HTTPS origin, used for canonical, hreflang and sitemap")
    args = ap.parse_args()
    base_url = args.base_url.rstrip("/")

    site = load("site.json")
    all_t = {l["code"]: load(f"{l['code']}.json") for l in site["langs"]}
    problems = []
    for code, t in all_t.items():
        if code != "en":
            problems += check_keys(all_t["en"], t, code)
    if problems:
        print("\n".join(problems))
        sys.exit("i18n check failed")

    if DIST.exists():
        shutil.rmtree(DIST)
    (DIST / "assets").mkdir(parents=True)
    shutil.copytree(SRC / "css", DIST / "assets" / "css")
    shutil.copytree(SRC / "js", DIST / "assets" / "js")
    shutil.copytree(SRC / "fonts", DIST / "assets" / "fonts")
    shutil.copytree(SRC / "media", DIST / "media")
    shutil.copy(SRC / "favicon.svg", DIST / "favicon.svg")

    dims = {}
    for p in (SRC / "media").glob("*.jpg"):
        with Image.open(p) as im:
            dims[p.stem] = im.size

    h = hashlib.sha1()
    for p in sorted((SRC / "css").glob("*")) + sorted((SRC / "js").glob("*")):
        h.update(p.read_bytes())
    v = h.hexdigest()[:8]

    env = Environment(loader=FileSystemLoader(SRC / "templates"), autoescape=select_autoescape(["html"]),
                      undefined=StrictUndefined, trim_blocks=False, lstrip_blocks=False)
    fmax = max(site["funnel"])
    import math
    fw = [round(max(18, math.log10(n) / math.log10(fmax) * 100), 1) for n in site["funnel"]]

    for lang in site["langs"]:
        t = all_t[lang["code"]]
        js_data = {
            "ui": t["ui"], "tapes": t["lore"]["tapes"], "contact": t["contact"],
            "tracks": t["work"]["tracks"], "email_user": site["email_user"], "email_domain": site["email_domain"],
        }
        out_dir = DIST / lang["code"]
        out_dir.mkdir()
        for page_id, page_file in PAGES:
            tpl = env.get_template(f"{page_id}.html")
            titles = {"index": (t["meta"]["index_title"], t["meta"]["index_desc"]),
                      "cv": (t["meta"]["cv_title"], t["meta"]["cv_desc"]),
                      "privacy": (t["meta"]["privacy_title"], t["meta"]["privacy_desc"])}
            html = tpl.render(t=t, site=site, lang=lang, page_id=page_id, page_file=page_file, root="../",
                              page_title=titles[page_id][0], page_desc=titles[page_id][1], base_url=base_url,
                              dims=dims, v=v, fw=fw,
                              i18n_json=js_json(js_data if page_id == "index" else {"email_user": site["email_user"], "email_domain": site["email_domain"]}),
                              css="site.css", js="site.js" if page_id == "index" else "page.js")
            (out_dir / page_file).write_text(html, encoding="utf-8")

    (DIST / "index.html").write_text(env.get_template("root.html").render(site=site, all_t=all_t, base_url=base_url, dims=dims, v=v), encoding="utf-8")
    (DIST / "404.html").write_text(env.get_template("notfound.html").render(site=site, all_t=all_t, v=v), encoding="utf-8")
    shutil.copy(SRC / "htaccess.txt", DIST / ".htaccess")

    robots = "User-agent: *\nAllow: /\n"
    if base_url:
        robots += f"Sitemap: {base_url}/sitemap.xml\n"
        today = datetime.date.today().isoformat()
        urls = [f"{base_url}/"] + [f"{base_url}/{l['code']}/{f}" for l in site["langs"] for _, f in PAGES]
        sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
        sm += [f"  <url><loc>{u}</loc><lastmod>{today}</lastmod></url>" for u in urls]
        sm.append("</urlset>")
        (DIST / "sitemap.xml").write_text("\n".join(sm) + "\n")
    (DIST / "robots.txt").write_text(robots)
    n = sum(1 for _ in DIST.rglob("*.html"))
    print(f"built {n} html pages into dist/ (assets v={v}, base_url={base_url or 'not set'})")


if __name__ == "__main__":
    main()
