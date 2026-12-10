import unittest


class EmptySumTests(unittest.TestCase):
    def test_empty_input_returns_zero(self):
        self.assertEqual(sum([]), 0)
