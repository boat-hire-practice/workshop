import io
import unittest
from unittest import mock

from src.bill import answer, bill
from src.hire import HOUR


class Bill(unittest.TestCase):
    def test_price_plus_late_fee_minus_deposit(self):
        # 2000 for four hours + 2400 for three late hours - 1600 deposit
        self.assertEqual(bill("rowing", 4, 3, False), 2800)
        # 6000 for five hours + 4000 for two late hours - 4000 deposit
        self.assertEqual(bill("sailing", 5, 2, False), 6000)

    def test_members_have_paid_only_half_the_deposit(self):
        # 2000 + 2400 - 800
        self.assertEqual(bill("rowing", 4, 3, True), 3600)
        # 6000 + 4000 - 2000
        self.assertEqual(bill("sailing", 5, 2, True), 8000)

    def test_a_further_hour_costs_half_and_a_late_hour_costs_the_full_price(self):
        before = bill("rowing", 4, 3, False)
        self.assertEqual(bill("rowing", 5, 3, False) - before, 400)
        self.assertEqual(bill("rowing", 4, 4, False) - before, 800)

    def test_boat_that_is_back_in_time_has_no_late_fee(self):
        # 2000 + 0 - 1600
        self.assertEqual(bill("rowing", 4, 0, False), 400)

    def test_price_as_large_as_the_deposit_leaves_nothing(self):
        # 2000 + 0 - 2000
        self.assertEqual(bill("sailing", 1, 0, True), 0)

    def test_deposit_larger_than_the_rest_gives_an_amount_below_zero(self):
        # 800 + 0 - 1600
        self.assertEqual(bill("rowing", 1, 0, False), -800)

    def test_all_three_parts_follow_the_table_in_hire(self):
        with mock.patch.dict(HOUR, {"canoe": 500}):
            # 1500 for five hours + 1000 for two late hours - 1000 deposit
            self.assertEqual(bill("canoe", 5, 2, False), 1500)


class BillAsJson(unittest.TestCase):
    def ask(self, question):
        target = io.StringIO()
        answer(io.StringIO(question), target)
        return target.getvalue()

    def test_question_in_the_form_of_the_order(self):
        self.assertEqual(self.ask('{"boat": "rowing", "hours": 4, "late": 3, "member": false}'), "2800\n")

    def test_member_and_other_order_of_the_keys(self):
        self.assertEqual(self.ask('{"member": true, "late": 2, "hours": 5, "boat": "sailing"}'), "8000\n")

    def test_amount_below_zero(self):
        self.assertEqual(self.ask('{"boat": "rowing", "hours": 1, "late": 0, "member": false}'), "-800\n")
