import json
import unittest

from src.hire import JOBS, deposit


class Deposit(unittest.TestCase):
    def test_two_full_hours_without_membership(self):
        self.assertEqual(deposit("rowing", False), 1600)
        self.assertEqual(deposit("sailing", False), 4000)

    def test_members_pay_half(self):
        self.assertEqual(deposit("rowing", True), 800)
        self.assertEqual(deposit("sailing", True), 2000)


class DepositJob(unittest.TestCase):
    def answer(self, question):
        asked = json.loads(question)
        return json.dumps(JOBS[asked["job"]](*asked["with"]))

    def test_job_answers_in_whole_cents(self):
        self.assertEqual(self.answer('{"job": "deposit", "with": ["sailing", false]}'), "4000")
        self.assertEqual(self.answer('{"job": "deposit", "with": ["rowing", true]}'), "800")

    def test_price_job_still_answers(self):
        self.assertEqual(self.answer('{"job": "price", "with": ["rowing", 3]}'), "1600")
