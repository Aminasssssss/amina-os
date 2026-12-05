"""Render src/favicon.svg to the PNG icons used by the web manifest and iOS (run once after changing the logo).
Uses the Chromium that Playwright already installs, so no extra image library is needed."""
import pathlib
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
SVG = (ROOT / "src" / "favicon.svg").read_text()
OUT = ROOT / "src" / "icons"
OUT.mkdir(exist_ok=True)

with sync_playwright() as pw:
    b = pw.chromium.launch()
    for size, name, pad in [(192, "icon-192.png", 0), (512, "icon-512.png", 0), (512, "icon-maskable-512.png", 64), (180, "apple-touch-icon.png", 0)]:
        p = b.new_page(viewport={"width": size, "height": size})
        inner = size - 2 * pad
        p.set_content(f'<body style="margin:0;background:#1A0710;display:grid;place-items:center;width:{size}px;height:{size}px">'
                      f'<div style="width:{inner}px;height:{inner}px">{SVG.replace("<svg ", f"<svg width={inner} height={inner} ", 1)}</div></body>')
        p.screenshot(path=str(OUT / name), omit_background=False)
        p.close()
    b.close()
print("icons written to", OUT)
