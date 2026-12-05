"""Browser tests with Playwright (Chromium) against dist/ served on localhost.
Each test class name starts with its test ID from docs/06_testing.md."""
import json, re, unittest
from urllib.parse import unquote

from playwright.sync_api import sync_playwright

from helpers import ALL_PAGES, LANGS, PAGES, ROOT, Server, load

AXE = (ROOT / "node_modules" / "axe-core" / "axe.min.js").read_text()


def setUpModule():
    global SRV, PW, BROWSER
    SRV = Server().__enter__()
    PW = sync_playwright().start()
    BROWSER = PW.chromium.launch()


def tearDownModule():
    BROWSER.close()
    PW.stop()
    SRV.__exit__()


def settle(p, rounds=40):
    """Wait until smooth scrolling has stopped (polling; the CSP blocks wait_for_function).
    Needs three equal readings in a row: on a busy machine one equal pair can come too early (D-26)."""
    last, same = None, 0
    for _ in range(rounds):
        y = p.evaluate("scrollY")
        same = same + 1 if y == last else 0
        if same >= 2:
            return
        last = y
        p.wait_for_timeout(150)


def intro_done(p, rounds=60):
    """Wait until the diary intro (lift, open, riffle) has finished (polling; the CSP blocks wait_for_function)."""
    for _ in range(rounds):
        if p.evaluate("document.getElementById('book').dataset.intro") == "done":
            return True
        p.wait_for_timeout(150)
    return False


def page(width=1280, height=860, **kw):
    ctx = BROWSER.new_context(viewport={"width": width, "height": height}, **kw)
    return ctx, ctx.new_page()


class T07_Navigation(unittest.TestCase):
    """AC-01.2: every section link in the menu leads to an existing section and scrolls to it."""

    def test_nav_links(self):
        ctx, p = page()
        p.goto(SRV.url + "/en/index.html")
        hrefs = p.eval_on_selector_all(".nav a", "els => els.map(e => e.getAttribute('href'))")
        self.assertGreaterEqual(len(hrefs), 10)
        for h in hrefs:
            if h.startswith("#"):
                self.assertEqual(p.locator(h).count(), 1, h)
        p.click(".nav a[href='#projects']")
        top = 9999
        for _ in range(40):  # smooth scroll; poll instead of wait_for_function, which the CSP (no eval) blocks
            p.wait_for_timeout(200)
            top = p.evaluate("document.getElementById('projects').getBoundingClientRect().top")
            if abs(top) < 120:
                break
        self.assertLess(abs(top), 120)
        self.assertTrue(p.url.endswith("#projects"))
        ctx.close()

    def test_cv_and_back(self):
        ctx, p = page()
        p.goto(SRV.url + "/kk/index.html")
        p.click(".nav a.nav-cv")
        p.wait_for_url("**/kk/cv.html")
        p.click(".cv-back")
        p.wait_for_url("**/kk/index.html")
        ctx.close()


class T08_LanguageSwitching(unittest.TestCase):
    """AC-05.3: the visitor can switch language on every page, stays on the same page and section,
    and the choice is remembered by the root page."""

    def test_switch_on_every_page(self):
        ctx, p = page()
        for lang in LANGS:
            for pg in PAGES:
                p.goto(f"{SRV.url}/{lang}/{pg}")
                links = p.eval_on_selector_all(".langs a", "els => els.map(e => [e.dataset.lang, e.getAttribute('href'), e.getAttribute('aria-current')])")
                self.assertEqual([l[0] for l in links], LANGS, f"{lang}/{pg}")
                self.assertEqual([l[0] for l in links if l[2]], [lang])
                for code, href, _ in links:
                    self.assertEqual(href, f"../{code}/{pg}")
        ctx.close()

    def test_keeps_section_and_remembers(self):
        ctx, p = page()
        p.goto(SRV.url + "/en/index.html#projects")
        settle(p)
        p.click(".langs a[data-lang='ru']")
        p.wait_for_url(re.compile(r".*/ru/index\.html#projects$"))
        self.assertEqual(p.evaluate("document.documentElement.lang"), "ru")
        self.assertEqual(p.evaluate("localStorage.getItem('lang')"), "ru")
        p.goto(SRV.url + "/index.html")
        p.wait_for_url("**/ru/index.html")
        p.goto(SRV.url + "/index.html?choose")
        self.assertEqual(p.locator(".root-langs a").count(), len(LANGS))
        ctx.close()


    def test_section_kept_after_scrolling(self):
        """Review finding R1: the section on screen is kept even when the URL has no hash."""
        ctx, p = page()
        p.goto(SRV.url + "/en/index.html")
        p.evaluate("document.getElementById('plans').scrollIntoView()")
        settle(p)
        p.click(".langs a[data-lang='kk']")
        p.wait_for_url(re.compile(r".*/kk/index\.html#plans$"))
        ctx.close()


