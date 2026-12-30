"""Local regression tests for the two December 30 evening checks."""
from collections import Counter
from itertools import groupby, product
from math import comb, prod
import unittest

from gln_imports import reach
from necklace import BLUE, EXAMPLE, RED, count, values


class EveningChecks(unittest.TestCase):
    def test_shared_import(self):
        # Removing a direct edge preserves files also reached via another path.
        nodes = {k: {"local_imports": v} for k, v in
                 {"a": "bc", "b": "de", "c": "e", "d": "", "e": ""}.items()}
        self.assertEqual(reach(nodes, "a", ("a", "b")), set("ace"))

    def test_witness(self):
        self.assertEqual([i for i in range(1, len(EXAMPLE)) if EXAMPLE[i-1] != EXAMPLE[i]],
                         [3, 9, 11, 17, 24, 25, 31])
        for half in [EXAMPLE[:18], EXAMPLE[18:]]:
            self.assertEqual(Counter(half), dict.fromkeys("XYZ", 6))
        self.assertEqual(values(EXAMPLE, RED + BLUE), ((222, 212, 260), (50, 50, 50)))

    def test_two_bead_exchange(self):
        six = "XXXXYYYYYYXXZZZZZZ" + "ZZZXXXXXXYYYYYYZZZ"
        seven = list(six)
        seven[9], seven[11] = seven[11], seven[9]
        for word, cuts, totals, gap in [(six, 6, (221, 262, 211), 1),
                                        (seven, 7, (233, 250, 211), -11)]:
            self.assertEqual(sum(x != y for x, y in zip(word, word[1:])), cuts)
            for half in [word[:18], word[18:]]:
                self.assertEqual(Counter(half), dict.fromkeys("XYZ", 6))
            t, m = values(word, RED + BLUE)
            self.assertEqual(t, totals)
            self.assertEqual(max(x-y for x, y in zip(t, m)) - min(t), gap)

    def test_counts(self):
        # Independently count the quota-respecting assignments. Choose the
        # sequence of owners, then compose each quota of six into positive runs.
        halves = Counter()
        for runs in range(3, 7):
            for ids in product("XYZ", repeat=runs):
                if len(set(ids)) < 3 or sum(1 for _ in groupby(ids)) < runs:
                    continue
                halves[runs-1] += prod(comb(5, ids.count(x)-1) for x in "XYZ")
        expected = Counter()
        for i, a in halves.items():
            for j, b in halves.items():
                # Exactly one third agree at the red-blue boundary.
                expected[i+j] += a*b//3
                expected[i+j+1] += 2*a*b//3
        actual = count()
        self.assertEqual([row[1] for row in actual], [expected[c] for c in range(4, 8)])
        self.assertEqual(actual, [(4, 12, 0, 192), (5, 384, 0, 94),
                                  (6, 7260, 0, 1), (7, 97680, 858, -20)])
