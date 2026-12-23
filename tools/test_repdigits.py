import unittest

from repdigits import repdigits, thresholds


class RepdigitTests(unittest.TestCase):
    def test_small_by_list(self):
        self.assertEqual(list(repdigits(22)), list(range(1, 10)) + [11, 22])
        self.assertEqual(list(thresholds(0)), [])
        with self.assertRaises(ValueError):
            list(thresholds(-1))
        # Construct the coins from decimal strings and solve by ordinary
        # minimum coin count, independently of the bitset recurrence.
        costs = [0]
        first = {}
        coins = [m for m in range(1, 2220) if len(set(str(m))) == 1]
        for m in range(1, 2220):
            costs.append(1 + min(costs[m - c] for c in coins if c <= m))
            first.setdefault(costs[-1], m)
        self.assertEqual(first, {k: m for k, m, _ in thresholds(2219)})
        self.assertEqual(list(thresholds(2218))[-1][0], 4)

    def test_first_nine(self):
        rows = list(thresholds(34_000_000))
        self.assertEqual([m for _, m, _ in rows], [1, 10, 21, 320, 2219, 32218,
                                                  332217, 3332216, 33332215])
        for k, m, parts in rows:
            self.assertEqual(len(parts), k)
            self.assertEqual(sum(parts), m)
            self.assertTrue(all(t > 0 and len(set(str(t))) == 1 for t in parts))
            if k >= 5:
                self.assertEqual(3 * m, 10**(k - 1) - 3*k - 3328)
