"""Build the static site into dist/.

    python3 tools/build.py [--base-url https://example.free.nf]

Content lives in content/*.json, markup in src/templates, styles and scripts in src/css and src/js.
The build renders one page per language (kk, ru, en) for index, cv and privacy, plus the root
language chooser, the 404 page, robots.txt, sitemap.xml and .htaccess."""
import argparse, datetime, hashlib, json, math, pathlib, shutil, sys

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


def walk(obj, path=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from walk(v, f"{path}{k}.")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from walk(v, f"{path}{i}.")
    else:
        yield path[:-1], obj


ALLOWED_TAGS = {"em", "br", "span", "small"}


def check_markup(t, lang):
    """Only keys ending in _html may contain markup, and only <em>, <br>, <span class>, <small>."""
    import re
    problems = []
    for k, v in walk(t):
        if not isinstance(v, str):
            continue
        tags = re.findall(r"<\s*/?\s*([a-zA-Z0-9]+)([^>]*)>", v)
        is_html = any(part.endswith("_html") for part in k.split("."))
        if tags and not is_html:
            problems.append(f"{lang}: markup in non-_html key {k}")
        for name, attrs in tags:
            if name.lower() not in ALLOWED_TAGS:
                problems.append(f"{lang}: tag <{name}> not allowed in {k}")
            if attrs.strip() and not re.fullmatch(r'\s*class="[\w -]+"\s*', attrs):
                problems.append(f"{lang}: attribute not allowed in {k}: {attrs.strip()}")
    return list(dict.fromkeys(problems))


def check_lengths(site, en):
    """Lists in site.json are paired with lists in the language files by index."""
    pairs = [("polaroids", en["hero"]["polaroids"]), ("tapes", en["lore"]["tapes"]), ("frames", en["roll"]["frames"]),
             ("folders", en["projects"]["folders"]), ("subjects_now", en["education"]["now"]), ("stack", en["shop"]["descs"]),
             ("needs", en["sims"]["needs"]), ("funnel", en["soul"]["funnel"]), ("ticket_colors", en["pitch"]["tickets"])]
    return [f"length of site.{name} ({len(site[name])}) != content ({len(lst)})" for name, lst in pairs if len(site[name]) != len(lst)]


WIDTHS = (480, 960, 1400)
THUMB = 112
CACHE = ROOT / ".cache" / "media"


def make_variants(src_dir, out_dir):
    """WebP copies of every photo at 480, 960 and 1400 px wide (only sizes smaller than the original),
    plus a 112 px thumbnail. Results are cached in .cache/media so rebuilds stay fast."""
    CACHE.mkdir(parents=True, exist_ok=True)
    out = {}
    for p in sorted(src_dir.glob("*.jpg")):
        with Image.open(p) as im:
            w0 = im.size[0]
            ws = [w for w in WIDTHS if w < w0] + [w0]
            out[p.stem] = []
            for w in ws + [THUMB]:
                name = f"{p.stem}-{w}.webp"
                cached = CACHE / name
                if not cached.exists() or cached.stat().st_mtime < p.stat().st_mtime:
                    h = round(im.size[1] * w / w0)
                    im.convert("RGB").resize((w, h), Image.LANCZOS).save(cached, "WEBP", quality=78, method=6)
                shutil.copy(cached, out_dir / name)
                if w != THUMB:
                    out[p.stem].append(w)
    return out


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
    problems = [f"en: empty string at {k}" for k, v in walk(all_t["en"]) if isinstance(v, str) and not v.strip() and not k.endswith("href")]
    for code, t in all_t.items():
        if code != "en":
            problems += check_keys(all_t["en"], t, code)
        problems += check_markup(t, code)
    problems += check_lengths(site, all_t["en"])
    if problems:
        print("\n".join(problems))
        sys.exit("i18n check failed")

    if DIST.exists():
        shutil.rmtree(DIST)
    (DIST / "assets").mkdir(parents=True)
    (DIST / "assets" / "css").mkdir()
    # one stylesheet request: @font-face rules first, then the site styles
    (DIST / "assets" / "css" / "site.css").write_text((SRC / "css" / "fonts.css").read_text() + "\n" + (SRC / "css" / "site.css").read_text())
    shutil.copytree(SRC / "js", DIST / "assets" / "js")
    shutil.copytree(SRC / "fonts", DIST / "assets" / "fonts")
    shutil.copytree(SRC / "media", DIST / "media")
    variants = make_variants(SRC / "media", DIST / "media")
    shutil.copy(SRC / "favicon.svg", DIST / "favicon.svg")
    shutil.copytree(SRC / "icons", DIST / "icons")
    en = all_t["en"]
    manifest = {"name": f"{site['author']} · amina.os", "short_name": "amina.os", "description": en["meta"]["index_desc"],
                "start_url": "./", "scope": "./", "display": "standalone", "background_color": "#1A0710", "theme_color": "#1A0710",
                "icons": [{"src": "icons/icon-192.png", "sizes": "192x192", "type": "image/png"},
                          {"src": "icons/icon-512.png", "sizes": "512x512", "type": "image/png"},
                          {"src": "icons/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
                          {"src": "favicon.svg", "sizes": "any", "type": "image/svg+xml"}]}
    (DIST / "manifest.webmanifest").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    dims = {}
    for p in (SRC / "media").glob("*.jpg"):
        with Image.open(p) as im:
            dims[p.stem] = im.size

    h = hashlib.sha1()
    for p in sorted(x for x in list((SRC / "css").rglob("*")) + list((SRC / "js").rglob("*")) if x.is_file()):
        h.update(p.read_bytes())
    v = h.hexdigest()[:8]

    env = Environment(loader=FileSystemLoader(SRC / "templates"), autoescape=select_autoescape(["html"]),
                      undefined=StrictUndefined, trim_blocks=False, lstrip_blocks=False)
    fmax = max(site["funnel"])
    fw = [round(max(18, math.log10(n) / math.log10(fmax) * 100), 1) for n in site["funnel"]]

    for lang in site["langs"]:
        t = all_t[lang["code"]]
        ui_keys = ["copied", "selected", "toast_sleep", "time_up", "play_demo", "pause", "playing", "open_diary", "close_diary", "cam_pause", "cam_play"]
        contact_keys = ["err_required", "err_email", "err_short", "err_long", "subject_prefix"]
        js_data = {
            "ui": {k: t["ui"][k] for k in ui_keys}, "tapes": [{"alt": x["alt"], "cap": x["cap"]} for x in t["lore"]["tapes"]],
            "contact": {k: t["contact"][k] for k in contact_keys},
            "diary": {"count": t["diary"]["count"]},
            "tracks": [{"k": x["k"], "h": x["h"], "p": x["p"], "tags": x["tags"]} for x in t["work"]["tracks"]], "email_user": site["email_user"], "email_domain": site["email_domain"],
        }
        # schema.org Person, so search engines can show a clear profile card (only public facts already on the page; no e-mail, it stays hidden from scrapers)
        person = {"@context": "https://schema.org", "@type": "Person", "name": site["author"], "jobTitle": t["hero"]["role"],
                  "alumniOf": {"@type": "CollegeOrUniversity", "name": t["education"]["kbtu_name"]},
                  "address": {"@type": "PostalAddress", "addressLocality": "Almaty", "addressCountry": "KZ"},
                  "knowsLanguage": [l["code"] for l in site["langs"]],
                  "sameAs": [site["links"]["github"], site["links"]["linkedin"]]}
        if base_url:
            person["url"] = f"{base_url}/{lang['code']}/"
        ld_json = js_json(person)
        out_dir = DIST / lang["code"]
        out_dir.mkdir()
        for page_id, page_file in PAGES:
            tpl = env.get_template(f"{page_id}.html")
            titles = {"index": (t["meta"]["index_title"], t["meta"]["index_desc"]),
                      "cv": (t["meta"]["cv_title"], t["meta"]["cv_desc"]),
                      "privacy": (t["meta"]["privacy_title"], t["meta"]["privacy_desc"])}
            html = tpl.render(t=t, site=site, lang=lang, page_id=page_id, page_file=page_file, root="../",
                              page_title=titles[page_id][0], page_desc=titles[page_id][1], base_url=base_url,
                              dims=dims, v=v, fw=fw, variants=variants, ld_json=ld_json,
                              i18n_json=js_json(js_data if page_id == "index" else {"email_user": site["email_user"], "email_domain": site["email_domain"]}),
                              css="site.css", js="site.js" if page_id == "index" else "page.js")
            (out_dir / page_file).write_text(html, encoding="utf-8")

    (DIST / "index.html").write_text(env.get_template("root.html").render(site=site, all_t=all_t, base_url=base_url, dims=dims, v=v, variants=variants), encoding="utf-8")
    (DIST / "404.html").write_text(env.get_template("notfound.html").render(site=site, all_t=all_t, v=v), encoding="utf-8")
    (DIST / ".htaccess").write_text((SRC / "htaccess.txt").read_text().replace("{{ csp }}", site["csp"]))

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
