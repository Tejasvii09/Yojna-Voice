import unittest
from extract import extract_profile


def run(text):
    r = extract_profile(text, "en")
    return r["class_level"], r["income"], r["category"]


class ExtractTests(unittest.TestCase):
    def test_english_demo(self):
        self.assertEqual(run("I am in Class 12, we are General category, family income is 3 lakh a year, which scholarship can I get?"), (12, 300000, "General"))

    def test_english_short(self):
        self.assertEqual(run("I am in class 8 and I have 2 lakh income"), (8, 200000, None))

    def test_marathi_demo(self):
        self.assertEqual(run("मी बारावीत आहे, आम्ही ओबीसी आहोत, आमचं वार्षिक उत्पन्न दोन लाख आहे, मला कोणती शिष्यवृत्ती मिळेल?"), (12, 200000, "OBC"))

    def test_hindi_demo(self):
        self.assertEqual(run("मैं बारहवीं में हूँ, हम एससी हैं, हमारी सालाना आमदनी डेढ़ लाख है"), (12, 150000, "SC"))

    def test_roman_marathi_mixed(self):
        self.assertEqual(run("Mala 12th nantar scholarship pahije, income 2 lakh aahe"), (12, 200000, None))

    def test_roman_marathi_words(self):
        self.assertEqual(run("mi dahavi madhe aahe, amcha varshik utpanna adich lakh aahe, amhi OBC"), (10, 250000, "OBC"))

    def test_devanagari_digits(self):
        self.assertEqual(run("मी १० वी मध्ये आहे आणि उत्पन्न ३ लाख"), (10, 300000, None))

    def test_plain_number(self):
        self.assertEqual(run("class 9 income 150000 category SC"), (9, 150000, "SC"))

    def test_indian_commas(self):
        self.assertEqual(run("I am in 11th and income is 2,50,000, ST"), (11, 250000, "ST"))

    def test_compound_amount(self):
        self.assertEqual(run("class 10 income 1 lakh 50 thousand"), (10, 150000, None))

    def test_sade(self):
        self.assertEqual(run("class 12 income sade teen lakh"), (12, 350000, None))
        self.assertEqual(run("बारावी, उत्पन्न साडेतीन लाख"), (12, 350000, None))

    def test_monthly_income(self):
        self.assertEqual(run("class 10 income 20 thousand per month"), (10, 240000, None))

    def test_class_not_confused_with_income(self):
        self.assertEqual(run("my income is 8 lakh and I am in class 10"), (10, 800000, None))
        self.assertEqual(run("income 10 lakh, class 12"), (12, 1000000, None))

    def test_ordinal_st_is_not_category(self):
        self.assertEqual(run("I am in 1st year BA, income 2 lakh"), (14, 200000, None))

    def test_st_after_class_number(self):
        self.assertEqual(run("I am in class 10, ST, income 1 lakh"), (10, 100000, "ST"))
        self.assertEqual(run("class 11 ST income 1 lakh"), (11, 100000, "ST"))

    def test_ug_pg_diploma(self):
        self.assertEqual(run("I am doing graduation, income 3 lakh")[0], 14)
        self.assertEqual(run("I am in post graduation, income 3 lakh")[0], 15)
        self.assertEqual(run("I am in diploma, income 3 lakh")[0], 13)

    def test_passed_12_now_ug(self):
        self.assertEqual(run("I passed 12th and I am in BA, income 2 lakh")[0], 14)

    def test_class_with_engineering_wish(self):
        self.assertEqual(run("I am in class 12 and want engineering, income 2 lakh")[0], 12)

    def test_long_category_names(self):
        self.assertEqual(run("class 10 scheduled caste income 1 lakh")[2], "SC")
        self.assertEqual(run("class 10 scheduled tribe income 1 lakh")[2], "ST")
        self.assertEqual(run("class 10 open category income 1 lakh")[2], "General")

    def test_ews_and_sebc(self):
        self.assertEqual(run("class 12 EWS income 5 lakh"), (12, 500000, "EWS"))
        self.assertEqual(run("I am in class 11, SEBC, income 4 lakh"), (11, 400000, "SEBC"))
        self.assertEqual(run("बारावी, ईडब्ल्यूएस, उत्पन्न चार लाख")[2], "EWS")

    def test_missing_fields(self):
        r = extract_profile("which scholarship can I get", "en")
        self.assertEqual(r["missing"], ["class_level", "income", "category"])
        self.assertEqual(r["confidence"], 0.0)
        r = extract_profile("", "en")
        self.assertEqual(r["confidence"], 0.0)

    def test_confidence(self):
        r = extract_profile("class 12 income 2 lakh", "en")
        self.assertEqual(r["missing"], ["category"])
        self.assertEqual(r["confidence"], 0.67)


if __name__ == "__main__":
    unittest.main()
