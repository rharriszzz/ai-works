"""Independent checks for the seventeen-point circle in the December 30 digest."""
import json
from pathlib import Path
import shutil
import subprocess
import unittest

from triangle17 import survey

ROOT = Path(__file__).resolve().parents[1]


class TriangleCircle(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.counts = {size: survey(size)[0] for size in (8, 9)}

    def test_halves(self):
        for counts in self.counts.values():
            self.assertEqual(sum(counts.values()), 24310)
        for i in (0, 1):
            self.assertEqual(min(k[i] for k in self.counts[9]), 1)
            self.assertEqual(sum(v for k, v in self.counts[9].items() if k[i] == 1), 17)
            self.assertEqual(sum(v for k, v in self.counts[8].items() if k[i] == 0), 85)
        self.assertNotIn((0, 0), self.counts[8])

    @unittest.skipUnless(shutil.which('node'), 'requires Node')
    def test_browser_histogram(self):
        page = (ROOT / 'calendar/triangles/index.html').read_text()
        script = page.split('<script>')[1].split('const el=')[0] + """
const counts={8:{},9:{}};
for(let mask=0;mask<1<<17;mask++){
  const set=pts.filter(i=>mask&(1<<(i-1)));
  const bin=counts[set.length];
  if(!bin)continue;
  const key=findTriangles(set).map(a=>a.length).join(',');
  bin[key]=(bin[key]||0)+1;
}
console.log(JSON.stringify(counts));
"""
        found = json.loads(subprocess.check_output(['node', '-e', script], text=True))
        for size, counts in self.counts.items():
            self.assertEqual(found[str(size)], {f'{r},{b}': n for (r, b), n in counts.items()})


if __name__ == '__main__':
    unittest.main()
