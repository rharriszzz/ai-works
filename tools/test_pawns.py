"""Compare the browser's move table with the independent column-based solver."""
from pathlib import Path
import shutil
import subprocess
import unittest

from pawns import openings, winning


def columns(state, width):
    masks = [sum(((state >> (r*width+c)) & 1) << r for r in range(3))
             for c in range(width)]
    return tuple(sorted(mask for mask in masks if mask))


class ThreeRows(unittest.TestCase):
    def test_winning_openings(self):
        self.assertFalse(openings(3))
        for n in (5, 7, 9):
            self.assertEqual(openings(n), {(col,)*(n-3) + (7,)*3 for col in (3, 5, 6)})

    @unittest.skipUnless(shutil.which("node"), "Node.js is needed to test browser moves")
    def test_browser_strategy(self):
        page = Path(__file__).resolve().parents[1] / 'calendar/pawns/index.html'
        script = page.read_text().split('<script>')[1].split('const el=')[0]
        for n in (3, 5):
            size = 1 << (3*n)
            query = (f"const g=solver({n});"
                     f"console.log(Array.from({{length:{size}}},(_,b)=>g.best(b)).join(' '));")
            output = subprocess.check_output(['node', '-e', script + query]).split()
            self.assertEqual(len(output), size)
            for state, move in enumerate(map(int, output)):
                self.assertEqual(bool(move), winning(columns(state, n)))
                if move:
                    self.assertEqual(move & state, move)
                    cells = [i for i in range(3*n) if move >> i & 1]
                    self.assertTrue(len({i//n for i in cells}) == 1 or
                                    len({i % n for i in cells}) == 1)
                    self.assertFalse(winning(columns(state ^ move, n)))