class T09_Responsive(unittest.TestCase):
    """AC-04.1: no horizontal page scroll on phone, tablet and desktop widths for all pages."""

    def test_no_horizontal_scroll(self):
        for w in (360, 768, 1280):
            ctx, p = page(width=w, height=800)
            for rel in ALL_PAGES:
                p.goto(f"{SRV.url}/{rel}")
                sw = p.evaluate("document.documentElement.scrollWidth")
                self.assertLessEqual(sw, w, f"{rel} at {w}px: scrollWidth {sw}")
            ctx.close()

    def test_language_menu_visible_on_phone(self):
        ctx, p = page(width=360, height=740)
        for lang in LANGS:
            p.goto(f"{SRV.url}/{lang}/index.html")
            box = p.locator(".langs").bounding_box()
            self.assertTrue(box and box["x"] >= 0 and box["x"] + box["width"] <= 360, lang)
        ctx.close()


class T10_NoFailedRequests(unittest.TestCase):
    """AC-06.4: loading and scrolling each page gives no 4xx/5xx responses and no script errors."""

    def test_clean_load(self):
        for rel in ALL_PAGES:
            ctx, p = page()
            bad, errors = [], []
            p.on("response", lambda r: bad.append(f"{r.status} {r.url}") if r.status >= 400 else None)
            p.on("pageerror", lambda e: errors.append(str(e)))
            p.goto(f"{SRV.url}/{rel}", wait_until="networkidle")
            p.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            p.wait_for_timeout(400)
            self.assertEqual(bad, [], rel)
            self.assertEqual(errors, [], rel)
            ctx.close()


class T11_ContactForm(unittest.TestCase):
    """AC-03.1..3: the contact form validates input in the page language and prepares an email."""

    def test_validation_messages_in_each_language(self):
        ctx, p = page()
        for lang in LANGS:
            c = load(lang)["contact"]
            p.goto(f"{SRV.url}/{lang}/index.html#mail")
            p.click("#letter button[type=submit]")
            self.assertEqual(p.inner_text("#e-name"), c["err_required"])
            self.assertEqual(p.inner_text("#e-email"), c["err_required"])
            self.assertEqual(p.inner_text("#e-msg"), c["err_required"])
            self.assertTrue(p.is_visible("#errSum"))
            self.assertEqual(p.evaluate("document.activeElement.id"), "f-name")
            self.assertEqual(p.get_attribute("#f-name", "aria-invalid"), "true")
            p.fill("#f-name", "Test")
            p.fill("#f-email", "not-an-email")
            p.fill("#f-msg", "short")
            p.click("#letter button[type=submit]")
            self.assertEqual(p.inner_text("#e-email"), c["err_email"])
            self.assertEqual(p.inner_text("#e-msg"), c["err_short"])
            self.assertFalse(p.is_visible("#e-name"))
        ctx.close()

    def test_valid_submit_builds_mailto(self):
        ctx, p = page()
        p.goto(SRV.url + "/en/index.html#mail")
        p.fill("#f-name", "Aru")
        p.fill("#f-email", "aru@example.com")
        p.select_option("#f-topic", index=1)
        p.fill("#f-msg", "Hello Amina, we would like to talk about an internship.")
        p.click("#letter button[type=submit]")
        self.assertTrue(p.is_visible("#okBox"))
        href = unquote(p.get_attribute("#okMail", "href"))
        self.assertTrue(href.startswith("mailto:aminazhumataeva6@gmail.com?subject=From amina.os: Freelance project"), href)
        self.assertIn("aru@example.com", href)
        ctx.close()

    def test_validate_function_cases(self):
        ctx, p = page()
        p.goto(SRV.url + "/en/index.html")
        cases = [
            ({"name": "", "email": "", "message": ""}, ["name", "email", "message"]),
            ({"name": "A", "email": "a@b.co", "message": "1234567890"}, []),
            ({"name": "A", "email": "a@b", "message": "1234567890"}, ["email"]),
            ({"name": "A", "email": "a b@c.com", "message": "1234567890"}, ["email"]),
            ({"name": "A", "email": "a@b.co", "message": "x" * 1001}, ["message"]),
            ({"name": "<script>", "email": "a@b.co", "message": "<img src=x onerror=alert(1)>"}, []),
        ]
        for values, expected in cases:
            got = p.evaluate("v => Object.keys(window.__aminaValidate(v)).sort()", values)
            self.assertEqual(got, sorted(expected), values)
        ctx.close()


