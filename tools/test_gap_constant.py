"""Independent checks on the January 1 prime gap calculation."""
from decimal import Decimal, localcontext
from fractions import Fraction as F
from math import comb
import unittest

import gap_constant as gap


class GapBound(unittest.TestCase):
    def test_rounded_enclosures(self):
        parts = gap.integrals()
        self.assertEqual(gap.outward(gap.combine(*parts)), ('3.9406037505', '3.9520563126'))
        self.assertEqual(gap.outward(gap.combine(*parts, reverse=True)),
                         ('4.9411503472', '4.9526029093'))
        for (lo, hi), (inside, upper) in zip(parts, gap.integrals(32)):
            self.assertLessEqual(lo, inside)
            self.assertLessEqual(inside, upper)
            self.assertLessEqual(upper, hi)
        for a, b in [((F(2), F(183, 67)), (0, 1)),
                     ((F(146, 67), F(183, 67)), (0, 1)),
                     ((F(146, 67), F(183, 67)), (F(250, 67), -1))]:
            mid = sum(a)/2
            i = gap.inverse_log(*a, *b, 24)
            l = gap.inverse_log(a[0], mid, *b, 24)
            r = gap.inverse_log(mid, a[1], *b, 24)
            self.assertLessEqual(i[0], l[0]+r[0])
            self.assertLessEqual(l[1]+r[1], i[1])

    def test_log_series_and_buchstab_bound(self):
        with localcontext() as ctx:
            ctx.prec = 100
            for x in [1/gap.CAP, gap.B/gap.A, F(1), F(2), F(183, 134), F(195, 134)]:
                low, high = gap.logarithm(x, 24)
                value = F((Decimal(x.numerator)/Decimal(x.denominator)).ln())
                self.assertLessEqual(low, value)
                self.assertLessEqual(value, high)
        for bad in [F(0), F(1, 2), 1.5]:
            with self.assertRaises(ValueError):
                gap.logarithm(bad, 20)
        with self.assertRaises(ValueError):
            gap.inverse_log(F(2), F(4), F(3), -1, 24)

    def test_cut(self):
        for d, m, k, n, r in [(2, 26, 300, 880, F(1, 30)),
                               (3, 62, 35990, 141890, F(69, 3599)),
                               (4, 113, 6210820, 30720404, F(1896, 141155))]:
            self.assertEqual(gap.blocks(d), m)
            self.assertEqual(comb(m-1, d), k)
            self.assertEqual(gap.denominator(d, m), n)
            cut, bound = gap.cutoff(d, m, n)
            self.assertEqual(cut, r)
            self.assertLess(n*r**d, 1)
            self.assertGreater(bound, F(1, n))
            bad, other = gap.cutoff(d, m, n-1)
            self.assertGreater((n-1)*bad**d, 1)
            self.assertLess(other, F(1, n-1))
        self.assertEqual(gap.cutoff(2, 26, 880)[1], F(89, 78300))
        t = F(20, 593)
        self.assertGreater(3*t**2-2*t**3, F(1, 300))
        self.assertLess(t**2, F(1, 879))


if __name__ == '__main__':
    unittest.main()
