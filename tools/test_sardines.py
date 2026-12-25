import unittest

from sardines import START, census, tick, trace


class SardineTests(unittest.TestCase):
    def test_rule(self):
        for n in range(3, 9):
            for x in range(1 << n):
                row = [int(c) for c in format(x, f'0{n}b')]
                expected = [0] * n
                for i, fish in enumerate(row):
                    k = row[i-1] + row[(i+1) % n]
                    if k == 0:
                        expected[i] = 1
                    elif fish:
                        expected[i-1 if k == 1 else (i+1) % n] = 1
                self.assertEqual(tick(x, n), int(''.join(map(str, expected)), 2))

    def test_rotation(self):
        self.assertEqual(trace(START), ((43, 7), 817))
        self.assertEqual(trace('11111'), ((1, 0), 1))
        self.assertEqual(trace('00000'), (None, None))

    def test_basin(self):
        periods, basins = census(19)
        self.assertEqual(sum(periods.values()), 219)
        self.assertEqual(sum(p * c for p, c in periods.items()), 1521)
        self.assertEqual(basins[817], 477679)
        self.assertEqual(sum(basins.values()), 2**19)
