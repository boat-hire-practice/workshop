import io
import unittest

from src.voucher import answer, rest


class Rest(unittest.TestCase):
    def test_voucher_is_taken_off_the_amount(self):
        self.assertEqual(rest(2800, 1000), 1800)
        self.assertEqual(rest(6000, 2550), 3450)

    def test_voucher_of_zero_leaves_the_whole_amount(self):
        self.assertEqual(rest(2800, 0), 2800)

    def test_voucher_one_cent_below_the_amount_leaves_one_cent(self):
        self.assertEqual(rest(2800, 2799), 1)

    def test_voucher_as_large_as_the_amount_leaves_nothing(self):
        self.assertEqual(rest(2800, 2800), 0)

    def test_voucher_larger_than_the_amount_leaves_nothing(self):
        self.assertEqual(rest(2800, 2801), 0)
        self.assertEqual(rest(2800, 10000), 0)

    def test_nothing_to_pay_stays_nothing(self):
        self.assertEqual(rest(0, 0), 0)
        self.assertEqual(rest(0, 1000), 0)

    def test_amount_below_zero_leaves_nothing_to_pay(self):
        # a bill is below zero if the deposit is larger than the rest
        self.assertEqual(rest(-800, 0), 0)
        self.assertEqual(rest(-800, 500), 0)


class RestAsJson(unittest.TestCase):
    def ask(self, question):
        target = io.StringIO()
        answer(io.StringIO(question), target)
        return target.getvalue()

    def test_question_in_the_form_of_the_order(self):
        self.assertEqual(self.ask('{"amount": 2800, "voucher": 1000}'), "1800\n")

    def test_other_order_of_the_keys(self):
        self.assertEqual(self.ask('{"voucher": 2550, "amount": 6000}'), "3450\n")

    def test_voucher_larger_than_the_amount(self):
        self.assertEqual(self.ask('{"amount": 1000, "voucher": 2800}'), "0\n")
