import io
import unittest

from src.jackets import answer, jackets


class Jackets(unittest.TestCase):
    def test_one_jacket(self):
        self.assertEqual(jackets(1, 0), 300)
        self.assertEqual(jackets(0, 1), 150)

    def test_adults_and_children_are_added_up(self):
        # 600 for two adults + 450 for three children
        self.assertEqual(jackets(2, 3), 1050)

    def test_no_jacket_costs_nothing(self):
        self.assertEqual(jackets(0, 0), 0)

    def test_nine_jackets_still_cost_the_full_price(self):
        self.assertEqual(jackets(9, 0), 2700)
        self.assertEqual(jackets(0, 9), 1350)
        # 1500 for five adults + 600 for four children
        self.assertEqual(jackets(5, 4), 2100)

    def test_ten_jackets_cost_half(self):
        self.assertEqual(jackets(10, 0), 1500)
        self.assertEqual(jackets(0, 10), 750)

    def test_adults_and_children_count_together_for_the_half_price(self):
        # half of 1800 for six adults + 600 for four children
        self.assertEqual(jackets(6, 4), 1200)
        # half of 2700 for nine adults + 150 for one child
        self.assertEqual(jackets(9, 1), 1425)

    def test_more_than_ten_jackets_all_cost_half(self):
        # half of 2100 for seven adults + 600 for four children
        self.assertEqual(jackets(7, 4), 1350)
        # half of 30000 for a hundred adults + 7500 for fifty children
        self.assertEqual(jackets(100, 50), 18750)


class JacketsAsJson(unittest.TestCase):
    def ask(self, question):
        target = io.StringIO()
        answer(io.StringIO(question), target)
        return target.getvalue()

    def test_question_in_the_form_of_the_order(self):
        self.assertEqual(self.ask('{"adults": 2, "children": 3}'), "1050\n")

    def test_other_order_of_the_keys(self):
        self.assertEqual(self.ask('{"children": 1, "adults": 4}'), "1350\n")

    def test_half_price_is_given_in_whole_cents(self):
        self.assertEqual(self.ask('{"adults": 9, "children": 1}'), "1425\n")
