"""Phone variants of figures: every figure a page shows has one, pages offer it, and it is drawn for a narrow screen.

Run from the repository root:  python3 -m unittest discover -s tests -v
"""
import glob
import os
import re
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import mobile_pictures  # noqa: E402

FOLDERS = ("banner", "diagrams")
ASSETS = os.path.join(ROOT, "guide", "assets")


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def twins():
    return sorted(f for folder in FOLDERS for f in glob.glob(os.path.join(ASSETS, folder, "*-mobile.*.svg")))


class MobileTest(unittest.TestCase):
    def test_every_shown_figure_has_a_phone_variant(self):
        shown = set()
        for page in mobile_pictures.pages():
            shown.update(os.path.basename(x) for x in re.findall(r'(?:!\[[^\]]*\]\(|src=")([\w./-]+\.svg)', read(page)))
        checked = 0
        for folder in FOLDERS:
            for svg in sorted(glob.glob(os.path.join(ASSETS, folder, "*.svg"))):
                name = os.path.basename(svg)
                if "-mobile" in name:
                    self.assertTrue(os.path.exists(svg.replace("-mobile", "")), "phone variant without desktop figure: " + name)
                elif name in shown:  # a figure no page shows needs no phone variant
                    self.assertTrue(os.path.exists(os.path.join(os.path.dirname(svg), mobile_pictures.twin(name))),
                                    "no phone variant for " + name)
                    checked += 1
        self.assertGreater(checked, 0)

    def test_phone_variants_are_narrow_with_readable_text_and_metadata(self):
        self.assertTrue(twins())
        for svg in twins():
            raw = read(svg)
            name = os.path.basename(svg)
            m = re.search(r'viewBox="\s*[-0-9.]+[ ,]+[-0-9.]+[ ,]+([0-9.]+)[ ,]+([0-9.]+)', raw)
            self.assertTrue(m, "no viewBox: " + name)
            self.assertLessEqual(float(m.group(1)), 480.5, name)
            self.assertGreater(float(m.group(2)), float(m.group(1)), name + " is not portrait")
            sizes = [float(x) for x in re.findall(r'font-size\s*[=:]\s*["\']?([0-9.]+)', raw)]
            # 13 units on a 400-unit drawing shown 390 px wide is about 12.7 px
            self.assertGreaterEqual(min(sizes), 13, name + " has text below 13 units")
            for need in ("<title", "<desc", 'role="img"'):
                self.assertIn(need, raw, name + " lacks " + need)
            for glyph in "◇◧✕■":  # status shapes are drawn as geometry; phone fonts lack these glyphs
                self.assertNotIn(glyph, raw, name + " uses the glyph " + glyph)

    def test_phone_variants_equal_a_fresh_build(self):
        before = {f: read(f) for f in twins()}
        r = subprocess.run([sys.executable, "tools/build_visuals.py"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout[-2000:] + r.stderr[-2000:])
        self.assertEqual(before, {f: read(f) for f in twins()}, "phone variants are stale: run tools/build_visuals.py")

    def test_pages_offer_the_phone_variant_and_sources_exist(self):
        r = subprocess.run([sys.executable, os.path.join(ROOT, "tools/mobile_pictures.py"), "--check"],
                           capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(r.returncode, 0, r.stdout[-3000:])

    def test_twin_names(self):
        self.assertEqual(mobile_pictures.twin("a/b/x.en.svg"), "a/b/x-mobile.en.svg")
        self.assertEqual(mobile_pictures.twin("x.svg"), "x-mobile.svg")

    def test_markup_is_idempotent_and_keeps_alt(self):
        page = os.path.join(ROOT, "guide", "DESIGN.md")
        line = '![a "b" & c](assets/diagrams/treatment-groups.en.svg)'
        once = mobile_pictures.to_picture(line, page)
        self.assertIn('srcset="assets/diagrams/treatment-groups-mobile.en.svg"', once)
        self.assertIn('alt="a &quot;b&quot; &amp; c"', once)
        self.assertEqual(mobile_pictures.to_picture(once, page), once)
        self.assertEqual(mobile_pictures.to_picture("![x](assets/diagrams/none.en.svg)", page), "![x](assets/diagrams/none.en.svg)")

    def test_figure_descriptions_equal_the_svg_desc(self):
        """Each folded 'Figure description' block is the desktop SVG's <desc>, verbatim, and each figure with a longer
        <desc> than its alt has one."""
        blocks = 0
        for page in mobile_pictures.pages():
            text = read(page)
            for line in text.split("\n"):
                if not mobile_pictures.FIG_LINE.fullmatch(line):
                    continue
                src, alt = mobile_pictures.figure_of(line)
                desc = mobile_pictures.svg_desc(os.path.join(os.path.dirname(page), src))
                tail = text.split(line, 1)[1]
                m = re.match(r"\n\n<details><summary>(Figure description|Описание рисунка)</summary>\n\n(.*?)\n\n</details>", tail, re.S)
                if desc and len(desc) > len(alt):
                    self.assertTrue(m, "no description under %s in %s" % (src, page))
                    self.assertEqual(mobile_pictures.unescape_text(m.group(2)), desc, "%s in %s" % (src, page))
                    self.assertEqual(m.group(1), "Описание рисунка" if src.endswith(".ru.svg") else "Figure description")
                    blocks += 1
                else:
                    self.assertFalse(m, "description under %s although the desc is no longer than the alt" % src)
        self.assertGreater(blocks, 0)

    def test_descriptions_are_idempotent_and_replace(self):
        page = os.path.join(ROOT, "guide", "DESIGN.md")
        line = ('<picture><source media="(max-width: 600px)" srcset="assets/diagrams/treatment-groups-mobile.en.svg">'
                '<img src="assets/diagrams/treatment-groups.en.svg" alt="x"></picture>')
        once = mobile_pictures.add_descriptions(line + "\n\nnext", page)
        self.assertIn("<summary>Figure description</summary>", once)
        self.assertEqual(mobile_pictures.add_descriptions(once, page), once)
        stale = once.replace("<details><summary>Figure description</summary>\n\n", "<details><summary>Figure description</summary>\n\nOLD ")
        self.assertEqual(mobile_pictures.add_descriptions(stale, page), once)

    def test_icons_without_twin_are_not_touched(self):
        icon = '| <img src="guide/assets/icons/study.svg" width="44" alt="study icon"> | **x** |'
        self.assertEqual(mobile_pictures.to_picture(icon, os.path.join(ROOT, "README.md")), icon)

    def test_excerpts_rebase_srcset(self):
        import build_readme_excerpts
        out = build_readme_excerpts.rebase('<source media="(max-width: 600px)" srcset="assets/diagrams/x-mobile.en.svg">', "DESIGN.md")
        self.assertIn('srcset="guide/assets/diagrams/x-mobile.en.svg"', out)


if __name__ == "__main__":
    unittest.main()
