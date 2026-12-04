"""Copy self-hosted fonts (SIL OFL 1.1) from @fontsource npm packages into src/fonts and write src/css/fonts.css.

Usage: python3 tools/vendor_fonts.py /path/to/node_modules
Only latin, latin-ext, cyrillic and cyrillic-ext subsets are kept; unicode-range lets the browser
download a file only when the page uses characters from it."""
import pathlib, re, shutil, sys

FONTS = {
    "archivo": ["400", "500", "700", "800", "900"],
    "onest": ["400", "500", "700", "800", "900"],
    "instrument-serif": ["400", "400-italic"],
    "cormorant": ["400", "400-italic"],
    "permanent-marker": ["400"],
    "caveat": ["500", "700"],
    "courier-prime": ["400", "700"],
    "ibm-plex-mono": ["400", "700"],
    "jacquard-12": ["400"],
    "tiny5": ["400"],
    "vt323": ["400"],
}
KEEP = ("latin", "latin-ext", "cyrillic", "cyrillic-ext")

def main(nm):
    nm = pathlib.Path(nm)
    root = pathlib.Path(__file__).resolve().parent.parent
    out_dir = root / "src" / "fonts"
    out_dir.mkdir(parents=True, exist_ok=True)
    css_out = ["/* Self-hosted fonts from Fontsource, all under the SIL Open Font License 1.1 (see src/fonts/LICENSES.md). */"]
    used = set()
    for fam, weights in FONTS.items():
        for w in weights:
            css = (nm / "@fontsource" / fam / f"{w}.css").read_text()
            for block in re.findall(r"/\*[^*]*\*/\s*@font-face\s*{[^}]*}", css):
                sub = re.search(r"/\*\s*([\w-]+)-\d+-(?:normal|italic)\s*\*/", block)
                subset = sub.group(1).replace(fam + "-", "") if sub else ""
                if not subset.endswith(KEEP) or any(x in subset for x in ("greek", "vietnamese", "math", "symbols")):
                    continue
                files = re.findall(r"url\(\./files/([^)]+\.woff2)\)", block)
                if not files:
                    continue
                f = files[0]
                shutil.copy(nm / "@fontsource" / fam / "files" / f, out_dir / f)
                used.add(f)
                b = re.sub(r"src:[^;]+;", f"src: url(../fonts/{f}) format('woff2');", block)
                css_out.append(b.strip())
    (root / "src" / "css" / "fonts.css").write_text("\n".join(css_out) + "\n")
    for old in out_dir.glob("*.woff2"):
        if old.name not in used:
            old.unlink()
    print(f"{len(used)} font files")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "node_modules")
