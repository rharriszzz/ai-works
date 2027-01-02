"""Offline checks for the January 2 morning report."""
from decimal import Decimal
import json
from pathlib import Path
import unittest

import build_calendar as calendar
import fermat_speedrun as speedrun
import kissing_checks
import paw

ROOT = Path(__file__).resolve().parents[1]


def evidence(day):
    return json.loads((ROOT / f'reports/fermat-sizes-2027-01-{day:02}.json').read_text())


class MorningChecks(unittest.TestCase):
    def test_fermat_revision(self):
        draft = evidence(1)['submission-119']
        final = evidence(2)['axioms-0035']
        for field in ('tool', 'baseTable', 'root', 'axioms'):
            self.assertEqual(draft[field], final[field])
        self.assertEqual(set(final['axioms']), {'propext', 'Quot.sound', 'Classical.choice'})
        self.assertTrue(final['accepted'] and final['root']['typeIsStatement'])
        self.assertEqual(final['root']['name'], 'fermatLastTheorem')
        diff = {k: value - draft['total'][k] for k, value in final['total'].items()}
        self.assertEqual(diff, dict(closure=309, expressions=-832, levels=0,
                                    declBytes=4017, exprBytes=-3553, levelBytes=0, score=464))
        self.assertEqual(diff['score'], sum(diff[k] for k in diff if k.endswith('Bytes')))
        rows = speedrun.embedded(speedrun.PAGE.read_text())
        small, fast = speedrun.audit(rows)
        before, prior_fast = speedrun.audit(speedrun.january1(rows), jan1=True)
        self.assertEqual(prior_fast, fast)
        self.assertEqual(small['sha256'], final['export']['sha256'])
        self.assertEqual(small['bytes'], final['total']['score'])
        self.assertEqual(before['bytes'] - small['bytes'], 1_761_185)
        self.assertEqual(before['bytes'] * 95 - small['bytes'] * 100, 641_500)
        self.assertEqual(before['cost'] - small['cost'], 2_367_116_876_383)
        self.assertEqual(round(100 * (1 - small['cost'] / before['cost']), 2), 17.38)
        self.assertEqual(round(small['cost'] / fast['cost'], 2), 47.26)

    def test_line_exports(self):
        checks = evidence(2)['localKernelChecks']
        for tag, number, declarations in (('lines-0005', 102, 114036), ('lines-0006', 104, 118990)):
            result = checks[tag]
            self.assertEqual((result['entry'], result['declarations']), (number, declarations))
            self.assertEqual(result['acceptances'],
                             ['leanchecker', 'con-ron --verified', 'con-leche --verified'])
        self.assertNotEqual(checks['lines-0005']['export'], checks['lines-0006']['export'])

    def test_paw(self):
        self.assertEqual(paw.verify(), (20475, 840, 10524877143252, 10524877143256))

    def test_decimal_coordinates_are_exact(self):
        self.assertEqual(kissing_checks.row12('2.5e-2 -3.25 1.5 ' + '0 ' * 9),
                         (1, -130, 60) + (0,) * 9)
        self.assertEqual(kissing_checks.row12('1e-400 1 ' + '0 ' * 10),
                         (1, 10**400) + (0,) * 10)
        with self.assertRaises(ValueError):
            kissing_checks.row12('0 ' * 11)

    def test_quadratic_angles(self):
        radical = Decimal(2).sqrt()
        for a in range(-36, 37):
            for b in range(-36, 37):
                value = a + b * radical - 18
                self.assertEqual(kissing_checks.angle11(a, b), (value > 0) - (value < 0), (a, b))

    def test_morning_route(self):
        ledger = calendar.load('digest')
        path = 'reports/morning-2027-01-02.md'
        report, = (r for r in ledger['reports'] if r['path'] == path)
        self.assertEqual(report['date'], '2027-01-02')
        self.assertEqual([len(report[k]) for k in ('readings', 'recommendations', 'updates', 'references')],
                         [18, 5, 6, 2])
        self.assertEqual(report['route'], report['recommendations'])
        data = calendar.assemble(ledger)
        videos = {w['id']: w for w in data['items']}
        self.assertEqual(sum(videos[key]['duration'] for key in report['route']), 2000)
        self.assertIn('#route=' + Path(path).stem, (ROOT / path).read_text())
        source, = (r for r in data['reports'] if r['url'].endswith('/' + path))
        self.assertEqual(source['route'], report['route'])


if __name__ == '__main__':
    unittest.main()
