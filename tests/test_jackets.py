import unittest

from src.jackets import jackets


class Jackets(unittest.TestCase):
    def test_three(self):
        self.assertEqual(jackets(2, 1), 750)

    def test_none(self):
        self.assertEqual(jackets(0, 0), 0)
