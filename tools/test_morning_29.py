"""Check Q4 independently of the display and guard the BSD log interpretation."""
from pathlib import Path
import json
import subprocess
import shutil
import unittest

import bsd_timelines
import cube_paths


class Morning(unittest.TestCase):
    def test_paths(self):
        edges = cube_paths.schedule()
        counts = cube_paths.check(edges)
        self.assertEqual([counts['paths', k] for k in range(1, 5)], [64, 192, 576, 1536])
        self.assertEqual([counts['rising', k] for k in range(1, 5)], [64, 96, 64, 0])
        self.assertEqual(counts['loops', 4], 16)
        # Swapping the first and last label should destroy the example.
        edges[0], edges[-1] = edges[-1], edges[0]
        self.assertGreater(cube_paths.check(edges)['rising', 4], 0)

    @unittest.skipUnless(shutil.which('node'), 'requires Node')
    def test_cube_display(self):
        page = Path(__file__).resolve().parents[1] / 'calendar/cube-walk/index.html'
        js = page.read_text().split('<script>')[1].split('const el=')[0]
        js += """
const assert=require('node:assert/strict');
function endings(v,n,left){
  if(!left) return [v];
  return links(v).filter(o=>o.n>n).flatMap(o=>endings(o.to,o.n,left-1));
}
for(const v of all) assert.deepEqual(endings(v,0,4),[v]);
console.log(JSON.stringify(numbers));
"""
        pairs = json.loads(subprocess.check_output(['node', '-e', js]))
        self.assertEqual(list(map(tuple, pairs)), cube_paths.schedule())

    def test_separate_checker_versions(self):
        stamps = dict.fromkeys(bsd_timelines.COLUMNS, 'pass exit 0, 29 Dec 02:01 UTC')
        jobs = {v: 0 for v in bsd_timelines.COLUMNS.values()}
        jobs.update({'con-ron': 2, 'con-leche': 2})
        log = '\n'.join(f'2026-12-29T02:01:05Z X-{k} exit={v}' for k, v in jobs.items())
        bsd_timelines.compare('X', stamps, log)
        for broken in [log.replace('v4.37 exit=0', 'v4.37 exit=2'),
                       log.replace('02:01', '02:02'), log+'\n'+log]:
            with self.assertRaises(ValueError):
                bsd_timelines.compare('X', stamps, broken)


if __name__ == '__main__':
    unittest.main()
