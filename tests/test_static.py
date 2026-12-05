"""Static checks on content files and the built site (no browser needed).
Run: python3 tools/build.py && python3 -m unittest discover -s tests -v"""
import html.parser, json, os, pathlib, re, unittest, urllib.parse

from helpers import ALL_PAGES, CONTENT, DIST, LANGS, PAGES, ROOT, load, walk_strings

# Strings allowed to be identical to English in ru/kk: names, brands, tech terms, codes.
SAME_OK = re.compile(r"^(amina\.os|AMINA-CAM|github|linkedin|full-stack|MLOps|Hixwood|hixwood · studio|Windows Media Player|"
                     r"Higgsfield SOUL CAMP · IT GIRLS 2026|IT GIRLS<br>2026|soul camp|06 · soul camp|Enactus KBTU|Kariyer Kz|"
                     r"Travel Planner KZ|Astana Hub Battle|Pizza Pitch|Mastercard Data Quest 2026|Scholar's Cup|AI and Digital Bridge · AI Awards 2026|"
                     r"amina v0\.1 \(.*\)|ALA|OSR|2028|LINKER LOGISTICS|Enactus KBTU · Kariyer Kz|Hixwood\.?|F1 95\.83% · AUC 99\.37%|"
                     r"Qwen2\.5-VL|Ollama|TypeScript|Express|Playwright|PostgreSQL|API|CI/CD|Truckdriver\+ · Growth Engine|"
                     r"track 0\d · LINKER LOGISTICS|трек 0\d · LINKER LOGISTICS|✦|Digital Bridge AI|.*@.*|[\d\s:·%.,+-]+)$")


# Fields that are lists of technology names or in-page anchors, identical in every language by design.
SAME_OK_KEYS = {"education.portfolio.0.href", "cv.skills.2", "cv.skills.3"}


