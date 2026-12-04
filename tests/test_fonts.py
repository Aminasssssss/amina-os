"""T06: every letter used in the Kazakh and Russian content is covered by the self-hosted fallback fonts."""
import pathlib, unittest

from fontTools.ttLib import TTFont

from helpers import ROOT, load, walk_strings

FONTS = ROOT / "src" / "fonts"
# Symbols the site intentionally leaves to system fonts (decorative glyphs, arrows, emoji-like signs).
SYSTEM = set("✓✦★✧♡❄→↗↻↔✕✎✐⌫◐▭⌇╲∿▢◯▮▯●▶×–□…«»©№—’'\"")


def cmap(prefix):
    cps = set()
    for f in FONTS.glob(f"{prefix}-*.woff2"):
        cps |= set(TTFont(f).getBestCmap().keys())
    return cps


class T06_KazakhGlyphs(unittest.TestCase):
    def test_kazakh_letters_in_all_cyrillic_fallbacks(self):
        for fam in ("onest", "caveat", "ibm-plex-mono", "tiny5", "cormorant"):
            cps = cmap(fam)
            missing = [c for c in "ӘәҒғҚқҢңӨөҰұҮүҺһІі" if ord(c) not in cps]
            self.assertEqual(missing, [], fam)

    def test_every_character_of_kk_and_ru_content_is_covered(self):
        sans = cmap("onest") | cmap("archivo")
        for lang in ("kk", "ru"):
            chars = set("".join(v for _, v in walk_strings(load(lang))))
            missing = sorted(c for c in chars if not c.isspace() and c not in SYSTEM and ord(c) not in sans and c not in "<>/=\"")
            self.assertEqual(missing, [], f"{lang}: {missing}")


if __name__ == "__main__":
    unittest.main()
