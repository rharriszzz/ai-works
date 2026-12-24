"""Compare the transfer count with direct colourings and the published table."""
from itertools import product
import unittest

from ring_colorings import counts


class RingColoringTest(unittest.TestCase):
    def test_cycle(self):
        for q in (3, 4, 5):
            self.assertEqual(next(counts(q)), (q - 1)**9 - (q - 1))

    def test_direct(self):
        # Draw edges from the lower row, independently of the extension code.
        edges = [(i + w, (i + 1) % 3 + w) for i in range(3) for w in (0, 3)]
        edges += [(i, 3 + (i - j) % 3) for i in range(3) for j in (0, 1)]
        for q in (3, 4, 5):
            direct = sum(all(r[i] != r[j] for i, j in edges)
                         for r in product(range(q), repeat=6))
            self.assertEqual(list(counts(q, 2, 3))[-1], direct)

    def test_welsh(self):
        rows = list(zip(*(counts(q) for q in (3, 4, 5))))
        self.assertEqual(rows[6], (6, 4607215512576, 3559842014097289804069740))
        self.assertEqual(rows[7], (6, 153689005667328, 5572530557509663537741260780))
        self.assertEqual([n for n, (a, b, c) in enumerate(rows, 1) if a*c > b*b], [7, 8])