class _Collector(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs, self.imgs, self.blank_targets, self.scripts, self.meta = [], [], [], [], {}
        self.lang = None
        self.title = ""
        self._in_title = False
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.add(a["id"])
        if tag == "html":
            self.lang = a.get("lang")
        for k in ("href", "src", "poster"):
            if k in a and a[k]:
                self.refs.append((tag, k, a[k]))
        if tag == "img":
            self.imgs.append(a)
        if tag == "a" and a.get("target") == "_blank":
            self.blank_targets.append(a)
        if tag == "script":
            self.scripts.append(a)
        if tag == "meta":
            key = a.get("name") or a.get("property") or a.get("http-equiv") or ("charset" if "charset" in a else None)
            if key:
                self.meta[key] = a.get("content", a.get("charset"))
        if tag == "title":
            self._in_title = True

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data


def parse(rel):
    c = _Collector()
    c.feed((DIST / rel).read_text(encoding="utf-8"))
    return c


class T01_ContentCompleteness(unittest.TestCase):
    """AC-05.1: every English string exists in Kazakh and Russian, is not empty and is translated."""

    def test_same_keys_and_no_untranslated(self):
        en = dict(walk_strings(load("en")))
        for lang in ("kk", "ru"):
            other = dict(walk_strings(load(lang)))
            self.assertEqual(set(en), set(other), f"{lang}: key sets differ")
            untranslated = [k for k, v in en.items() if v and other[k] == v and not SAME_OK.match(v.strip()) and k not in SAME_OK_KEYS]
            self.assertEqual(untranslated, [], f"{lang}: identical to English: {untranslated[:10]}")


class T02_BuildOutput(unittest.TestCase):
    """AC-01.1: every main page exists in all four languages, plus root chooser, 404 and server config."""

    def test_pages_exist(self):
        for rel in ALL_PAGES + [".htaccess", "robots.txt", "favicon.svg"]:
            self.assertTrue((DIST / rel).exists(), rel)


class T03_LanguageMetadata(unittest.TestCase):
    """AC-05.2: lang attribute, UTF-8, translated title and description on every page."""

    def test_meta_per_language(self):
        for p in PAGES:
            titles = set()
            for lang in LANGS:
                c = parse(f"{lang}/{p}")
                self.assertEqual(c.lang, lang, f"{lang}/{p} lang")
                self.assertEqual(c.meta.get("charset", "").lower(), "utf-8")
                self.assertTrue(c.meta.get("description"), f"{lang}/{p} description")
                self.assertTrue(c.title.strip())
                titles.add(c.title.strip())
            self.assertEqual(len(titles), len(LANGS), f"{p}: titles must differ per language")

    def test_kazakh_letters_present(self):
        text = (DIST / "kk/index.html").read_text(encoding="utf-8")
        for ch in "әғқңөұүі":
            self.assertIn(ch, text)


class T04_LinksAndAssets(unittest.TestCase):
    """AC-06.4: no broken internal links or missing assets on any page."""

    def test_internal_refs_resolve(self):
        missing = []
        for rel in ALL_PAGES:
            c = parse(rel)
            base = (DIST / rel).parent
            for tag, attr, ref in c.refs:
                u = urllib.parse.urlparse(ref)
                if u.scheme in ("http", "https", "mailto") or ref.startswith("#"):
                    if ref.startswith("#") and len(ref) > 1 and ref[1:] not in c.ids:
                        missing.append(f"{rel}: anchor {ref}")
                    continue
                path = u.path
                target = (DIST / path.lstrip("/")) if path.startswith("/") else (base / path)
                if not target.exists():
                    missing.append(f"{rel}: {ref}")
                if u.fragment and target.suffix == ".html":
                    if u.fragment not in parse(str(target.relative_to(DIST))).ids:
                        missing.append(f"{rel}: anchor {ref}")
        self.assertEqual(missing, [])

    def test_css_urls_resolve(self):
        for css in (DIST / "assets/css").glob("*.css"):
            for ref in re.findall(r"url\(['\"]?(?!data:)([^)'\"]+)", css.read_text()):
                if ref.startswith(("%23", "#")):
                    continue  # filter references inside inline SVG data URIs
                self.assertTrue((css.parent / ref).resolve().exists(), f"{css.name}: {ref}")


class T05_SecurityStatic(unittest.TestCase):
    """AC-06.6 / NFR-04: CSP on every page, no third-party requests, safe new-tab links, no secrets."""

    def test_csp_and_no_external_resources(self):
        for rel in ALL_PAGES:
            c = parse(rel)
            self.assertIn("default-src 'self'", c.meta.get("Content-Security-Policy", ""), rel)
            for tag, attr, ref in c.refs:
                if tag != "a" and urllib.parse.urlparse(ref).scheme in ("http", "https"):
                    self.fail(f"{rel}: external resource {ref}")
            for s in c.scripts:
                self.assertTrue(s.get("src") or s.get("type") in ("application/json", "application/ld+json"), f"{rel}: inline executable script")

    def test_blank_targets_have_noopener(self):
        for rel in ALL_PAGES:
            for a in parse(rel).blank_targets:
                self.assertIn("noopener", a.get("rel", ""), f"{rel}: {a.get('href')}")

    def test_no_secrets_or_raw_template_text(self):
        bad = re.compile(r"(api[_-]?key|secret|password|token)\s*[:=]|\{\{|\{%|built-in method|undefined</", re.I)
        for f in list(DIST.rglob("*.html")) + list(DIST.rglob("*.js")) + list((ROOT / "content").glob("*.json")):
            self.assertIsNone(bad.search(f.read_text(encoding="utf-8")), str(f))

    def test_json_block_cannot_close_script(self):
        for lang in LANGS:
            text = (DIST / f"{lang}/index.html").read_text(encoding="utf-8")
            block = re.search(r'<script type="application/json" id="i18n">(.*?)</script>', text, re.S).group(1)
            self.assertNotIn("<", block)
            json.loads(block)

    def test_no_private_identifiers(self):
        """NFR-03: no student ID, phone number or GPA anywhere in the published files."""
        # generic patterns only: the real values must not be written into a public repository.
        # KBTU student IDs look like [student ID]; extra private words can be given in AMINA_PRIVATE_TERMS (comma-separated).
        extra = [re.escape(w.strip()) for w in os.environ.get("AMINA_PRIVATE_TERMS", "").split(",") if w.strip()]
        pat = re.compile("|".join([r"\b\d{2}[A-Z]\d{6}\b", r"\+7\s?\d{3}", r"\bGPA\b"] + extra))
        for f in DIST.rglob("*.html"):
            self.assertIsNone(pat.search(f.read_text(encoding="utf-8")), str(f))


    def test_no_private_identifiers_in_repository(self):
        """D-29/D-30: the student ID format (any letter case) must not appear in any tracked text file,
        because the repository is public. Lighthouse reports are skipped (long numeric data)."""
        import subprocess
        files = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True).stdout.split()
        pat = re.compile(r"\b\d{2}[a-z]\d{6}\b", re.I)
        extra = [w.strip() for w in os.environ.get("AMINA_PRIVATE_TERMS", "").split(",") if w.strip()]
        for f in files:
            if not f.endswith((".md", ".txt", ".json", ".py", ".js", ".css", ".html", ".yml", ".mmd", ".svg")) or "/lighthouse/" in f:
                continue
            text = (ROOT / f).read_text(encoding="utf-8", errors="ignore")
            self.assertIsNone(pat.search(text), f"{f}: looks like a student ID")
            for w in extra:
                self.assertNotIn(w, text, f"{f}: private term")