class T12_Accessibility(unittest.TestCase):
    """AC-05.4: axe-core finds no serious or critical WCAG 2.1 A/AA problems on any page."""

    def test_axe(self):
        report = {}
        for w in (1280, 390):
            ctx, p = page(width=w, height=860, reduced_motion="reduce", bypass_csp=True)
            for rel in ALL_PAGES:
                p.goto(f"{SRV.url}/{rel}", wait_until="networkidle")
                p.add_script_tag(content=AXE)
                res = p.evaluate("""async () => { const r = await axe.run(document, {runOnly: {type: 'tag', values: ['wcag2a','wcag2aa','wcag21a','wcag21aa']}});
                    return r.violations.filter(v => ['serious','critical'].includes(v.impact)).map(v => ({id: v.id, n: v.nodes.length, t: v.nodes.slice(0,3).map(n => n.target.join(' '))})); }""")
                if res:
                    report[f"{rel}@{w}"] = res
            ctx.close()
        (ROOT / "docs" / "evidence").mkdir(parents=True, exist_ok=True)
        summary = {"tool": "axe-core 4.10.2", "rules": "WCAG 2.0/2.1 A and AA", "impact counted": "serious, critical",
                   "pages": len(ALL_PAGES), "widths_px": [1280, 390], "checked_runs": len(ALL_PAGES) * 2,
                   "pages_with_violations": len(report), "violations": report}
        (ROOT / "docs" / "evidence" / "axe_report.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False))
        self.assertEqual(report, {}, json.dumps(report, indent=1, ensure_ascii=False)[:3000])


    def test_axe_animated(self):
        """Review finding M1: also audit the animated page that visitors see (no test mode, no reduced motion)."""
        report = {}
        ctx, p = page(width=1280, height=860, bypass_csp=True)
        for lang in LANGS:
            p.goto(f"{SRV.url}/{lang}/index.html?anim=1", wait_until="networkidle")
            p.keyboard.press("Escape")
            for y in range(0, 40000, 700):
                p.evaluate(f"window.scrollTo(0, {y})")
                p.wait_for_timeout(60)
            p.wait_for_timeout(800)
            p.add_script_tag(content=AXE)
            res = p.evaluate("""async () => { const r = await axe.run(document, {runOnly: {type: 'tag', values: ['wcag2a','wcag2aa','wcag21a','wcag21aa']}});
                return r.violations.filter(v => ['serious','critical'].includes(v.impact)).map(v => ({id: v.id, n: v.nodes.length, t: v.nodes.slice(0,3).map(n => n.target.join(' '))})); }""")
            if res:
                report[lang] = res
        ctx.close()
        self.assertEqual(report, {}, json.dumps(report, ensure_ascii=False)[:2000])


class T14_Keyboard(unittest.TestCase):
    """AC-05.5: the page works with a keyboard: skip link first, diary opens with Enter, focus is visible."""

    def test_keyboard(self):
        ctx, p = page(reduced_motion="no-preference")
        p.goto(SRV.url + "/ru/index.html?anim=1")
        p.keyboard.press("Escape")
        p.keyboard.press("Tab")
        self.assertEqual(p.evaluate("document.activeElement.className"), "skip")
        outline = p.evaluate("getComputedStyle(document.activeElement).outlineStyle")
        self.assertNotEqual(outline, "none")
        p.evaluate("document.getElementById('book').scrollIntoView({block:'center'})")
        self.assertTrue(intro_done(p), "diary intro must finish by itself")
        p.wait_for_timeout(300)
        before = p.inner_text("#fbCount")
        p.focus("#fbNext")
        p.keyboard.press("Enter")
        p.wait_for_timeout(1300)
        self.assertNotEqual(before, p.inner_text("#fbCount"), "Enter on 'next page' must turn the page")
        ctx.close()


    def test_boot_closes_with_any_key(self):
        """Review finding A4: Tab first, then Escape, still closes the intro overlay."""
        ctx, p = page()
        p.goto(SRV.url + "/en/index.html?anim=1")
        p.wait_for_timeout(200)
        p.keyboard.press("Tab")
        p.wait_for_timeout(900)
        self.assertFalse(p.is_visible("#boot"))
        ctx.close()


class T22_Camcorder(unittest.TestCase):
    """Review finding A1 (WCAG 2.2.2): the camcorder caption is not a live region, rotation can be paused,
    and choosing a tape stops the rotation."""

    def test_pause(self):
        ctx, p = page()
        p.goto(SRV.url + "/en/index.html?anim=1")
        p.keyboard.press("Escape")
        self.assertIsNone(p.get_attribute("#camCap", "aria-live"))
        p.evaluate("document.getElementById('camScreen').scrollIntoView({block:'center'})")
        p.wait_for_timeout(300)
        p.click("#camPause")
        self.assertEqual(p.get_attribute("#camPause", "aria-pressed"), "true")
        a = p.inner_text("#camCap"); p.wait_for_timeout(3600)
        self.assertEqual(a, p.inner_text("#camCap"))
        p.click("#camPause")
        p.click("#camThumbs button[data-i='3']")
        self.assertEqual(p.get_attribute("#camPause", "aria-pressed"), "true")
        a = p.inner_text("#camCap"); p.wait_for_timeout(3600)
        self.assertEqual(a, p.inner_text("#camCap"))
        ctx.close()


class T15_ReducedMotion(unittest.TestCase):
    """NFR-01: with reduced motion the diary is open, folders stand, video does not autoplay."""

    def test_reduced(self):
        ctx, p = page(reduced_motion="reduce")
        p.goto(SRV.url + "/en/index.html?anim=1")
        self.assertEqual(p.evaluate("document.querySelector('.stf__parent')"), None, "no page-flip animation")
        self.assertTrue(p.is_visible("#diaryPage"))
        self.assertTrue(p.evaluate("[...document.querySelectorAll('.folder')].every(f => f.classList.contains('up'))"))
        self.assertTrue(p.evaluate("document.getElementById('hxVid').paused"))
        ctx.close()


class T23_Flipbook(unittest.TestCase):
    """FR-03 (diary): the diary is a real flipbook: pages turn with the buttons and the counter follows,
    in every language and on a phone (single page mode)."""

    def check(self, lang, width, height):
        ctx, p = page(width, height, reduced_motion="no-preference")
        p.goto(f"{SRV.url}/{lang}/index.html?anim=1")
        p.keyboard.press("Escape")
        p.evaluate("document.getElementById('book').scrollIntoView({block:'center'})")
        self.assertIsNotNone(p.query_selector("#book .stf__parent"), "PageFlip must be running")
        self.assertTrue(intro_done(p), "diary intro must finish by itself")
        self.assertIn("2 /" if width > 900 else "/", p.inner_text("#fbCount"), "intro ends on the first spread")
        p.wait_for_timeout(300)
        a = p.inner_text("#fbCount")
        p.click("#fbNext"); p.wait_for_timeout(1300)
        b = p.inner_text("#fbCount")
        self.assertNotEqual(a, b)
        p.click("#fbPrev"); p.wait_for_timeout(1300)
        self.assertNotEqual(b, p.inner_text("#fbCount"))
        self.assertLessEqual(p.evaluate("document.documentElement.scrollWidth"), width)
        ctx.close()

    def test_desktop_all_languages(self):
        for lang in LANGS:
            with self.subTest(lang=lang):
                self.check(lang, 1280, 860)

    def test_phone(self):
        self.check("ko", 390, 844)


class T26_DiaryIntro(unittest.TestCase):
    """FR-13: the diary waits closed and tilted until it reaches the middle of the screen, then opens by itself;
    a click during the intro stops it at once (the visitor is always in control)."""

    def test_waits_then_opens(self):
        ctx, p = page(reduced_motion="no-preference")
        p.goto(SRV.url + "/en/index.html?anim=1")
        p.keyboard.press("Escape")
        p.add_style_tag(content="html{scroll-behavior:auto!important}")
        p.evaluate("var r=document.getElementById('flipbook').getBoundingClientRect(); scrollBy(0, r.top + r.height/2 - innerHeight*1.05)")
        p.wait_for_timeout(500)
        self.assertEqual(p.evaluate("document.getElementById('book').dataset.intro"), "wait")
        p.evaluate("var r=document.getElementById('flipbook').getBoundingClientRect(); scrollBy(0, r.top + r.height/2 - innerHeight/2)")
        self.assertTrue(intro_done(p))
        self.assertEqual(p.evaluate("getComputedStyle(document.querySelector('.fb-stage')).transform"), "none")
        ctx.close()

    def test_click_stops_intro(self):
        ctx, p = page(reduced_motion="no-preference")
        p.goto(SRV.url + "/en/index.html?anim=1")
        p.keyboard.press("Escape")
        p.add_style_tag(content="html{scroll-behavior:auto!important}")
        p.evaluate("var r=document.getElementById('flipbook').getBoundingClientRect(); scrollBy(0, r.top + r.height/2 - innerHeight/2)")
        p.wait_for_timeout(1200)
        p.click("#fbNext")
        self.assertEqual(p.evaluate("document.getElementById('book').dataset.intro"), "done")
        ctx.close()


class T27_Polish(unittest.TestCase):
    """NFR-01: section titles rise out of a mask once and then lose the mask; buttons follow the mouse;
    cross-page transitions are declared; nothing of this runs with reduced motion."""

    def test_titles_and_magnet(self):
        ctx, p = page(reduced_motion="no-preference")
        p.goto(SRV.url + "/en/index.html?anim=1")
        p.keyboard.press("Escape")
        p.add_style_tag(content="html{scroll-behavior:auto!important}")
        p.wait_for_timeout(900)
        self.assertGreater(p.evaluate("document.querySelectorAll('.h-sec.rv').length"), 3)
        p.evaluate("document.getElementById('rollTitle').scrollIntoView({block:'center'})")
        p.wait_for_timeout(1600)
        self.assertFalse(p.evaluate("document.getElementById('rollTitle').classList.contains('rv')"))
        p.evaluate("document.querySelector('.hero .btn').scrollIntoView({block:'center'})")
        bx = p.query_selector(".hero .btn").bounding_box()
        p.mouse.move(bx["x"] + bx["width"] * .9, bx["y"] + bx["height"] * .5, steps=3)
        self.assertNotEqual(p.evaluate("document.querySelector('.hero .btn').style.translate"), "")
        css = p.evaluate("[...document.styleSheets].map(s => [...s.cssRules].map(r => r.cssText).join(' ')).join(' ')")
        self.assertIn("view-transition", css)
        ctx.close()

    def test_reduced(self):
        ctx, p = page(reduced_motion="reduce")
        p.goto(SRV.url + "/en/index.html?anim=1")
        self.assertEqual(p.evaluate("document.querySelectorAll('.h-sec.rv').length"), 0)
        self.assertIsNone(p.query_selector("#book .stf__parent"))
        ctx.close()


class T25_Depth(unittest.TestCase):
    """NFR-01 + FR-03: the 3D effects (curved film, poster triptych, desk parallax) run on desktop
    and are switched off with reduced motion, without errors or sideways scrolling."""

    def test_desktop(self):
        ctx, p = page(reduced_motion="no-preference")
        errors = []
        p.on("pageerror", lambda e: errors.append(str(e)))
        p.goto(SRV.url + "/en/index.html?anim=1")
        p.keyboard.press("Escape")
        p.add_style_tag(content="html{scroll-behavior:auto!important}")
        p.wait_for_timeout(900)  # the intro overlay fades out
        p.mouse.move(600, 420); p.mouse.move(640, 460, steps=4); p.wait_for_timeout(300)
        self.assertIn("rotateY", p.evaluate("document.getElementById('desk').style.transform"))
        p.evaluate("document.getElementById('roll').scrollIntoView(); scrollBy(0, 600)")
        p.wait_for_timeout(400)
        tf = p.evaluate("[...document.querySelectorAll('.frame')].map(f => f.style.transform)")
        self.assertTrue(any("rotateY" in t for t in tf))
        self.assertTrue(p.evaluate("document.querySelector('.posters').classList.contains('hinge')"))
        self.assertLessEqual(p.evaluate("document.documentElement.scrollWidth"), 1280)
        self.assertEqual(errors, [])
        ctx.close()

    def test_reduced(self):
        ctx, p = page(reduced_motion="reduce")
        p.goto(SRV.url + "/en/index.html?anim=1")
        p.mouse.move(1000, 200); p.wait_for_timeout(200)
        self.assertEqual(p.evaluate("document.getElementById('desk').style.transform"), "")
        self.assertFalse(p.evaluate("document.querySelector('.posters').classList.contains('hinge')"))
        self.assertTrue(p.evaluate("[...document.querySelectorAll('.frame')].every(f => !f.style.transform)"))
        ctx.close()


class T16_NoJavaScript(unittest.TestCase):
    """NFR-05: without JavaScript all essential text is still readable."""

    def test_no_js(self):
        ctx, p = page(java_script_enabled=False)
        for lang in LANGS:
            t = load(lang)
            p.goto(f"{SRV.url}/{lang}/index.html")
            self.assertTrue(p.is_visible("#diaryPage"))
            self.assertTrue(p.is_visible("#education"))
            self.assertIn(t["education"]["school_name"], p.inner_text("#education"))
            self.assertIn("[at]", p.inner_text("#em"))
            self.assertTrue(p.is_visible(".langs"))
            self.assertFalse(p.is_visible("#letter"), "form must be hidden without JS (review finding S1)")
        ctx.close()


class T17_NotFound(unittest.TestCase):
    """AC-06.5: unknown addresses show a four-language 404 page with links home."""

    def test_404(self):
        ctx, p = page()
        r = p.goto(SRV.url + "/no-such-page")
        self.assertEqual(r.status, 404)
        self.assertEqual(p.locator(".nf-lang").count(), len(LANGS))
        p.click(".nf-lang[lang='kk'] a")
        p.wait_for_url("**/kk/index.html")
        ctx.close()


class T18_PrintCV(unittest.TestCase):
    """AC-02.2: the CV prints cleanly: toolbar hidden, all sections present."""

    def test_print(self):
        ctx, p = page()
        p.goto(SRV.url + "/en/cv.html")
        p.emulate_media(media="print")
        self.assertFalse(p.is_visible(".cv-bar"))
        self.assertGreaterEqual(p.locator(".cv h2").count(), 7)
        pdf = p.pdf(format="A4")
        self.assertGreater(len(pdf), 10000)
        ctx.close()


class T19_EmailNotPlainInHtml(unittest.TestCase):
    """NFR-03: the email address is assembled by script; the HTML source only has the [at] form."""

    def test_email(self):
        raw = (ROOT / "dist" / "en" / "index.html").read_text()
        self.assertNotIn("aminazhumataeva6@gmail.com", raw)
        ctx, p = page()
        p.goto(SRV.url + "/en/index.html")
        self.assertEqual(p.inner_text("#em"), "aminazhumataeva6@gmail.com")
        ctx.close()



class T20_FirstLoadWeight(unittest.TestCase):
    """NFR-05: the first screen does not download all photos; lower images load lazily."""

    def test_weight(self):
        for w in (1280, 390):
            ctx, p = page(width=w, height=860)
            sizes = []
            p.on("response", lambda r: sizes.append(len(r.body())) if r.status == 200 and "mp4" not in r.url else None)
            p.goto(SRV.url + "/en/index.html", wait_until="networkidle")
            total = sum(sizes)
            self.assertLess(total, 3_000_000, f"{w}px first load {total} bytes")
            lazy = p.evaluate("[...document.images].filter(i => i.loading === 'lazy').length")
            self.assertGreater(lazy, 40)
            ctx.close()


if __name__ == "__main__":
    unittest.main()
