"""Tests for build_tvs.py. Run: python tools/test_build_tvs.py"""
import copy
import json
import unittest
from pathlib import Path

import build_tvs as b

ROOT = Path(__file__).resolve().parent.parent

TV = {
    "slug": "acme-x1-2020", "brand": "Acme", "series": "X1", "year": 2020,
    "models": ["43X1000"], "match": ["X100"], "checked": "2026-12-30",
    "facts": [{"label": "Panel", "value": "LCD", "source": "lab"}],
    "sources": {"lab": {"title": "Lab", "url": "https://example.org/x1"}},
    "sections": [{
        "content": "sdr", "title": "SDR", "intro": "Start here.",
        "screens": [{
            "path": ["Picture", "Mode"],
            "settings": [{
                "name": "Contrast", "dark": "80", "bright": "80",
                "why": "contrast", "source": "lab", "menu": "seen",
            }],
        }],
    }],
    "notes": [],
}


def problems(**changes):
    tv = copy.deepcopy(TV)
    tv.update(changes)
    return b.validate([tv], ROOT)


def with_setting(**changes):
    tv = copy.deepcopy(TV)
    tv["sections"][0]["screens"][0]["settings"][0].update(changes)
    return tv


class Validation(unittest.TestCase):
    def test_valid_file_has_no_problems(self):
        self.assertEqual(problems(), [])

    def test_missing_field(self):
        tv = copy.deepcopy(TV)
        del tv["models"]
        self.assertTrue(any("models" in p for p in b.validate([tv], ROOT)))

    def test_missing_setting_field(self):
        tv = copy.deepcopy(TV)
        del tv["sections"][0]["screens"][0]["settings"][0]["bright"]
        self.assertTrue(any("bright" in p for p in b.validate([tv], ROOT)))

    def test_unknown_menu_status(self):
        self.assertTrue(b.validate([with_setting(menu="maybe")], ROOT))

    def test_why_must_exist_in_the_settings_page(self):
        self.assertTrue(b.validate([with_setting(why="no-such-heading")], ROOT))

    def test_unknown_source(self):
        self.assertTrue(b.validate([with_setting(source="nowhere")], ROOT))

    def test_source_must_be_https(self):
        self.assertTrue(problems(sources={"lab": {"title": "Lab", "url": "example.org"}}))

    def test_same_model_twice(self):
        other = copy.deepcopy(TV)
        other["slug"] = "acme-x2-2020"
        self.assertTrue(any("43X1000" in p for p in b.validate([TV, other], ROOT)))

    def test_exclude_must_not_hide_the_tv_itself(self):
        self.assertEqual(problems(exclude=["X1000 PRO"]), [])
        self.assertTrue(problems(exclude=["X1000"]))
        self.assertTrue(problems(exclude=["X1"]))


class Rendering(unittest.TestCase):
    def test_page_shows_both_rooms_and_the_source(self):
        page = b.outputs([TV])["tvs/acme-x1-2020.md"]
        self.assertIn("| Dark room | Bright room |", page)
        self.assertIn("https://example.org/x1", page)
        self.assertIn("../settings/settings-explained.md#contrast", page)

    def test_unconfirmed_menu_name_is_marked(self):
        page = b.outputs([with_setting(menu="unconfirmed")])["tvs/acme-x1-2020.md"]
        row = next(line for line in page.splitlines() if line.startswith("| **Contrast**"))
        self.assertIn("❓", row)

    def test_name_known_only_from_a_test_is_explained(self):
        files = b.outputs([with_setting(menu={"en": "tested", "it": "unconfirmed"})])
        page, italian = files["tvs/acme-x1-2020.md"], files["it/tvs/acme-x1-2020.md"]
        self.assertIn("| **Contrast** |", page)
        self.assertIn("not from the manufacturer's documents, so the spelling may differ a little on yours: *Contrast*.", page)
        self.assertIn("| **Contrast** ❓ |", italian)
        self.assertNotIn("prova pubblicata", italian)
        self.assertNotIn("published test", b.outputs([TV])["tvs/acme-x1-2020.md"])

    def test_pipes_do_not_break_the_table(self):
        page = b.outputs([with_setting(dark="A | B")])["tvs/acme-x1-2020.md"]
        self.assertIn("A \\| B", page)

    def test_index_json_has_what_the_picker_needs(self):
        entry = json.loads(b.outputs([TV])["assets/tvs.json"])[0]
        self.assertEqual(entry, {
            "brand": "Acme", "name": "X1 (2020)", "models": ["43X1000"],
            "match": ["X100"], "url": "tvs/acme-x1-2020/"})

    def test_index_json_carries_the_look_alikes(self):
        entry = json.loads(b.outputs([dict(TV, exclude=["X1000 PRO"])])["assets/tvs.json"])[0]
        self.assertEqual(entry["exclude"], ["X1000 PRO"])

    def test_two_languages(self):
        tv = with_setting(name={"en": "Contrast", "it": "Contrasto"}, menu={"en": "seen", "it": "unconfirmed"})
        self.assertEqual(b.validate([tv], ROOT), [])
        files = b.outputs([tv])
        self.assertIn("| **Contrast** |", files["tvs/acme-x1-2020.md"])
        self.assertIn("| **Contrasto** (Contrast) ❓ |", files["it/tvs/acme-x1-2020.md"])

    def test_a_missing_language_is_reported(self):
        self.assertTrue(b.validate([with_setting(name={"en": "Contrast"})], ROOT))


class Repository(unittest.TestCase):
    def test_real_files_are_valid(self):
        self.assertEqual(b.validate(b.load(ROOT), ROOT), [])

    def test_no_model_fits_the_match_of_another_tv(self):
        tvs = b.load(ROOT)
        for tv in tvs:
            for model in map(b.plain, tv["models"]):
                for other in tvs:
                    hidden = any(b.plain(x) in model for x in other.get("exclude", []))
                    if other is not tv and not hidden:
                        self.assertFalse([m for m in other["match"] if b.plain(m) in model],
                                         f"{model} ({tv['slug']}) also fits {other['slug']}: add an exclude there")

    def test_generated_pages_are_up_to_date(self):
        self.assertEqual(b.main(["--check"]), 0, "run: python tools/build_tvs.py")


if __name__ == "__main__":
    unittest.main()
