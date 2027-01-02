"""Checks for the icons of the site. Run: python tools/test_site_icons.py (needs MkDocs Material only for the drawings)."""
import re
import unittest
from pathlib import Path

import site_icons as s

ROOT = Path(__file__).resolve().parents[1]


class Icons(unittest.TestCase):
    def test_every_page_of_the_menu_has_an_icon_of_its_own(self):
        for config in ("mkdocs.yml", "mkdocs.it.yml"):
            nav = (ROOT / config).read_text("utf-8").split("\nnav:")[1]
            pages = re.findall(r":\s+([\w/.-]+\.md)", nav)
            self.assertEqual(sorted(pages), sorted(s.PAGES), config)
        self.assertEqual(len(set(s.PAGES.values())), len(s.PAGES))

    def test_every_group_of_the_menu_has_an_icon(self):
        for config in ("mkdocs.yml", "mkdocs.it.yml"):
            nav = (ROOT / config).read_text("utf-8").split("\nnav:")[1]
            self.assertEqual(re.findall(r"^  - [^:\n]+:\n      - [^:\n]+: (\S+)", nav, re.M), list(s.GROUPS), config)

    def test_labels(self):
        try:
            html = s.labels('<p>✅ Yes. ⚠️ But ⚠ also <img alt="✅ kept"></p>', False)
        except ImportError:
            self.skipTest("MkDocs Material is not installed")
        self.assertEqual(html.count('aria-label="Simplified"'), 2)
        self.assertIn('alt="✅ kept"', html)
        self.assertNotIn("⚠", html)
        self.assertIn('title="Verificato"', s.labels("✅", True))
        self.assertIn("</svg></span> Yes.</span>", html)                                  # the icon stays on the line of the next word
        self.assertNotIn("title=", s.labels("<td>❌ Errato</td>", True))                   # not read twice
        self.assertIn("aria-hidden", s.labels("✅ verified · 💬", False))
        for name in [*s.PAGES.values(), *s.GROUPS.values(), "school-outline", "clipboard-check-outline", "translate"]:
            self.assertTrue(s.drawing(name).startswith("<svg"), name)


if __name__ == "__main__":
    unittest.main()
