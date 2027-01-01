import io
import unittest
from unittest import mock

from src.group import answer, group
from src.hire import HOUR


class Group(unittest.TestCase):
    def test_one_boat_costs_its_price(self):
        self.assertEqual(group("rowing", 1, 1), 800)
        self.assertEqual(group("sailing", 1, 1), 2000)

    def test_further_hours_cost_half_for_every_boat(self):
        # two boats at 1600 for three hours
        self.assertEqual(group("rowing", 3, 2), 3200)
        # three boats at 5000 for four hours
        self.assertEqual(group("sailing", 4, 3), 15000)

    def test_four_boats_are_all_paid(self):
        self.assertEqual(group("rowing", 1, 4), 3200)

    def test_the_fifth_boat_costs_nothing(self):
        self.assertEqual(group("rowing", 1, 5), 3200)
        # four paid boats at 3000 for two hours
        self.assertEqual(group("sailing", 2, 5), 12000)

    def test_the_sixth_boat_is_paid_again(self):
        self.assertEqual(group("rowing", 1, 6), 4000)

    def test_only_the_second_full_five_brings_a_second_free_boat(self):
        # eight paid boats out of nine, and out of ten
        self.assertEqual(group("rowing", 1, 9), 6400)
        self.assertEqual(group("rowing", 1, 10), 6400)
        self.assertEqual(group("rowing", 1, 11), 7200)

    def test_every_further_five_brings_one_more_free_boat(self):
        # 80 paid boats out of 100, and out of 99
        self.assertEqual(group("sailing", 1, 100), 160000)
        self.assertEqual(group("sailing", 1, 99), 160000)

    def test_no_boat_costs_nothing(self):
        self.assertEqual(group("rowing", 3, 0), 0)

    def test_price_follows_the_table_in_hire(self):
        with mock.patch.dict(HOUR, {"canoe": 500}):
            # six paid boats at 1000 for three hours
            self.assertEqual(group("canoe", 3, 7), 6000)


class GroupAsJson(unittest.TestCase):
    def ask(self, question):
        target = io.StringIO()
        answer(io.StringIO(question), target)
        return target.getvalue()

    def test_question_in_the_form_of_the_order(self):
        # six paid boats at 1600
        self.assertEqual(self.ask('{"boat": "rowing", "hours": 3, "count": 7}'), "9600\n")

    def test_other_boat_and_other_order_of_the_keys(self):
        # four paid boats at 3000
        self.assertEqual(self.ask('{"count": 5, "hours": 2, "boat": "sailing"}'), "12000\n")
