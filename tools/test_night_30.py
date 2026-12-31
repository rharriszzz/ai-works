from collections import Counter
from hashlib import sha256
from io import BytesIO
from itertools import combinations
import unittest
from zipfile import ZipFile

from dft_receipts import AXIOMS, audit_logs, target
from forest267 import (adjacency, assemble, components, connected_after_four,
                       connector_state, rim_profiles, sphere)


class ForestChecks(unittest.TestCase):
    def test_published_graph(self):
        edges, witness = assemble()
        graph = adjacency(edges)
        self.assertEqual((len(graph), len(edges), sphere(graph)), (267, 795, 530))
        raw = ''.join(f'{a} {b}\n' for a, b in edges).encode()
        self.assertEqual(sha256(raw).hexdigest(),
                         '779a5fca738cffbbb7afc9cca8f9c4614ebcebaea350a626c35cff7f71425bb3')
        self.assertTrue(connected_after_four(graph))
        sizes = sorted(map(len, components(graph, witness)))
        self.assertEqual(sizes, [22, 22, 89])
        self.assertEqual(sum(u in witness and v in witness for u, v in edges), 130)

    def test_connectivity_edge_cases(self):
        self.assertTrue(connected_after_four(adjacency(combinations(range(6), 2))))
        self.assertFalse(connected_after_four(adjacency(combinations(range(5), 2))))
        with self.assertRaises(ValueError):
            adjacency([(1, 2), (2, 1)])

    def test_upper_bound(self):
        profiles = rim_profiles()
        self.assertEqual((sum(profiles.values()), len(profiles)), (3648, 84))
        states = Counter()
        for a, ca in profiles.items():
            for b, cb in profiles.items():
                states[connector_state(a, b)] += ca*cb
        self.assertEqual(states[True], 12172)
        self.assertEqual(states[False], 0)
        self.assertEqual(states[None], 3648**2-12172)


class ReceiptChecks(unittest.TestCase):
    def test_statements(self):
        old = target(b'base', 'loglogpow:0+').decode()
        new = target(b'base', '1/2').decode()
        self.assertTrue(old.startswith('base\n'))
        self.assertIn('∀ e : ℝ, 0 < e', old)
        self.assertNotIn('∀ e', new)
        self.assertIn('1 - (1 : ℝ) / 2', new)
        with self.assertRaises(KeyError):
            target(b'', '1/3')

    def test_audit(self):
        result = b'\nFinished with result: success\n'
        files = {'lean.log': b'Lean default kernel accepts the solution'+result,
                 'nanoda.log': b'nanoda kernel accepts the solution'+result,
                 'audit.log': b"'Race.bound' depends on axioms: [propext, Classical.choice, Quot.sound]\n"}
        hashes = {k: sha256(v).hexdigest() for k, v in files.items()}
        theorem = {'lean_kernel': 'passed', 'nanoda_kernel': 'passed',
                   'reported_axioms': AXIOMS.copy()}
        record = {'artifact_sha256': hashes, 'theorem_names': ['Race.bound'],
                  'theorems': {'Race.bound': theorem}, 'axiom_audit': {'exit_code': 0}}
        data = BytesIO()
        with ZipFile(data, 'w') as z:
            z.writestr('receipt.json', '{}')
            for name, contents in files.items():
                z.writestr(name, contents)
        with ZipFile(data) as z:
            self.assertEqual(audit_logs(z, record), 3)
            theorem['nanoda_kernel'] = 'failed'
            with self.assertRaisesRegex(ValueError, 'nanoda'):
                audit_logs(z, record)
            theorem['nanoda_kernel'] = 'passed'
            hashes['lean.log'] = '0'*64
            with self.assertRaisesRegex(ValueError, 'lean.log'):
                audit_logs(z, record)


class NumberChecks(unittest.TestCase):
    def test_approximations(self):
        from night_numbers import quartic
        a, b, c, contacts = quartic()
        self.assertAlmostEqual(4*c, 0.270483597111137, places=13)
        for j, x in enumerate(contacts):
            self.assertAlmostEqual(x - a*x**4 - b*x**2 - c, (-1)**(j+1)*c)
            if 0 < x < 1:
                self.assertAlmostEqual(4*a*x**3 + 2*b*x, 1)

    def test_physics(self):
        from fractions import Fraction
        from statistics import median
        from night_numbers import errors, null_ratio, split
        self.assertEqual(null_ratio(Fraction(1, 2)), Fraction(9, 7))
        self.assertEqual(null_ratio(Fraction(2, 3)), Fraction(15, 11))
        matched, missing = errors()
        self.assertEqual(missing, [1971, 566, 668])
        self.assertEqual(len(matched), 13)
        self.assertAlmostEqual(median(matched), 6.61889, places=5)
        self.assertAlmostEqual(split(), 131.616, places=3)
