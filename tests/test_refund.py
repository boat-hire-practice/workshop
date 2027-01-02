import io
import unittest

from src.refund import answer, refund


class Refund(unittest.TestCase):
    def test_long_before_the_hire_the_whole_price_comes_back(self):
        self.assertEqual(refund(2800, 8), 2800)
        self.assertEqual(refund(2800, 100), 2800)

    def test_seven_days_before_is_still_the_whole_price(self):
        self.assertEqual(refund(2800, 7), 2800)

    def test_six_days_before_is_only_half(self):
        self.assertEqual(refund(2800, 6), 1400)

    def test_between_the_limits_it_is_half(self):
        self.assertEqual(refund(6000, 4), 3000)

    def test_two_days_before_is_still_half(self):
        self.assertEqual(refund(2800, 2), 1400)

    def test_one_day_before_nothing_comes_back(self):
        self.assertEqual(refund(2800, 1), 0)

    def test_on_the_day_of_the_hire_nothing_comes_back(self):
        self.assertEqual(refund(2800, 0), 0)

    def test_half_of_an_odd_price_is_rounded_down(self):
        self.assertEqual(refund(2801, 3), 1400)
        # half of 2803 is 1401.5, which round() would turn into 1402
        self.assertEqual(refund(2803, 3), 1401)
        self.assertEqual(refund(1, 3), 0)

    def test_whole_odd_price_is_not_rounded(self):
        self.assertEqual(refund(2801, 7), 2801)

    def test_price_of_zero_gives_nothing_back(self):
        self.assertEqual(refund(0, 7), 0)
        self.assertEqual(refund(0, 3), 0)


class RefundAsJson(unittest.TestCase):
    def ask(self, question):
        target = io.StringIO()
        answer(io.StringIO(question), target)
        return target.getvalue()

    def test_question_in_the_form_of_the_order(self):
        self.assertEqual(self.ask('{"price": 2800, "days": 7}'), "2800\n")

    def test_other_order_of_the_keys(self):
        self.assertEqual(self.ask('{"days": 1, "price": 2800}'), "0\n")

    def test_half_price_is_given_in_whole_cents(self):
        self.assertEqual(self.ask('{"price": 2801, "days": 6}'), "1400\n")
