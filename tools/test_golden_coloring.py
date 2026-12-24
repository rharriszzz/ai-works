"""Checks for exact arithmetic and counting at 3 + phi."""
import unittest

from golden_coloring import bound, chromatic, positive, stacked, times


class GoldenTest(unittest.TestCase):
    def test_exact_sign(self):
        self.assertEqual(times((0, 1), (0, 1)), (1, 1))
        self.assertFalse(positive((0, 0)))
        self.assertTrue(positive((-8, 5)))
        self.assertFalse(positive((8, -5)))
        self.assertTrue(positive((13, -8)))
        self.assertFalse(positive((-13, 8)))

    def test_equality(self):
        tetrahedron = {u: set(range(4)) - {u} for u in range(4)}
        self.assertEqual(chromatic(tetrahedron), bound(4))
        self.assertTrue(stacked(tetrahedron))

    def test_cycle(self):
        square = {i: {(i+1) % 4, (i-1) % 4} for i in range(4)}
        # P(C4,q) = (q-1)^4 + (q-1).
        squared = times((2, 1), (2, 1))
        a, b = times(squared, squared)
        self.assertEqual(chromatic(square), (a+2, b+1))
        self.assertFalse(stacked(square))
