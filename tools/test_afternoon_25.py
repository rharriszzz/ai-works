import unittest

from hanoi_counts import count
from heron_five import measure, triangles


class December25Checks(unittest.TestCase):
    def test_shortest_transfers(self):
        table = [(1, 1), (3, 2), (5, 2), (9, 22), (13, 40), (17, 18),
                 (25, 2468), (33, 11698), (41, 11426), (49, 2178), (65, 74056628)]
        for n, row in enumerate(table, 1):
            with self.subTest(n=n):
                self.assertEqual(count(n), row)
        with self.assertRaises(ValueError):
            count(0)

    def test_heron(self):
        self.assertEqual(measure((5, 3, 4)), (12, 6))
        for example in [(3, 3, 4), (6, 8, 10), (1, 1, 2)]:
            with self.assertRaises(ValueError):
                measure(example)
        group = set(triangles())
        self.assertEqual(len(group), 5)
        results = set(map(measure, group))
        self.assertEqual(len(results), 1)
        p, area = results.pop()
        self.assertEqual(p, 238637827161665011563091542896568300869901542218)
        self.assertEqual(len(str(area)), 93)
