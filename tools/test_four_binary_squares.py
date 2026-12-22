"""Check the counting routines against small, directly enumerated tuples."""
from collections import Counter
from itertools import product
import unittest

from four_binary_squares import exceptional, ordered_counts, squares


class BinarySquares(unittest.TestCase):
    def test_direct(self):
        limit = 400
        widths = {int(f'{x:b}' * 2, 2): x.bit_length() for x in range(32)
                  if int(f'{x:b}' * 2, 2) <= limit}
        self.assertEqual(list(squares(limit)), list(widths))
        counts, special = Counter(), Counter()
        for terms in product(widths, repeat=4):
            n = sum(terms)
            counts[n] += 1
            sizes = [widths[t] for t in terms]
            if sizes.count(max(sizes)) >= 3:
                special[n] += 1
        ns = range(limit + 1)
        self.assertEqual(ordered_counts(ns), [counts[n] for n in ns])
        self.assertEqual([exceptional(n) for n in ns], [special[n] for n in ns])

    def test_published_example(self):
        n = 3_148_800
        self.assertEqual(ordered_counts([n - 1, n, n + 1]), [603060, 90286915, 611484])
        self.assertEqual([exceptional(x) for x in (n - 1, n, n + 1)], [0, 89476611, 0])


if __name__ == '__main__':
    unittest.main()
