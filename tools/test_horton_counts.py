"""Check the two polygon counters and a direct small example."""
import json
from itertools import combinations
from math import comb
from pathlib import Path
import shutil
import subprocess
import unittest

from horton_counts import counts, horton, turn


class HortonTest(unittest.TestCase):
    def test_direct_check(self):
        # In general position, a set is convex if no marked point is in
        # a triangle of the others. Empty means no other point is inside.
        points = horton(12)
        inside = {}
        for a, b, c in combinations(points, 3):
            inside[a, b, c] = {p for p in points if
                               all(turn(u, v, p)*turn(a, b, c) > 0
                                   for u, v in [(a, b), (b, c), (c, a)])}
        for k, pair in counts(points).items():
            values = [0, 0]
            for subset in combinations(points, k):
                contained = set().union(*(inside[t] for t in combinations(subset, 3)))
                values[0] += contained.isdisjoint(subset)
                values[1] += not contained
            self.assertEqual(pair, values)

    def test_sixty_three(self):
        result = counts(horton(63))
        self.assertEqual(result[3][0], comb(63, 3))
        self.assertEqual(result[6], [11002632, 990])
        self.assertEqual(result[7], [28326582, 0])

    @unittest.skipUnless(shutil.which('node'), 'Browser counter check needs Node')
    def test_opposite_chains(self):
        path = Path(__file__).resolve().parents[1] / 'calendar/empty/index.html'
        source = path.read_text().split('<script>')[1].split('function icon')[0]
        sizes = [7, 8, 12, 16, 30, 48, 60, 63]
        code = source + f'console.log(JSON.stringify({sizes}.map(polygons)))'
        rows = json.loads(subprocess.check_output(['node', '-e', code]))
        for n, results in zip(sizes, rows, strict=True):
            self.assertEqual(results[3:], list(counts(horton(n)).values()))
