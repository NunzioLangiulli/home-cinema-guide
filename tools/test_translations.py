"""Tests for translations.py. Run: python tools/test_translations.py"""
import tempfile
import unittest
from pathlib import Path

import translations as t

ENGLISH = "# Color\n\n## Why it matters\n\nSee [black](#black-level). ✅\n\n## Black level\n"
ITALIAN = "# Colore\n\n## Perché conta\n\nVedi [nero](#black-level). ✅\n\n## Livello del nero\n"


class Links(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp())
        for path, text in (("wiki/a.md", ENGLISH), ("it/wiki/a.md", ITALIAN)):
            (self.root / path).parent.mkdir(parents=True, exist_ok=True)
            (self.root / path).write_text(text, encoding="utf-8")

    def test_anchor_follows_the_heading_order(self):
        self.assertIn("(#livello-del-nero)", t.localize_links(ITALIAN, "wiki/a.md", self.root))
        text = t.localize_links("[x](../wiki/a.md#why-it-matters)", "settings/b.md", self.root)
        self.assertEqual(text, "[x](../wiki/a.md#perché-conta)")

    def test_other_links_do_not_change(self):
        for link in ("[x](https://example.org/a.md#black-level)", "[x](missing.md#black-level)", "[x](a.md)"):
            self.assertEqual(t.localize_links(link, "wiki/b.md", self.root), link)


class Structure(unittest.TestCase):
    def test_same_structure_has_no_differences(self):
        self.assertEqual(t.compare(ENGLISH, ITALIAN), [])

    def test_missing_heading_label_and_address_are_found(self):
        self.assertTrue(t.compare(ENGLISH, ITALIAN.replace("## Livello del nero", "")))
        self.assertTrue(t.compare(ENGLISH, ITALIAN.replace("✅", "")))
        self.assertTrue(t.compare(ENGLISH + "[s](https://example.org)", ITALIAN))

    def test_repeated_headings_get_a_number_as_on_github(self):
        self.assertEqual(t.headings("## A b\n## A b\n"), [(2, "a-b"), (2, "a-b-1")])


if __name__ == "__main__":
    unittest.main()
