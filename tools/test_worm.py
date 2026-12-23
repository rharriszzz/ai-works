"""Exercise the interactive example separately from the author's certificate."""
from fractions import Fraction
import json
from pathlib import Path
import shutil
import subprocess
import unittest

import worm_flip

PAGE = Path(__file__).resolve().parents[1] / 'calendar' / 'worm' / 'index.html'
SCRIPT = PAGE.read_text().split('<script>')[1].split('const $=')[0]


class Worm(unittest.TestCase):
    def test_mirror_example(self):
        self.assertEqual(worm_flip.exclude_all(), 2048)
        self.assertTrue(worm_flip.reflected_fit())
        for i, j, k, a, b, c in worm_flip.weights():
            for axis in (0, 1):
                self.assertEqual(a*worm_flip.SIDES[i][axis] + b*worm_flip.SIDES[j][axis]
                                 + c*worm_flip.SIDES[k][axis], 0)

    def test_exact_area(self):
        sides = json.loads(SCRIPT.split('const raw=')[1].split(';')[0])
        self.assertEqual(len(sides), 9)
        corners = []
        for (a, b, c), (d, e, f) in zip(sides, sides[1:] + sides[:1]):
            x = Fraction(c * e - b * f, a * e - b * d)
            y = Fraction(a * f - c * d, a * e - b * d)
            self.assertTrue(all(m*x + n*y <= h for m, n, h in sides))
            corners.append((x, y))
        area = sum(x*w - y*z for (x, y), (z, w)
                   in zip(corners, corners[1:] + corners[:1])) / 2
        self.assertEqual(area * 10**15 // 1, 243697588773540)

    @unittest.skipUnless(shutil.which('node'), 'Requires Node for the browser geometry')
    def test_examples(self):
        subprocess.run(['node'], input=SCRIPT + """
const assert = require('node:assert/strict');
const mirror = shapes.at(-1);
assert.deepEqual(mirror, normalize([[0,0],[5,12],[49,12],[54,24]]));
assert(place(mirror,11.4,false).gap < 0);
assert(place(mirror,11.4,true).gap > 0);
assert(findFit(mirror).flip);
for (const points of shapes) {
  const best = findFit(points);
  assert(best.gap > 0);
  for (const flip of [false, true]) for (let a=0; a<360; a+=0.5) {
    const result = place(points, a, flip), p = result.coords();
    const gap = Math.min(...p.flatMap(([x,y]) => sides.map(([m,n,h]) => h-m*x-n*y)));
    assert(Math.abs(gap - result.gap) < 1e-10);
    const length = p.slice(1).reduce((s,[x,y],i) => s + Math.hypot(x-p[i][0],y-p[i][1]),0);
    assert(Math.abs(length - 1) < 1e-10);
  }
}
""", text=True, check=True)


if __name__ == '__main__':
    unittest.main()
