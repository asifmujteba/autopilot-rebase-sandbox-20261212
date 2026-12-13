import unittest

from sample import label


class LabelTest(unittest.TestCase):
    def test_integer(self):
        self.assertEqual(label(7), "value: 7")
