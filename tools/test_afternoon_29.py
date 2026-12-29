"""Check the complete schedules and the guest numbering in the calendar."""
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
CPP = ROOT / 'tools/round_tables.cpp'


class RoundTables(unittest.TestCase):
    @unittest.skipUnless(shutil.which('c++'), 'requires a C++20 compiler')
    def test_six_schedules(self):
        with tempfile.TemporaryDirectory() as directory:
            program = Path(directory) / 'tables'
            subprocess.run(['c++', '-std=c++20', '-O3', CPP, '-o', program], check=True)
            actual = subprocess.check_output([program], text=True).splitlines()
        self.assertEqual(actual, [
            f'{n} rounds, {n*(n-1)//16} distinct tables, {n*(n-1)//2} pairs meet 15 times each'
            for n in [129, 2177, 2433, 2945, 3713, 6017]
        ])

    @unittest.skipUnless(shutil.which('node'), 'requires Node')
    def test_browser_plan(self):
        page = (ROOT / 'calendar/tables/index.html').read_text()
        js = page.split('<script>')[1].split('const el=')[0]
        js += """
const assert=require('node:assert/strict');
const gaps=Array(129).fill(0),seen=new Set();
for(const t of seed)for(const x of t)for(const y of t)if(x!==y)gaps[wrap(y-x)]++;
assert.ok(gaps.slice(1).every(n=>n===15));
for(let r=1;r<=129;r++){
  const seats=plan(r);
  assert.deepEqual([...seats.flat(),r].sort((a,b)=>a-b),Array.from({length:129},(_,i)=>i+1));
  for(const table of seats)seen.add(table.sort((a,b)=>a-b).join(','));
}
assert.equal(seen.size,1032);
assert.equal(meetings(129,1).length,15);
assert.deepEqual(meetings(15,11),[2,14,22,27,32,51,57,73,75,84,88,89,103,117,129]);
console.log(JSON.stringify(plan(129)));
"""
        displayed = json.loads(subprocess.check_output(['node', '-e', js]))
        rows = CPP.read_text().split('constexpr Table seed[] = {')[1].split('};')[0]
        self.assertEqual(displayed, [list(map(int, re.findall(r'\d+', row)))
                                     for row in rows.strip().splitlines()])