class T13_AltText(unittest.TestCase):
    """AC-05.4: every image has an alt attribute; meaningful photos have non-empty alt."""

    def test_alt_present(self):
        for rel in ALL_PAGES:
            for img in parse(rel).imgs:
                self.assertIn("alt", img, f"{rel}: {img.get('src')}")
        meaningful = [i for i in parse("kk/index.html").imgs if i.get("alt")]
        self.assertGreater(len(meaningful), 40)


class T21_ContentRules(unittest.TestCase):
    """Review finding M3: markup only in _html keys with allowed tags, no empty English strings,
    paired lists have equal length (same checks as tools/build.py)."""

    def test_build_checks(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("build", ROOT / "tools" / "build.py")
        build = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(build)
        site = json.loads((CONTENT / "site.json").read_text())
        for lang in LANGS:
            self.assertEqual(build.check_markup(load(lang), lang), [])
        self.assertEqual(build.check_lengths(site, load("en")), [])
        self.assertEqual(build.check_markup({"x": "<b>bold</b>"}, "t"), ["t: markup in non-_html key x", "t: tag <b> not allowed in x"])
        self.assertEqual(build.check_markup({"a_html": '<img src=x onerror="1">'}, "t")[0], "t: tag <img> not allowed in a_html")


if __name__ == "__main__":
    unittest.main()


class T24_Metadata(unittest.TestCase):
    """NFR-06 (findability): a valid web manifest with existing icons, and schema.org Person data
    on the home and CV pages in every language, without the e-mail address."""

    def test_manifest(self):
        m = json.loads((DIST / "manifest.webmanifest").read_text(encoding="utf-8"))
        for k in ("name", "short_name", "start_url", "icons", "theme_color"):
            self.assertIn(k, m)
        for icon in m["icons"]:
            self.assertTrue((DIST / icon["src"]).is_file(), icon["src"])
        self.assertTrue(any(i.get("purpose") == "maskable" for i in m["icons"]))

    def test_json_ld(self):
        for lang in LANGS:
            for page in ("index.html", "cv.html"):
                text = (DIST / lang / page).read_text(encoding="utf-8")
                block = re.search(r'<script type="application/ld\+json">(.*?)</script>', text, re.S)
                self.assertIsNotNone(block, f"{lang}/{page}")
                self.assertNotIn("<", block.group(1))
                data = json.loads(block.group(1))
                self.assertEqual(data["@type"], "Person")
                self.assertEqual(data["name"], "Amina Zhumatayeva")
                self.assertNotIn("email", data)
                self.assertEqual(data["jobTitle"], load(lang)["hero"]["role"])


class T28_RequiredContent(unittest.TestCase):
    """AC-06.2 and AC-07.2: every content item the TSIS slides ask for is on the built pages of every language,
    in its own findable section, and the privacy page explains how to ask for removal (text taken from the
    language files, so a missing translation or a removed section fails the test)."""

    SECTIONS = {
        "education": ("education", "kbtu_name"), "school": ("education", "school_name"),
        "current subjects": ("education", "now_title_html"), "completed subjects": ("education", "done_title_html"),
        "learning portfolio": ("education", "portfolio_title"),
    }

    def test_portfolio_sections(self):
        ids = ["top", "lore", "education", "work", "pitch", "projects", "shop", "plans", "mail", "letter"]
        for lang in LANGS:
            t = load(lang)
            text = (DIST / lang / "index.html").read_text(encoding="utf-8")
            for i in ids:
                self.assertIn(f'id="{i}"', text, f"{lang}: section #{i} missing")
            for name, (sec, key) in self.SECTIONS.items():
                value = re.sub(r"<[^>]+>", "", t[sec][key])
                self.assertIn(html.escape(value, quote=False).split("&")[0][:20], re.sub(r"<[^>]+>", "", text), f"{lang}: {name}")
            self.assertIn(t["shop"]["hobbies"], text, f"{lang}: hobbies")
            self.assertIn('class="hobbies"', text)

    def test_privacy_removal_and_contact(self):
        for lang in LANGS:
            t = load(lang)
            text = (DIST / lang / "privacy.html").read_text(encoding="utf-8")
            removal = t["privacy"]["sections"][-1]
            self.assertIn(html.escape(removal["h"], quote=False), text, f"{lang}: removal heading")
            self.assertIn('class="pv-mail', text, f"{lang}: the removal address is on the privacy page itself")
            for s in t["privacy"]["sections"]:
                self.assertIn(html.escape(s["h"], quote=False), text)
