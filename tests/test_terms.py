import unittest

from arabic_terms import coverage, terms


class MatchingTests(unittest.TestCase):
    def test_marks_and_tatweel(self):
        self.assertEqual(terms("مَكْتَـبة"), terms("مكتبة"))

    def test_alef(self):
        self.assertEqual(terms("أثر اثر إِثر آثر ٱثر"), {"اثر"})

    def test_maqsura(self):
        self.assertEqual(terms("مستشفى"), terms("مستشفي"))

    def test_decomposed_hamza(self):
        self.assertEqual(terms("مسو\u0654ول"), terms("مسؤول"))

    def test_ta_is_optional(self):
        self.assertNotEqual(terms("مدرسة"), terms("مدرسه"))
        self.assertEqual(terms("مدرسة", fold_ta=True), terms("مدرسه"))

    def test_digit_sets(self):
        self.assertEqual(terms("١٢ ۱۲ 12"), {"12"})

    def test_boundaries(self):
        self.assertEqual(terms("كتاب،قلم_حبر / PDF-٢"), {"كتاب", "قلم", "حبر", "pdf", "2"})

    def test_no_stemming(self):
        self.assertNotEqual(terms("كتاب"), terms("الكتاب"))

    def test_repetition(self):
        self.assertEqual(coverage(terms("حجز حجز موعد"), terms("حجز حجز")), 0.5)

    def test_empty(self):
        self.assertEqual(coverage(terms("؟ َـ"), terms("مثال")), 0.0)
        self.assertEqual(coverage(terms("حجز"), terms("")), 0.0)

    def test_exact_words(self):
        self.assertEqual(coverage(terms("دار"), terms("مدارس")), 0.0)

    def test_order(self):
        self.assertEqual(coverage(terms("موعد حجز"), terms("حجز موعد جديد")), 1.0)
