"""Offline checks for January 1, 2027, night in New York."""
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction as F
from math import isqrt, log, pi, sin, sqrt
from pathlib import Path
import json
import unittest

import build_calendar
import gaussian_modes as modes
import wave_sources
import zeta_waves as waves

ROOT = Path(__file__).resolve().parents[1]


class JanuaryNight(unittest.TestCase):
    def test_night(self):
        archive = build_calendar.assemble(build_calendar.load('digest'))
        number, = [n for n, a in enumerate(archive['reports'])
                   if a['url'].endswith('/night-2027-01-01.md')]
        items = {i['id']: i for i in archive['items']}
        events = {k: e for k, i in items.items() for e in i['events'] if e['report'] == number}
        self.assertEqual({e['calendarDate'] for e in events.values()}, {'2027-01-01'})
        self.assertEqual(Counter(e['role'] for e in events.values()),
                         dict(recommendations=5, readings=20, updates=6, references=2))
        self.assertIn('13,063,973', events['flt-speedrun']['note'])
        self.assertEqual(items['zeta-waves']['published'], '2027-01-02')
        self.assertEqual(items['BvCTX8GfvL0']['creator'], 'Dirac')
        route = archive['reports'][number]['route']
        self.assertEqual([items[k]['duration'] for k in route], [170, 166, 1022, 60, 464])
        self.assertTrue(all(events[k]['role'] == 'recommendations' for k in route))
        for folder in ['waves', 'modes', 'gaps', 'seven', 'eight']:
            self.assertIn(folder + '/index.html', (ROOT / 'calendar/app.js').read_text())
            self.assertTrue((ROOT / 'calendar' / folder / 'index.html').is_file())

    def test_fermat_judge(self):
        sizes = [13728217, 44098, 166], [13039541, 24266, 166]
        previous, new = map(sum, sizes)
        self.assertEqual((previous, new), (13772481, 13063973))
        self.assertEqual(previous-new, 708508)
        self.assertEqual(round(100*(1-new/previous), 3), 5.144)
        self.assertEqual(previous-new-(139131809-138473462), 50161)

        # The organizer's own target is stricter than the contest rule.
        record, attempt = 35095400, 33333751
        self.assertEqual(record*95//100-attempt, 6879)
        self.assertEqual(record*995//1000-attempt, 1586172)
        self.assertEqual(33335796-attempt, 2045)

    def test_wave_replay(self):
        result = json.loads((ROOT / 'reports/zeta-waves-2027-01-01.json').read_bytes())
        self.assertTrue(result['sandboxed'])
        self.assertEqual(result['judgement'], 'accepted')
        log = result['report']
        for step in ('compare_statements', 'check_axioms'):
            self.assertEqual(log[step]['judgement'], 'success')
        self.assertEqual(set(log['config']['permitted_axioms']),
                         {'Quot.sound', 'propext', 'Classical.choice'})
        names = log['config']['theorem_names']
        self.assertEqual(names[0], 'GaussianFoundations.Main.riemann')
        self.assertEqual(len(set(names)), 7)
        checks = log['kernel_reports']
        self.assertEqual(set(checks), {'Lean default', 'Lean paranoid', 'con-leche',
                                      'con-ron', 'lean4lean', 'nanoda'})
        self.assertTrue(all(c['judgement'] == 'success' for c in checks.values()))
        count = 90636 + 19523 + 1646 + 54 + 3 + 4
        for k in ('con-leche', 'con-ron', 'lean4lean'):
            expected = count - 3 if k == 'lean4lean' else count
            self.assertIn(f'{expected} declarations', checks[k]['output']['proc']['stdout'])

    def test_waves(self):
        zeros = waves.read_data()
        self.assertEqual([sum(z<t for z in zeros) for t in waves.CUTOFFS], [29, 269, 1517, 7830])
        self.assertTrue(all(a < b for a, b in zip(zeros, zeros[1:])))
        self.assertEqual(waves.base(6), None)
        self.assertEqual(waves.base(16), 2)
        self.assertEqual(waves.target(12), 0)
        self.assertAlmostEqual(waves.target(9), log(3)/3)
        self.assertAlmostEqual(waves.target(8, 3*pi), log(2)/sqrt(8)*4/(9*pi**2))
        for x, c, expected in [(8, 0, .242849), (6, 0, -.001913), (9, 0, .363853),
                               (8, 3*pi, .008822)]:
            self.assertAlmostEqual(waves.wave(zeros, 8000, x, c), expected, places=6)
        for filename in ['ZetaWaves.lean', 'ZetaWaves/Defs.lean', 'ZetaWaves/Landau.lean']:
            self.assertEqual(wave_sources.adapt(filename, 'import A\n'), 'import A\n')

    def test_gaussian_discs(self):
        src = (ROOT / 'calendar/modes/mixture.js').read_text()
        data = json.loads(src.removeprefix('const mixture = ').removesuffix(';\n'), parse_float=F)
        pts = [tuple(p) for p in data['centers'][:15]] + modes.means()
        self.assertEqual(modes.generate(pts), src)
        ratios = modes.certify(pts)
        self.assertLess(max(ratios[:15]), F('0.00114'))
        self.assertLess(max(ratios[15:]), F('1.02e-29'))
        with self.assertRaisesRegex(ValueError, 'Overlap'):
            modes.certify(pts[:-1] + [pts[0]])
        with self.assertRaisesRegex(ValueError, 'Curvature|Gradient'):
            modes.certify([(F(0), F(0))] + pts[1:])

    def test_exponential_enclosure(self):
        with localcontext() as ctx:
            ctx.prec = 120
            for x in ['0', '0.0001', '0.5', '2.317', '31.47', '159.999', '160', '500']:
                low, high = modes.neg_exp(F(x))
                y = F((-Decimal(x)).exp())
                self.assertLessEqual(low, y)
                self.assertLessEqual(y, high)

    def test_small_examples(self):
        cells = [(i, (i+k) % 4) for i in range(4) for k in range(2)]
        for coordinate in zip(*[(i, j, (i+j) % 4) for i, j in cells]):
            self.assertEqual(Counter(coordinate), {n: 2 for n in range(4)})
        for j in range(61):
            self.assertAlmostEqual(sin(60*pi*(j/60))**2, 0)
            self.assertAlmostEqual(sin(60*pi*(j/59))**2, sin(pi*j/59)**2)
        primes = [p for p in range(2, 2028) if all(p % j for j in range(2, isqrt(p)+1))]
        runs = []
        for i, start in enumerate(primes):
            total = 0
            for j in range(i, len(primes)):
                total += primes[j]
                if total == 2027:
                    runs.append((start, primes[j], j-i+1))
                if total >= 2027:
                    break
        self.assertEqual(runs, [(29, 139, 25), (101, 173, 15), (2027, 2027, 1)])
        x = F(25, 742)
        self.assertLess(3*x*x-2*x**3, F(1, 300))
        self.assertGreater(x*x, F(1, 881))


if __name__ == '__main__':
    unittest.main()
