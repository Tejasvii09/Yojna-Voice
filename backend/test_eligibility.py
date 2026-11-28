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
]


def ids(profile):
    return [s["id"] for s in match_schemes(profile, TEST_SCHEMES)]


def P(level=None, income=None, category=None, state="Maharashtra"):
    return {"class_level": level, "income": income, "category": category, "state": state}


class EligibilityTests(unittest.TestCase):
    def test_full_match(self):
        self.assertEqual(ids(P(12, 200000, "SC")), ["a", "b"])

    def test_income_too_high(self):
        self.assertEqual(ids(P(12, 300000, "SC")), ["b"])

    def test_class_out_of_range(self):
        self.assertEqual(ids(P(9, 90000, "OBC")), ["b", "c"])

    def test_category_mismatch(self):
        self.assertEqual(ids(P(12, 200000, "General")), ["b"])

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
        self.assertEqual([s["id"] for s in res], ["b", "a", "c"])
        self.assertEqual(res[1]["needsCheck"], ["class_level", "income", "category"])

    def test_sorted_best_match_first(self):
        res = match_schemes(P(12, 200000, None), TEST_SCHEMES)
        self.assertEqual(res[0]["id"], "b")

    def test_original_not_modified(self):
        match_schemes(P(12, 200000, "SC"), TEST_SCHEMES)
        self.assertNotIn("needsCheck", TEST_SCHEMES[0])

    def test_empty_inputs(self):
        self.assertEqual(match_schemes(P(12, 1, "SC"), []), [])


if __name__ == "__main__":
    unittest.main()
