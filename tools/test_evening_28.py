"""Check the short certificate and the browser's full expansion."""
from hashlib import sha256
from pathlib import Path
import shutil
import subprocess
import unittest


class MatrixCertificate(unittest.TestCase):
    def test_four_strings(self):
        from hadamard7924 import sequences
        for values, weight in [((1, 2, 0), 990), ((3, -1, 7), 1980)]:
            words = sequences(values).tolist()
            sums = [sum(row[i] * row[(i+t) % 71] for row in words
                        for i in range(71)) for t in range(71)]
            self.assertEqual(sums, [weight] + [0]*70)

    @unittest.skipUnless(shutil.which("node"), "requires Node to expand the page")
    def test_every_browser_row(self):
        from hadamard7924 import DIGEST, N
        page = Path(__file__).resolve().parents[1] / 'calendar/signs/index.html'
        script = page.read_text().split('<script>')[1].split('// Browser controls')[0]
        script += '\nfor(let i=0;i<N;i++)process.stdout.write(Buffer.from(expand(i)));'
        emitted = subprocess.check_output(['node', '-e', script])
        self.assertEqual(len(emitted), N*N)
        self.assertEqual(sha256(emitted).hexdigest(), DIGEST)
