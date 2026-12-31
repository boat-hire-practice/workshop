import io
import unittest

from src.hire import HOUR
from src.late import late, main


class Late(unittest.TestCase):
    def test_one_hour_costs_the_hourly_price(self):
        self.assertEqual(late("rowing", 1), 800)
        self.assertEqual(late("sailing", 1), 2000)

    def test_every_further_hour_costs_the_full_price_too(self):
        self.assertEqual(late("rowing", 2), 1600)
        self.assertEqual(late("sailing", 2), 4000)
        self.assertEqual(late("rowing", 5), 4000)
        self.assertEqual(late("sailing", 5), 10000)

    def test_no_late_hour_costs_nothing(self):
        self.assertEqual(late("rowing", 0), 0)
        self.assertEqual(late("sailing", 0), 0)

    def test_price_comes_from_the_table_in_hire(self):
        HOUR["canoe"] = 500
        self.addCleanup(HOUR.pop, "canoe")
        self.assertEqual(late("canoe", 3), 1500)


class LateAsJson(unittest.TestCase):
    def answer(self, question):
        target = io.StringIO()
        main(io.StringIO(question), target)
        return target.getvalue()

    def test_question_is_answered_with_the_amount_in_cents(self):
        self.assertEqual(self.answer('{"boat": "rowing", "hours": 2}'), "1600\n")
        self.assertEqual(self.answer('{"boat": "sailing", "hours": 2}'), "4000\n")

    def test_order_of_the_keys_does_not_matter(self):
        self.assertEqual(self.answer('{"hours": 3, "boat": "sailing"}'), "6000\n")
