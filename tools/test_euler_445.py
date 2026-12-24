"""Compare the weighted-square grouping with direct enumeration."""
from itertools import product
import unittest

from euler_445 import failures


class EulerTest(unittest.TestCase):
    def test_small_primes(self):
        for p, expected in [(2, 1), (3, 6), (5, 16), (7, 0), (11, 0)]:
            nonzero = range(1, p)
            triples = list(product(nonzero, repeat=3))
            def works(a, b, c):
                return any((a*x*x + b*y*y + c*z*z) % p == 0 for x, y, z in triples)
            with self.subTest(p=p):
                self.assertEqual(sum(not works(*t) for t in triples), expected)
                self.assertEqual(failures(p), expected)
