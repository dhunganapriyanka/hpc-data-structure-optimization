import unittest
from baseline import linear_search
from optimized import build_index, indexed_search


class SearchTests(unittest.TestCase):
    def test_existing(self):
        records = [(7, 0.0), (10, 1.5), (13, 2.0)]
        for key, value in records:
            self.assertEqual(linear_search(records, key), value)
            self.assertEqual(indexed_search(build_index(records), key), value)

    def test_missing(self):
        records = [(7, 1.0)]
        self.assertIsNone(linear_search(records, -1))
        self.assertIsNone(indexed_search(build_index(records), -1))

    def test_empty(self):
        self.assertIsNone(linear_search([], 7))
        self.assertIsNone(indexed_search(build_index([]), 7))


if __name__ == '__main__':
    unittest.main(verbosity=2)
