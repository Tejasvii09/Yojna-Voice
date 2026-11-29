"""Sanity checks for data/schemes.json. Run after every edit to the data."""
import json
import unittest
from pathlib import Path

DATA = json.loads((Path(__file__).parent / "data" / "schemes.json").read_text(encoding="utf-8"))
REQUIRED = ["id", "name", "benefit", "minLevel", "maxLevel", "categories", "states",
            "documents", "department", "lastDate", "lastVerified", "sourceUrl", "applyUrl"]
CATEGORIES = {"General", "OBC", "SC", "ST", "EWS", "SEBC", "Other"}


class SchemeDataTests(unittest.TestCase):
    def test_not_empty(self):
        self.assertGreater(len(DATA), 0)

    def test_ids_unique(self):
        ids = [s["id"] for s in DATA]
        self.assertEqual(len(ids), len(set(ids)))

    def test_required_fields(self):
        for s in DATA:
            for key in REQUIRED:
                self.assertIn(key, s, f"{s.get('id')} is missing {key}")

    def test_value_types_and_ranges(self):
        for s in DATA:
            self.assertTrue(8 <= s["minLevel"] <= s["maxLevel"] <= 15, s["id"])
            self.assertTrue(set(s["categories"]) <= CATEGORIES, s["id"])
            self.assertTrue(s["documents"], s["id"])
            lim, floor = s.get("incomeLimit"), s.get("incomeMin")
            if lim is not None and floor is not None:
                self.assertLess(floor, lim, s["id"])

    def test_urls_are_https(self):
        for s in DATA:
            self.assertTrue(s["applyUrl"].startswith("https://"), s["id"])
            self.assertTrue(s["sourceUrl"].startswith("https://"), s["id"])

    def test_translations_match_documents(self):
        for s in DATA:
            for lang in ("mr", "hi"):
                loc = s.get("i18n", {}).get(lang)
                if not loc:
                    continue
                if "documents" in loc:
                    self.assertEqual(len(loc["documents"]), len(s["documents"]),
                                     f"{s['id']} {lang}: translated documents count differs")

    def test_ews_student_matches_ebc_schemes(self):
        from eligibility import match_schemes
        profile = {"class_level": 12, "income": 500000, "category": "EWS", "state": "Maharashtra"}
        ids = [s["id"] for s in match_schemes(profile, DATA)]
        self.assertIn("mh-ebc-shahu-maharaj", ids)
        self.assertIn("mh-ebc-dhe", ids)
        self.assertNotIn("mh-obc-post-matric", ids)

    def test_last_date_is_null_or_iso(self):
        for s in DATA:
            d = s["lastDate"]
            self.assertTrue(d is None or (len(d) == 10 and d[4] == "-" and d[7] == "-"), s["id"])


if __name__ == "__main__":
    unittest.main()
