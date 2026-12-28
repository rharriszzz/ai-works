"""Small independent calculations for the December 28 report."""
import cmath
from itertools import product
from math import cos, radians
import unittest


class December28(unittest.TestCase):
    def test_cycle_term(self):
        # He & Jian, p. 22. Each upper off-diagonal entry is a negative
        # unit phasor. Evaluate the determinant by expanding the first row.
        for a, b, c in product(map(radians, range(0, 360, 30)), repeat=3):
            x, y, z = (-cmath.exp(1j * angle) for angle in (a, b, c))
            for t in (-2, -0.3, 0, 1, 2):
                det = (t * (t*t - y*y.conjugate())
                       - x * (x.conjugate()*t - y*z.conjugate())
                       + z * (x.conjugate()*y.conjugate() - t*z.conjugate()))
                self.assertAlmostEqual(det, t**3 - 3*t - 2*cos(a+b-c))

    def test_attention(self):
        # Hundredths as integers. All three minors of the opening display.
        a, b, c = 60, 20, 20
        d, e, f = 30, 10, 60
        self.assertEqual((a*e-b*d, a*f-c*d, b*f-c*e), (0, 3000, 1000))

    def test_binary_words(self):
        # Every nonempty word is a power of its shortest repeating block.
        counts = {}
        for n in range(1, 15):
            shorter = [d for d in range(1, n) if n % d == 0]
            counts[n] = 2**n - sum(counts[d] for d in shorter)
            direct = sum(all(w[:d] * (n//d) != w for d in shorter)
                         for w in product('AB', repeat=n))
            self.assertEqual(direct, counts[n])
        self.assertEqual(counts[6], 54)
        self.assertEqual(counts[14], 16254)


if __name__ == '__main__':
    unittest.main()
