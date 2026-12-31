"""Independent cross-checks for the December 31 afternoon exhibits."""
from ast import literal_eval
from base64 import b64decode
from collections import Counter
from fractions import Fraction as Q
import json
from pathlib import Path
import re
from struct import iter_unpack
import unittest
from zlib import decompress

import afternoon_numbers as numbers
import earth_moon
import genus_three as g
import round_robin as rr
import wake_bounds
import wake_field

CAL = Path(__file__).resolve().parents[1]/'calendar'


def page_constant(page, name):
    source = (CAL/page/'index.html').read_text()
    return json.loads(re.search('const '+name+'=(.*?);', source)[1])


class AfternoonChecks(unittest.TestCase):
    def test_catalogue_preserves_video_warnings(self):
        works = json.loads((CAL.parent/'data/works.json').read_text())
        rows = (CAL.parent/'reports/catalog.md').read_text().splitlines()
        for work in works:
            if work.get('warning'):
                with self.subTest(video=work['youtube_id']):
                    row = next(line for line in rows if line.startswith('| [') and work['url'] in line)
                    self.assertIn('**'+work['warning'].rstrip('.!?'), row)

    def test_maps(self):
        self.assertEqual(earth_moon.check(), (23, 27, 0, 30))
        self.assertEqual(page_constant('earth-moon', 'maps'),
                         json.loads(json.dumps(earth_moon.LAYERS)))
        points = [[0, 0], [3, 3], [3, 0], [0, 3]]+[[i, 5] for i in range(7)]
        with self.assertRaisesRegex(ValueError, 'Crossing'):
            earth_moon.layer(points, [(0, 1), (2, 3)])
        with self.assertRaisesRegex(ValueError, 'Vertex'):
            earth_moon.layer(points, [(4, 10)])

    def test_formal_drawings(self):
        lean = Path(__file__).with_name('NineColours.lean').read_text()

        def array(name):
            return literal_eval(re.search(r'def '+name+r' : [^\n]+:=\s*!([^\]]+\])', lean)[1])

        paint = array('paint')
        self.assertEqual(set(paint), set(range(9)))
        for name, (points, edges) in zip(('earth', 'moon'), earth_moon.LAYERS):
            self.assertEqual(array(name), list(map(tuple, points)))
            self.assertEqual(array(name+'Rows'), [sum(1 << j for i, j in edges if i == k)
                                                  for k in range(11)])
            self.assertTrue(all(paint[i] != paint[j] for i, j in edges))

    def test_matching_actions(self):
        self.assertEqual(page_constant('genus', 'tables'), json.loads(json.dumps([g.A, g.B])))
        for pair in (g.A, g.B):
            self.assertEqual(g.check_action(pair), (12, 24, 8))
        matrix, det = g.intertwiner()
        self.assertEqual(sum(map(sum, matrix)), 480)
        self.assertEqual(det, -155644403121924341760)
        self.assertEqual(det % 53, 49)
        for word, trace in [(g.U, 12), (g.V, 12), (g.U+g.V, 64)]:
            self.assertEqual(g.walk(g.B, word, 22)[0], 22)
            self.assertEqual(g.measures(g.word_matrix(word))[1], trace)

    def test_two_walks_against_whole_ball(self):
        small, large = g.ball(24), g.ball(784)
        self.assertEqual((len(small), len(large)), (134, 4722))
        self.assertEqual(set(small), {h for h in large if g.measures(h)[0] <= 24})
        lift = g.lift(g.A, g.FLIPS)
        self.assertEqual(g.check_action(lift), (24, 48, 16))
        values = [g.measures(h)[1] for h, word in large.items() if h != g.ONE
                  and any(g.walk(lift, word, i)[0] == i for i in range(96))]
        self.assertEqual((len(values), min(values)), (362, 100))
        page = (CAL/'genus/index.html').read_text()
        words = re.search(r'const walks=(.*?);', page)[1].strip("[]'").split("','")
        self.assertEqual([g.measures(g.word_matrix(w))[1] for w in words], [12, 64])
        for pair, start, expected in [(g.A, 0, {12: 55, 64: 6, 100: 2}), (g.B, 22, {12: 55, 64: 8})]:
            bits, covers = g.cover_space(pair, start)
            full = g.cover_minima(pair, start, large)
            self.assertEqual(Counter(full.values()), expected)
            masks = [[m for i in range(48) for j, m in [g.walk(pair, word, i, bits)]
                      if j == i] for word in words]
            self.assertEqual(list(map(len, masks)), [8, 4])
            quick = {k: next((t for t, group in zip((12, 64), masks)
                              if any((m & k).bit_count() % 2 == 0 for m in group)), 100)
                     for k in covers if k}
            self.assertEqual(full, quick)

    def test_vorticity(self):
        js = (CAL/'wake/field.js').read_text().strip()
        field = json.loads(js.removeprefix('const wakeField = ').removesuffix(';'))
        width, height = field['width'], field['half']
        self.assertEqual((width, height, field['scale']),
                         (wake_field.WIDTH, wake_field.HEIGHT, wake_field.SCALE))
        raw = decompress(b64decode(field['data'], validate=True))
        n = width*height
        self.assertEqual(len(raw), n*35*2)
        inside = [j*width+i for j in range(height) for i in range(width)
                  if (2*i-119)**2 + (2*j+1)**2 <= 40**2]
        self.assertEqual(n-len(inside), 71048)
        magnitudes = []
        for i in range(35):
            frame = raw[2*n*i:2*n*(i+1)]
            self.assertTrue(all(frame[2*k:2*k+2] == b'\0\0' for k in inside))
            magnitudes.append(max(abs(x) for x, in iter_unpack('<h', frame)))
        self.assertTrue(all(magnitudes[:15]))
        self.assertFalse(any(magnitudes[15:]))

    def test_matrix_threshold(self):
        # Eigenvalues of [[2, 1], [1, 2]] are 1 and 3.
        matrix = [[Q(2)], [Q(1), Q(2)]]
        self.assertFalse(wake_bounds.below(matrix, [Q(1)]*2, Q('1.73205')))
        self.assertTrue(wake_bounds.below(matrix, [Q(1)]*2, Q('1.73206')))
        e2, c2 = wake_bounds.sensitivity()
        self.assertLess(e2, Q('12.1')**2)
        self.assertLess(c2, Q('22.2')**2)

    def test_race_and_squares(self):
        counts = list(numbers.race())
        self.assertEqual(next(row for row in counts if row[1] > row[2]), (26861, 1473, 1472))
        self.assertEqual(counts[-3:], [(26861, 1473, 1472), (26863, 1473, 1473), (26879, 1473, 1474)])
        self.assertEqual(numbers.triples(), (64, 0))

    def test_round_robin(self):
        six = rr.schedules(6)
        self.assertEqual(len(set(six)), 6)
        self.assertEqual(rr.components(six, 3), {1: 6})
        self.assertEqual(rr.distances(six, 4), [6, 15])
        eight = rr.schedules(8)
        self.assertEqual(len(eight), len(set(eight)))
        self.assertEqual(rr.components(eight, 2), {1: 960, 5280: 1})
        self.assertEqual(rr.components(eight, 3), {6240: 1})
        distances = rr.distances(eight, 3)
        self.assertEqual(distances, [6240, 81480, 1031100, 6163920, 11383260, 805920])
        self.assertEqual(sum(distances[1:]), 6240*6239//2)


if __name__ == '__main__':
    unittest.main()
