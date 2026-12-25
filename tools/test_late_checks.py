import unittest
from fractions import Fraction as F
from itertools import combinations

import late_checks as checks


class LateChecks(unittest.TestCase):
    def test_six_bins(self):
        self.assertTrue(checks.replay(6, '11232134543213254321432'))
        self.assertFalse(checks.replay(6, '1123213454321325432143'))
        with self.assertRaises(ValueError):
            checks.replay(6, '6')
        left, right = checks.midpoint(), checks.midpoint(True)
        self.assertEqual((len(left), len(right)), (3302, 3302))
        self.assertTrue(left.isdisjoint(right))

    def test_projection(self):
        expected = {(0, 0): F(1, 8), (0, 1): F(1, 4),
                    (1, 0): F(1, 4), (1, 1): F(3, 8)}
        for special in (4, 5):
            law = checks.switch_law(special)
            self.assertEqual(sum(law.values()), 1)
            for pair in combinations(range(1, 6), 2):
                self.assertEqual(checks.pair_counts(law, *pair), expected)

    def test_walk(self):
        self.assertEqual(checks.diffusion(F(1, 100)), F(1, 402))
        self.assertEqual(checks.diffusion(F(99, 100)), F(99, 598))
