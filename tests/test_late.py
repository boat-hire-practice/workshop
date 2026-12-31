import unittest

from src.late import late


class Late(unittest.TestCase):
    def test_late(self):
        self.assertEqual(late("sailing", 1), 2000)
