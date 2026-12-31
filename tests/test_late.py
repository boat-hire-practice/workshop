import io
import unittest
from unittest import mock

from src.hire import HOUR
from src.late import answer, late


class Late(unittest.TestCase):
    def test_one_late_hour_costs_the_hourly_price(self):
        self.assertEqual(late("rowing", 1), 800)
        self.assertEqual(late("sailing", 1), 2000)

    def test_every_further_late_hour_costs_the_full_price_too(self):
        self.assertEqual(late("rowing", 2), 1600)
        self.assertEqual(late("rowing", 3), 2400)
        self.assertEqual(late("sailing", 2), 4000)
        self.assertEqual(late("sailing", 3), 6000)

    def test_no_late_hour_costs_nothing(self):
        self.assertEqual(late("rowing", 0), 0)
        self.assertEqual(late("sailing", 0), 0)

    def test_many_late_hours_have_no_upper_limit(self):
        self.assertEqual(late("rowing", 100), 80000)
        self.assertEqual(late("sailing", 100), 200000)

    def test_price_comes_from_the_table_in_hire(self):
        with mock.patch.dict(HOUR, {"rowing": 900, "canoe": 500}):
            self.assertEqual(late("rowing", 2), 1800)
            self.assertEqual(late("canoe", 3), 1500)


class LateAsJson(unittest.TestCase):
    def ask(self, question):
        target = io.StringIO()
        answer(io.StringIO(question), target)
        return target.getvalue()

    def test_example_of_the_order(self):
        self.assertEqual(self.ask('{"boat": "rowing", "hours": 2}'), "1600\n")

    def test_other_boat_and_other_order_of_the_keys(self):
        self.assertEqual(self.ask('{"hours": 3, "boat": "sailing"}'), "6000\n")
