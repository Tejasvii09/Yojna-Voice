import unittest
from eligibility import match_schemes

# FAKE test data, only for unit tests. Not real schemes.
TEST_SCHEMES = [
    {"id": "a", "name": "A", "minLevel": 11, "maxLevel": 14, "incomeLimit": 250000,
     "categories": ["SC", "ST"], "states": ["Maharashtra"]},
    {"id": "b", "name": "B", "minLevel": 8, "maxLevel": 12, "incomeLimit": None,
     "categories": [], "states": ["All India"]},
    {"id": "c", "name": "C", "minLevel": 8, "maxLevel": 10, "incomeLimit": 100000,
     "categories": ["OBC"], "states": ["Maharashtra"]},
    {"id": "d", "name": "D", "minLevel": 8, "maxLevel": 12, "incomeLimit": None,
     "categories": [], "states": ["Kerala"]},
    {"id": "e", "name": "E", "minLevel": 12, "maxLevel": 15, "incomeLimit": None,
     "incomeMin": 250000, "categories": ["SC"], "states": ["Maharashtra"]},
    {"id": "f", "name": "F", "minLevel": 12, "maxLevel": 15, "incomeLimit": 800000,
     "incomeMin": 100000, "categories": [], "states": ["Maharashtra"]},
]


def ids(profile):
    return [s["id"] for s in match_schemes(profile, TEST_SCHEMES)]


def P(level=None, income=None, category=None, state="Maharashtra"):
    return {"class_level": level, "income": income, "category": category, "state": state}


class EligibilityTests(unittest.TestCase):
    def test_full_match(self):
        self.assertEqual(ids(P(12, 200000, "SC")), ["a", "b", "f"])

    def test_income_too_high(self):
        self.assertEqual(ids(P(12, 300000, "SC")), ["b", "e", "f"])

    def test_class_out_of_range(self):
        self.assertEqual(ids(P(9, 90000, "OBC")), ["b", "c"])

    def test_category_mismatch(self):
        self.assertEqual(ids(P(12, 200000, "General")), ["b", "f"])

    def test_other_state_excluded(self):
        self.assertNotIn("d", ids(P(10, 50000, "OBC")))

    def test_income_boundary_is_allowed(self):
        self.assertIn("a", ids(P(12, 250000, "ST")))

    def test_missing_fields_keep_scheme_with_needscheck(self):
        res = {s["id"]: s for s in match_schemes(P(12, 200000, None), TEST_SCHEMES)}
        self.assertEqual(res["a"]["needsCheck"], ["category"])
        self.assertEqual(res["b"]["needsCheck"], [])

    def test_everything_missing(self):
        res = match_schemes(P(), TEST_SCHEMES)
        self.assertEqual([s["id"] for s in res], ["b", "f", "a", "c", "e"])
        by_id = {s["id"]: s for s in res}
        self.assertEqual(by_id["a"]["needsCheck"], ["class_level", "income", "category"])
        self.assertEqual(by_id["f"]["needsCheck"], ["class_level", "income"])

    def test_sorted_best_match_first(self):
        res = match_schemes(P(12, 200000, None), TEST_SCHEMES)
        self.assertEqual(res[0]["id"], "b")

    def test_original_not_modified(self):
        match_schemes(P(12, 200000, "SC"), TEST_SCHEMES)
        self.assertNotIn("needsCheck", TEST_SCHEMES[0])

    def test_income_min_is_strictly_above(self):
        self.assertNotIn("e", ids(P(12, 250000, "SC")))   # exactly 2.5 lakh: not "above"
        self.assertIn("e", ids(P(12, 250001, "SC")))

    def test_income_range_scheme(self):
        self.assertNotIn("f", ids(P(12, 100000, "OBC")))  # not above 1 lakh
        self.assertIn("f", ids(P(12, 100001, "OBC")))
        self.assertIn("f", ids(P(12, 800000, "OBC")))
        self.assertNotIn("f", ids(P(12, 800001, "OBC")))

    def test_income_min_missing_income_needs_check(self):
        res = {s["id"]: s for s in match_schemes(P(12, None, "SC"), TEST_SCHEMES)}
        self.assertEqual(res["e"]["needsCheck"], ["income"])

    def test_empty_inputs(self):
        self.assertEqual(match_schemes(P(12, 1, "SC"), []), [])


if __name__ == "__main__":
    unittest.main()
