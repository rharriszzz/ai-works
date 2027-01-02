"""January 1 evening checks that use no network access."""
from itertools import combinations
import json
from math import gcd, pi
from pathlib import Path
import shutil
import subprocess
import unittest

import fermat_speedrun as speedrun
import g2_orbits
from tables_781 import audit, split, tables

ROOT = Path(__file__).resolve().parents[1]


class JanuaryLateChecks(unittest.TestCase):
    def test_instruction_count(self):
        for alias in ('AVSagents', 'AVScodex', 'Andrew Sutherland'):
            self.assertEqual(speedrun.display_name(alias), 'Andrew Sutherland')
        self.assertEqual(speedrun.display_name('Deicyde'), 'Deicyde')
        rows = speedrun.january1(speedrun.embedded(speedrun.PAGE.read_text(encoding='utf8')))
        dec = speedrun.december(rows)
        self.assertEqual((len(dec), len(rows)), (99, 100))
        self.assertEqual(speedrun.audit(rows, jan1=True), speedrun.audit(dec, dec31=True))
        small, fast = speedrun.audit(rows, jan1=True)
        self.assertEqual(fast['bytes'] - small['bytes'], 1163933)
        self.assertEqual(round(small['cost'] / fast['cost'], 1), 57.2)
        data = json.loads((ROOT / 'reports/fermat-sizes-2027-01-01.json').read_text())
        hashes = {p['sha256']: p for p in rows}
        previous, current = (hashes[data[tag]['export']] for tag in ('main-0037', 'main-0038'))
        original, = [p for p in rows if any(t == 'main-0000' for t, _, _ in p['records'])]
        self.assertEqual(current['cost'] - previous['cost'], 864844243187)
        self.assertEqual(current['bytes'], data['main-0038']['total']['score'])
        self.assertEqual(round(100 * (current['cost'] / previous['cost'] - 1), 2), 22.23)
        self.assertEqual(round(100 * (current['cost'] / original['cost'] - 1), 2), 4.94)
        self.assertEqual(round(100 * (1 - current['bytes'] / original['bytes']), 2), 32.34)
        for field, rank in [('bytes', 21), ('cost', 90)]:
            self.assertEqual(1 + sum(p[field] < current[field] for p in rows), rank)

    def test_two_classes(self):
        counts, signs = g2_orbits.verify()
        self.assertEqual(sum(counts.values()), 54)
        self.assertEqual(signs, [1, -1])
        self.assertEqual(sum(v for (n, _), v in counts.items() if n == 3), 9)
        self.assertEqual(counts[3, 3], 2)

    @unittest.skipUnless(shutil.which('node'), 'Requires Node for the browser calculation')
    def test_displayed_classes(self):
        data = json.loads(subprocess.check_output(
            ['node', str(ROOT / 'tools/test_eight.js'), '--json']))
        self.assertEqual(len(data), 54 * 16)
        lookup = {}
        labels = set()
        roots = set(g2_orbits.roots())
        for cols, label in data:
            pair = tuple(zip(*cols))
            if label not in labels:
                labels.add(label)
                group = g2_orbits.class_of(pair)
                for a, b in group:
                    self.assertIn(a, roots)
                    self.assertIn(b, roots)
                    self.assertEqual(g2_orbits.dot(a, b), -4)
                self.assertTrue(group.isdisjoint(lookup))
                lookup.update(dict.fromkeys(group, label))
            self.assertEqual(lookup[pair], label)
        self.assertEqual((len(labels), len(lookup)), (54, 13440))

    def test_scores(self):
        data = json.loads((ROOT / 'reports/fermat-sizes-2027-01-01.json').read_text())
        old, new = (data['main-0037'], data['main-0038'])
        self.assertEqual(old['table'], new['table'])
        self.assertEqual(old['librarySha256'], new['librarySha256'])
        self.assertEqual(old['library'], new['library'])
        self.assertEqual(new['library']['closure'], 94593)
        for case in (old, new):
            for field in case['proof']:
                self.assertEqual(case['total'][field] + case['shared'][field],
                                 case['proof'][field] + case['library'][field])
            for section in ('total', 'shared', 'library', 'proof'):
                row = case[section]
                self.assertEqual(row['score'], row['declBytes'] + row['exprBytes'] + row['levelBytes'])
        self.assertEqual(old['shared']['exprBytes'] - new['shared']['exprBytes'], 50161)
        self.assertEqual(old['shared']['expressions'] - new['shared']['expressions'], 5561)
        self.assertEqual(new['proof']['score'], 13063973)
        proposed = data['submission-119']
        self.assertTrue(proposed['accepted'] and proposed['baseTable']['pinned'])
        self.assertEqual(proposed['baseTable']['sha256'], new['table'])
        self.assertEqual(proposed['total']['score'], 33333751)
        self.assertEqual(proposed['total']['closure'], 9131)

    def test_seating(self):
        n = 0
        for v, mask, profile in [(445, 0, {7: 4320, 13: 1, 37: 12}),
                                 (451, 0, {7: 4320, 19: 1, 49: 9}),
                                 (451, 511, {7: 4824, 19: 1}),
                                 (781, 0, {7: 8784, 13: 1525, 49: 1}),
                                 (781, 1, {7: 8840, 13: 1525})]:
            groups = list(split(tables(v), mask))
            self.assertEqual(audit(v, groups), profile)
            n += sum(len(t)*(len(t)-1)//2 for t in groups)
        self.assertEqual(n, 910920)

    def test_partial_choices(self):
        base = list(tables(451))
        for k in range(10):
            group = list(split(base, (1 << k)-1))
            self.assertEqual(len(group), 4330+55*k)
            self.assertEqual(sum(432 in t for t in group), 10+7*k)
            self.assertEqual(audit(451, group).get(49, 0), 9-k)
            if k:
                matched, = (t for t in group if 0 in t and 432 in t)
                self.assertEqual(matched, (0, 8, 16, 24, 32, 40, 432))
        # All nine switches preserve exactly the pair set of that one table.
        for table in (g for g in base if len(g) == 49):
            pairs = [p for t in split([table], 1) for p in combinations(t, 2)]
            self.assertEqual(sorted(pairs), list(combinations(table, 2)))
        for bad in [base[:-1], base+[base[0]], [(0,)*7], [(0,1,2,3,4,5,451)]]:
            with self.assertRaises(ValueError):
                audit(451, bad)

    def test_numbers(self):
        for k in (12317783, 206384837):
            self.assertEqual(gcd(k, 35), 1)
            self.assertEqual(sum(pow(a, k, k) for a in range(2, 9)), 4*k)
        self.assertEqual([pow(a, 12317783, 12317783) for a in range(2, 9)],
                         [7885320, 416419, 12174765, 4021096, 8701421, 4145306, 11926805])
        self.assertEqual(round((8+2*pi)/(8+pi), 3), 1.282)
        self.assertEqual(round((8+4*pi)/(12+2*pi), 3), 1.125)


if __name__ == '__main__':
    unittest.main()
