"""Reproduce the finite lemma and check the interactive example independently."""
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


TOOLS = Path(__file__).resolve().parent


class TrominoCheck(unittest.TestCase):
    @unittest.skipUnless(shutil.which('c++'), 'requires a C++20 compiler')
    def test_finite_lemma(self):
        with tempfile.TemporaryDirectory() as d:
            exe = Path(d) / 'tromino'
            subprocess.run(['c++', '-O3', '-std=c++20', TOOLS / 'tromino_check.cpp',
                            '-o', exe], check=True)
            lines = subprocess.check_output([exe], text=True).splitlines()
        counts = [list(map(int, row.split())) for row in lines[1:4]]
        self.assertEqual(sum(row[3] for row in counts), 267573)
        self.assertEqual([row[4] for row in counts], [0, 0, 0])
        self.assertIn('Negative control passed', lines[-1])

    @unittest.skipUnless(shutil.which('node'), 'requires Node')
    def test_browser_boards(self):
        page = TOOLS.parent / 'calendar/tromino/index.html'
        script = page.read_text().split('<script>')[1].split('const palette')[0]
        script += """
const assert = require('node:assert/strict');
assert.equal(solve(original),null);
assert.equal(forced.length,6);
const left=forced.reduce((b,t)=>b^t,original);
assert.equal(left&bit(9),bit(9));
assert.equal(left&mask([1,8,10,17]),0n);
assert.equal(answer.length,18);
assert.ok(answer.some(t=>t&bit(2) && t&bit(9)));
let b=changed;
for(const t of answer){
  const cellsInTile=cells.filter(i=>t&bit(i));
  assert.equal(cellsInTile.length,3);
  assert.equal(new Set(cellsInTile.map(i=>i%8)).size,2);
  const rows=cellsInTile.map(i=>i>>3), cols=cellsInTile.map(i=>i%8);
  for (const a of [rows,cols]) assert.equal(Math.max(...a)-Math.min(...a),1);
  assert.equal(t&b,t);
  b^=t;
}
assert.equal(b,0n);
"""
        subprocess.run(['node', '-e', script], check=True)
