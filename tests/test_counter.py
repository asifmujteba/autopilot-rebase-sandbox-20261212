import unittest

from counter import advance


class CounterTest(unittest.TestCase):
    def test_next_value(self):
        self.assertEqual(advance(6), 7)
