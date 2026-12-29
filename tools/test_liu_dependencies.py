"""Small fixtures for reading the public dependency data without executing Lean."""
from graphlib import CycleError
import unittest

from liu_dependencies import check, lean_rows


class LiuDependencies(unittest.TestCase):
    def test_agreement_and_closure(self):
        other = lean_rows('''def v2DagRev204 : List _ := [
          ((d0,d1,d0),[(d0,d0,d1)]), ((d0,d0,d1),[]), ((d0,d0,d0),[])
        ]''')
        nodes = [dict(idx=0, label='1.1', deps=[]), dict(idx=1, label='2.1', deps=[]),
                 dict(idx=8, label='1.2', deps=[1])]
        self.assertEqual(check(nodes, other), (3, 1, 2, ['1.1']))
        with self.assertRaisesRegex(ValueError, 'differ'):
            check(nodes, {**other, 8: []})

    def test_consistent_but_cyclic(self):
        nodes = [dict(idx=0, label='1.2', deps=[1]), dict(idx=1, label='1.3', deps=[0])]
        with self.assertRaises(CycleError):
            check(nodes, {0: [1], 1: [0]})
