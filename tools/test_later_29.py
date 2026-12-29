"""Independent checks for the December 29 late afternoon report."""
import importlib.util
import shutil
import subprocess
import unittest
from pathlib import Path

import degree_game
import diamond_thermometer
import gln_statements


class LateAfternoon(unittest.TestCase):
    def test_decision_depth(self):
        for n in range(2, 6):
            results = dict(degree_game.all_thresholds(n))
            self.assertEqual(len(results), n * (n - 1))
            self.assertEqual(set(results.values()), {n * (n - 1) // 2})

    @unittest.skipUnless(shutil.which('node'), 'requires Node')
    def test_every_question_order(self):
        page = Path(__file__).resolve().parents[1] / 'calendar/friends/index.html'
        js = page.read_text().split('<script>')[1].split('const el=')[0]
        js += """
const assert=require('node:assert/strict');
const seen=new Map();
function check(low,high){
  if(low===high)return 1;
  const key=low+','+high;
  if(seen.has(key))return seen.get(key);
  const count=graph=>names.filter((_,v)=>edges.filter((e,j)=>e.includes(v)&&(graph&(1<<j))).length>=2).length;
  assert(count(low)<3 && count(high)>=3);
  let paths=0;
  for(let bit=1;bit<=full;bit*=2)if(bit&(low^high)){
    paths+=answerYes(low,high,bit)?check(low|bit,high):check(low,high^bit);
  }
  seen.set(key,paths);return paths;
}
assert.equal(check(0,full),3628800);
"""
        subprocess.run(['node', '-e', js], check=True)

    def test_unicode_references(self):
        text = """namespace Results
theorem a : (type_of% (G.κ_spec B.curve)) ∧ B.p := sorry
theorem b : _root_.RiemannHypothesis := sorry
theorem c : (type_of% @a) ∧ type_of% @b := sorry
end Results"""
        a, b, c = gln_statements.declarations(text)
        self.assertEqual(a['embedded_type_of_targets'], ['G.κ_spec'])
        self.assertFalse(a['is_rollup'])
        self.assertTrue(b['has_root_riemann_hypothesis'])
        self.assertEqual(c['rollup_target_names'], ['Results.a', 'Results.b'])
        self.assertEqual(c['line'], 4)

    @unittest.skipUnless(importlib.util.find_spec('scipy'), 'requires SciPy')
    def test_temperature_calibration(self):
        from scipy.stats import t
        x = [-1, 0, 1]
        y = [3, -2, -1]
        zeros = [0]*3
        m, half = diamond_thermometer.fit(x, y, zeros, zeros, 0)
        self.assertEqual(m, -2)
        self.assertAlmostEqual(half, t.ppf(.975, 1) * 3**.5)
        self.assertAlmostEqual(diamond_thermometer.fit(x, y, zeros, zeros, 100)[0], m)
