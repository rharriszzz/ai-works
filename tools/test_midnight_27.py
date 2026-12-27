"""Small checks for December 27. Install pycosat for the two-colour test."""
from collections import Counter
from fractions import Fraction as F
from functools import cmp_to_key
from itertools import combinations
import unittest

from horton_counts import counts, turn

# Grenfell, Klopp, Askey, Brisbourne & McStay, Halving fails for convex
# polygons, table 2. Coordinates from https://hexagonmath.org/2612.08913v1
# (CC BY 4.0), omitting indices and weights.
POINTS = [
    (0, 0),
    (4939712943234037, 848411168731531),
    (4939717177491592, 848411624876436),
    (4939727476029372, 848412647084456),
    (4939728856710641, 848413970538207),
    (4939732816070524, 848408434402306),
    (4939732838670166, 848408368437751),
    (4939740624740458, 848415927409071),
    (4939791026218626, 848424308521778),
    (4939794510057031, 848419466870752),
    (4939794621640771, 848419311795153),
    (4939796852685051, 848419704444954),
    (4939796852696737, 848419704428722),
    (4939799358470338, 848419872767683),
    (4939799459082835, 848419791947932),
    (6000000000000000, 0),
    (5060, 4816489167708063),
    (4935173387413052, 854841657388619),
    (4935174021257196, 854840878758936),
    (4948716972468388, 857130471208520),
    (4948716972467957, 857130471208099),
    (4948717650659949, 857131121303932),
    (4948716987852853, 857130473872664),
    (4948787708730195, 857198958265324),
    (4948716982845143, 857130468981109),
    (4948717960319583, 857130638215809),
    (4948788092669388, 857198645039654),
    (4948844988529919, 857152250068712),
    (4948845489951630, 857152730707109),
    (4948846455637662, 857152893942516),
    (5635119332840575, 976016807250708),
    (5999999999998908, 1039214910299410),
]


def hexagons():
    # Root a convex polygon at its leftmost vertex. Its other vertices
    # appear in polar order and every successive turn is positive.
    p = sorted(POINTS)

    def extend(path, remaining):
        if len(path) == 6:
            yield [i + 1 for i in path]  # SAT variables start at one
            return
        for j, i in enumerate(remaining):
            if len(path) < 2 or turn(p[path[-2]], p[path[-1]], p[i]) > 0:
                yield from extend(path + [i], remaining[j+1:])

    for r in range(len(p) - 5):
        order = sorted(range(r+1, len(p)), key=cmp_to_key(
            lambda a, b: -turn(p[r], p[a], p[b])))
        yield from extend([r], order)


def pairings(row):
    # The first column contains one vertical pair or starts two
    # horizontal pairs. For this example no pair can give A two seats.
    if not row:
        yield 0, 0
        return
    for h, s in pairings(row[1:]):
        yield h, s + (2 * row[0] >= 67)
    if len(row) > 1:
        for h, s in pairings(row[2:]):
            yield h + 2, s + 2 * (sum(row[:2]) >= 67)


def worm_area():
    # Section 6.1, https://hexagonmath.org/2612.09032v1 (CC BY 4.0),
    # wearewell124578. Keep the common factor 10^10 in each inequality.
    lines = [
        (8105253091, 5857036138, 10099719019),
        (-3777221168, 9259190043, 594530123),
        (-4191334247, 9079246512, 220298634),
        (-4450421600, 8955096179, 0),
        (-3997717587, -9166147178, -2167344040),
        (-3421530218, -9396442463, -2009845846),
        (-2837818210, -9588888768, -1807431469),
        (-1748798451, -9845897825, -1131596229),
        (0, -10000000000, 0),
    ]

    def cut(i, j, t, offset):
        a, b, c = [t*x + (1-t)*y for x, y in zip(lines[i], lines[j])]
        lines.append((a, b, c-offset))

    for i in (4, 5):
        cut(i, i+1, F(505, 1000), 4910000)
    for i, j in ((4, 9), (9, 5), (5, 10), (10, 6)):
        cut(i, j, F(1, 2), 1500000 if 9 in (i, j) else 1400000)
    vertices = set()
    for (a, b, c), (d, e, f) in combinations(lines, 2):
        det = a*e - b*d
        if det:
            x, y = F(c*e-b*f, det), F(a*f-c*d, det)
            if all(u*x+v*y <= h for u, v, h in lines):
                vertices.add((x, y))
    root = min(vertices)
    rest = sorted(vertices - {root}, key=cmp_to_key(lambda a, b: -turn(root, a, b)))
    return len(vertices), sum(turn(root, a, b) for a, b in zip(rest, rest[1:])) / 2


class MidnightTests(unittest.TestCase):
    def test_polygons(self):
        self.assertEqual(len(POINTS), 32)
        sizes = counts(POINTS)
        self.assertEqual((sizes[6][0], sizes[7][0]), (21833, 0))

    def test_halving(self):
        try:
            import pycosat
        except ImportError:
            self.skipTest("Install pycosat for the two-colour check")
        edges = list(hexagons())
        self.assertEqual(len({tuple(sorted(e)) for e in edges}), 21833)
        # Each hexagon must contain at least one point of each colour.
        clauses = edges + [[-v for v in e] for e in edges]
        self.assertEqual(pycosat.solve(clauses), 'UNSAT')

    def test_districts(self):
        # Chris Ozols, https://hexagonmath.org/2612.09017v1, p. 1.
        maps = list(pairings([5, 55, 30] * 3 + [30]))
        self.assertEqual(len(maps), 89)
        self.assertEqual(Counter(s for h, s in maps if h == 6),
                         dict(enumerate([1, 5, 8, 11, 6, 3, 1])))

    def test_area(self):
        n, area = worm_area()
        self.assertEqual(n, 15)
        self.assertEqual(area * 10**35 // 1, 24367650920848836560515946572895592)


if __name__ == '__main__':
    unittest.main()
