"""Independent small cases for the December 31 evening digest."""
from itertools import combinations
import json
from math import dist
from pathlib import Path
import unittest

import cluster13
import evening_31
import fang_31
import flatten
import magnet_screen
import skills_batches
import tables_337


class EveningChecks(unittest.TestCase):
    def test_flatten_moves(self):
        # Check omissions and duplicates as well as the legality of generated plays.
        for n in range(1, 15):
            boards = list(flatten.partitions(n))
            for start in boards:
                expected = [end for end in boards if flatten.legal(start, end)]
                self.assertCountEqual(flatten.moves(start), expected, start)
        self.assertEqual(flatten.verify(16), (914, 11980))
        options = list(flatten.moves((11, 3, 3)))
        self.assertEqual(len(options), 3)
        self.assertEqual(list(filter(flatten.losing, options)), [(5, 3, 3, 3, 3)])

    def test_cutoffs(self):
        self.assertEqual(list(flatten.counts(17))[4], (5, 47, 2))
        sizes = list(flatten.counts(100))
        self.assertEqual(sum(x for _, x, _ in sizes), 190569292)
        self.assertEqual(sum(x for _, _, x in sizes), 237)
        with self.assertRaises(ValueError):
            flatten.cutoffs(0)

    def test_shell(self):
        cluster13.check()
        def distances(delta, turn):
            return [dist(a, b) for a, b in combinations(cluster13.points(delta, turn), 2)]
        original = distances(0, True)
        self.assertEqual(len(original), 78)
        for turn, count in [(True, 25), (False, 78)]:
            changed = distances(.02, turn)
            self.assertEqual(sum(abs(a-b) > 1e-10 for a, b in zip(original, changed)), count)
        self.assertEqual(round(float(cluster13.RADIAL/cluster13.TWIST), 2), 5.33)

    def test_magnets(self):
        file = Path(__file__).resolve().parents[1]/'calendar'/'magnets'/'index.html'
        data = json.loads(file.read_text().split('const data=', 1)[1].split(';', 1)[0])
        points = data['points']
        self.assertEqual(len({p['name'] for p in points}), 36)
        self.assertEqual({p['name'] for p in points if p['series']}, magnet_screen.SERIES)
        for e, count in [(40, 13), (20, 7)]:
            passing = magnet_screen.passing(data, e, data['threshold'])
            self.assertEqual(len(passing), count)
            if e == 40:
                self.assertEqual(len(set(passing) - magnet_screen.SERIES), 8)
                self.assertTrue(all(p['relaxed'] <= e for p in points if p['name'] in passing))

    def test_cyclic_design(self):
        t = tables_337
        blocks = [t.shift(r, s) for r in t.rows() for s in range(337)]
        self.assertEqual(t.audit(337, blocks), 2022)
        self.assertEqual(t.table(31, 62), (27, 31, 54, 62, 197, 226, 304, 322))
        self.assertEqual(t.table(62, 31), t.table(31, 62))
        with self.assertRaises(ValueError):
            t.audit(337, blocks[1:])
        with self.assertRaises(ValueError):
            t.audit(337, blocks + blocks[:1])
        with self.assertRaises(ValueError):
            t.table(0, 0)

    def test_two_answer_formats(self):
        expected = [('1', 'one'), ('2', 'two')]
        good = '1. first, so 1: one.\n2. second, so 2: two.'
        self.assertTrue(skills_batches.installed_ok(expected, good))
        self.assertFalse(skills_batches.installed_ok(expected[::-1], good))
        public = '<think>1: one\n2: two</think>\nResults\n- 2: two\n- 1: One'
        self.assertTrue(skills_batches.public_ok(expected, public))
        self.assertFalse(skills_batches.public_ok(expected, public.rsplit('\n', 1)[0]))
        self.assertFalse(skills_batches.public_ok(expected, '<think>\n1: one\n2: two'))
        cases = [(True, False, True, False), (True, True, True, True)]
        self.assertEqual(skills_batches.summary(cases),
                         dict(pairs=2, installed=2, public=1, cut=2, long=1, ceiling=2))

    def test_search_and_cake(self):
        for p, expected in [(.5, 6.828427), (.75, 7.599402), (1., 9.)]:
            self.assertAlmostEqual(fang_31.strategy(p)[2], expected, places=6)
            self.assertAlmostEqual(max(fang_31.walk(p)), expected, places=6)
        choice, price = fang_31.cake(1_000_000)
        self.assertEqual(choice, (1000, 999, 999))
        self.assertEqual(price*2_000_000, 1_001_999_999)

    def test_paper_examples(self):
        for n, count in [(9, 4), (10, 1), (11, 0)]:
            self.assertEqual([k for _, k in evening_31.obstruction(n)], [0]*count)
        self.assertEqual(evening_31.pairings([90]*4, [180, 180]), 3)
        for p, a, b in [(7, 10, 9), (13, -35, 18)]:
            self.assertEqual(evening_31.hecke(p), {(a, s*b, (1, -2*a, p**3)) for s in (1, -1)})
        self.assertFalse(evening_31.hecke(2))
        mean, power = evening_31.cauchy()
        self.assertAlmostEqual(abs(mean)**2, .5)
        self.assertAlmostEqual(power, 1)
        self.assertEqual(int(evening_31.extra_digits()), 30102999)


if __name__ == '__main__':
    unittest.main()
