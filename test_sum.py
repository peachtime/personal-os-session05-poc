import unittest


class SumTests(unittest.TestCase):
    def test_two_integers(self):
        self.assertEqual(sum([2, 3]), 5)
