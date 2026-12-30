"""Reproduce the fixed-profile enumeration and examples in the December 29 report."""
import json
from math import isqrt
from pathlib import Path
import shutil
import subprocess
import unittest

from stable_nine import LEFT, RIGHT, enumerate_stable

ROOT = Path(__file__).resolve().parents[1]


class NineCouples(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.stable = list(enumerate_stable())

    def test_count_and_reverse(self):
        self.assertEqual(len(self.stable), 420)
        self.assertEqual(len({pair for p in self.stable for pair in enumerate(p)}), 76)
        reverse = [tuple(p.index(k) for k in range(9)) for p in enumerate_stable(RIGHT, LEFT)]
        self.assertEqual(sorted(reverse), self.stable)

    @unittest.skipUnless(shutil.which('node'), 'requires Node')
    def test_browser_list_and_swaps(self):
        page = (ROOT / 'calendar/matching/index.html').read_text()
        js = page.split('<script>')[1].split('const el=')[0]
        js += """
const assert=require('node:assert/strict');
const swaps=[];
for(let i=0;i<9;i++)for(let j=i+1;j<9;j++){
  const p=stable[0].slice();
  [p[i],p[j]]=[p[j],p[i]];
  const block=objection(p);
  if(!block)swaps.push(names[i]+names[j]);
  if(i===0&&j===1)assert.deepEqual(block,[0,3]);
}
assert.deepEqual(swaps,['AD','BI','EG','FH']);
console.log(JSON.stringify(stable));
"""
        result = subprocess.check_output(['node', '-e', js], text=True)
        self.assertEqual([tuple(p) for p in json.loads(result)], self.stable)

    def test_three_colour_example(self):
        def colour(n):
            return ((n & -n).bit_length() - 1) % 3

        triples = []
        for z in range(1, 18):
            for x in range(1, z):
                y = isqrt(z*z - x*x)
                if x < y and x*x + y*y == z*z and colour(x) == colour(y) == colour(z):
                    triples.append((x, y, z))
        self.assertEqual(triples, [(8, 15, 17)])


if __name__ == '__main__':
    unittest.main()
