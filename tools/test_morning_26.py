"""Small independent checks for the December 26 morning report."""
import json
from collections import Counter
from itertools import permutations
from pathlib import Path
import re
import unittest


class MorningTest(unittest.TestCase):
    def test_pattern_scores(self):
        page = Path(__file__).resolve().parents[1] / 'calendar/drums/index.html'
        scores = json.loads(re.search(r'id="scores">(.+?)</script>', page.read_text()).group(1))
        self.assertEqual(len(scores), 40)
        for column in zip(*scores):
            self.assertEqual(len(set(column)), 40)
        ranks = [{r[0]: i for i, r in enumerate(sorted(scores, key=lambda row: row[k]), 1)}
                 for k in (1, 2)]
        people, model = ranks
        self.assertEqual((people['04_JohR_2'], model['04_JohR_2']), (4, 40))
        self.assertEqual((people['37_StuC_4'], model['37_StuC_4']), (37, 6))
        distance = sum((people[key] - model[key])**2 for key in people)
        self.assertAlmostEqual(1 - 6 * distance / (40 * (40**2 - 1)), 0.287242026, places=8)

    def test_rankings(self):
        # Xianran Ba, Hexagon 2612.08492v1, p. 1. Preserve leading zeros.
        rows = """0618423795 2538176094 7645208193
                  0734218965 2963501874 7905812364
                  0943817625 5418967302 8605324971
                  1305967248 5437961802 8724305691
                  1324697058 6738159420 8934520671
                  1450276938 6924810573 9271850463""".split()
        digits = '0123456789'
        self.assertEqual(len(rows), 18)
        for row in rows:
            self.assertEqual(sorted(row), list(digits))
        for a, b in permutations(digits, 2):
            self.assertEqual(sum(r.index(a) < r.index(b) for r in rows), 9)
        counts = {a+b+c: sum(r.index(a) < r.index(b) < r.index(c) for r in rows)
                  for a, b, c in permutations(digits, 3)}
        self.assertEqual(Counter(counts.values()), {2: 12, 3: 696, 4: 12})
        self.assertEqual(sum((n-3)**2 for n in counts.values()), 24)


if __name__ == '__main__':
    unittest.main()
