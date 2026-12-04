"""Evidence screenshots of the local build for the report: python3 tools/screenshots.py"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "tests"))
from helpers import Server, ROOT
from playwright.sync_api import sync_playwright

OUT = ROOT / "docs" / "evidence" / "screens"
SHOTS = [
    ("root_desktop", "/index.html?choose", 1280, 800, None),
    ("kk_hero_desktop", "/kk/index.html", 1280, 800, None),
    ("ru_hero_desktop", "/ru/index.html", 1280, 800, None),
    ("en_hero_desktop", "/en/index.html", 1280, 800, None),
    ("kk_hero_phone", "/kk/index.html", 390, 844, None),
    ("ru_diary_desktop", "/ru/index.html", 1280, 800, "#diary"),
    ("kk_education_desktop", "/kk/index.html", 1280, 800, "#education"),
    ("en_soulcamp_desktop", "/en/index.html", 1280, 800, "#soulcamp"),
    ("ru_projects_desktop", "/ru/index.html", 1280, 800, "#projects"),
    ("kk_plans_desktop", "/kk/index.html", 1280, 800, "#plans"),
    ("en_contact_errors_desktop", "/en/index.html", 1280, 800, "#letter"),
    ("kk_contact_errors_phone", "/kk/index.html", 390, 844, "#letter"),
    ("en_cv_desktop", "/en/cv.html", 1280, 800, None),
    ("ru_privacy_phone", "/ru/privacy.html", 390, 844, None),
    ("notfound_desktop", "/missing-page", 1280, 800, None),
]

with Server() as srv, sync_playwright() as pw:
    b = pw.chromium.launch()
    for name, path, w, h, sel in SHOTS:
        ctx = b.new_context(viewport={"width": w, "height": h}, device_scale_factor=1)
        p = ctx.new_page()
        p.goto(srv.url + path, wait_until="networkidle")
        if sel:
            p.evaluate("document.documentElement.style.scrollBehavior='auto'")
            p.evaluate(f"document.querySelector('{sel}').scrollIntoView({{block:'start'}})")
            p.evaluate("window.scrollBy(0, -70)")
            if "errors" in name:
                p.click("#letter button[type=submit]")
                p.evaluate(f"document.querySelector('{sel}').scrollIntoView({{block:'start'}})")
            p.wait_for_timeout(900)
        p.screenshot(path=str(OUT / f"{name}.png"))
        ctx.close()
    b.close()
print("ok", len(SHOTS))
