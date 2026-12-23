import unittest

from cube_tours import coverage, edge, matchings, tours


class CubeTests(unittest.TestCase):
    def test_all_small_cubes(self):
        for n, expected in [(2, (1, 7, 1)), (3, (6, 108, 1)), (4, (1344, 41025, 5))]:
            count, hist = coverage(n)
            self.assertEqual((count, sum(hist.values()), min(hist)), expected)
            # Each edge contributes twice to the sum of the vertex degrees.
            cases = list(matchings(set(range(1 << n)), n))
            self.assertEqual(len(cases), len(set(cases)))
            self.assertEqual(sum(len(m) == 1 for m in cases), n * (1 << (n - 1)))
            self.assertTrue(all(len(set().union(*m)) == 2 * len(m) for m in cases))
            cycles = list(tours(n))
            self.assertEqual(len(set(cycles)), count)
            for path in cycles:
                self.assertEqual(set(path), set(range(1 << n)))
                self.assertEqual(len(path), 1 << n)
                for u, v in zip(path, path[1:] + (0,)):
                    self.assertEqual((u ^ v).bit_count(), 1)

    def test_puzzle(self):
        required = {(0, 1), (2, 3), (4, 6), (5, 7)}
        solutions = [p for p in tours(3)
                     if required <= {edge(u, v) for u, v in zip(p, p[1:] + (0,))}]
        self.assertEqual(solutions, [(0, 1, 5, 7, 3, 2, 6, 4)])
