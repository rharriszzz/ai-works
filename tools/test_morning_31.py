from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from ant_highway import period, preperiod, visits
from cube_faces import audit, edge, face, fixed_cubes, orient
from pinwheel import JALAN, check_certificate, choices, enumerate_prefixes, variants


class PinwheelTests(unittest.TestCase):
    def test_direct_count(self):
        counts, longest, words = enumerate_prefixes()
        self.assertEqual((len(counts), sum(counts)), (35, 40672))
        self.assertEqual(counts[32:], [1688, 216, 8])
        self.assertEqual(longest, dict(zip('34567', [34, 33, 33, 33, 29])))
        self.assertEqual(words, sorted(variants()))
        self.assertEqual(words[0], JALAN)
        self.assertTrue(all(w[::3] == '3'*12 for w in words))

    def test_boundary(self):
        self.assertNotIn('3', choices('34'))
        self.assertIn('3', choices('345'))
        self.assertEqual(choices('345367'), ['3', '4'])
        self.assertFalse(choices(JALAN))

    def test_reject_bad_certificates(self):
        for row in ['⟨0, 0, []⟩', '⟨0, 1111, [(0, 1111)]⟩',
                    '⟨2, 1111, [(0, 31111)]⟩,\n⟨0, 31111, []⟩']:
            text = 'def certificate : List Entry := [\n' + row + '\n]'
            with self.assertRaises(ValueError):
                check_certificate(text)


class CubeFaceTests(unittest.TestCase):
    four = '2 4 0 0 1 0 1 1 1 0 1 1 1 1'
    six = '3 6 0 0 1 0 1 1 0 2 1 1 0 1 1 1 2 2 0 1'

    def test_weights_and_reflection(self):
        self.assertEqual(face(self.four)[0], 4)
        mirror = '3 6 2 0 1 2 1 1 2 2 1 1 0 1 0 1 2 0 0 1'
        self.assertEqual(face(self.six), face(mirror))
        self.assertEqual(face(self.six)[0], 6)
        self.assertEqual(face('1 2 0 0 1 1 0 1', 2)[0], 2)

    def test_coverage_and_scaling(self):
        for row in ['2 2 0 0 1 0 0 1', '2 2 0 0 1 1 1 1', '2 2 0 0 1 2 2 1',
                    '4 4 0 0 2 0 2 2 2 0 2 2 2 2']:
            with self.assertRaises(ValueError):
                face(row)

    def test_duplicate_rows(self):
        with TemporaryDirectory() as temp:
            directory = Path(temp)
            (directory/'db19.txt').write_text((self.four+'\n')*2)
            with self.assertRaisesRegex(ValueError, 'Repeated'):
                audit(directory)

    def test_adjacent_and_opposite(self):
        tiles = ((0, 0, 1), (0, 1, 1), (1, 0, 1), (1, 1, 1))
        self.assertEqual(orient(2, tiles, 5), tiles)
        self.assertEqual(edge(tiles), (1, 1))
        for opposite, count in [(False, 6), (True, 8)]:
            side, cubes = fixed_cubes((2, tiles), (2, tiles), opposite)
            self.assertEqual((side, len(cubes)), (2, count))
        with self.assertRaisesRegex(ValueError, 'Common edge'):
            fixed_cubes((2, tiles), (3, ((0, 0, 3),)), False)
        with self.assertRaisesRegex(ValueError, 'Overlapping'):
            fixed_cubes((2, tiles), (3, ((0, 0, 3),)), True)


class AntTests(unittest.TestCase):
    def test_formulae(self):
        self.assertEqual(visits(7), [0, 7, 14, 49, 322, 357, 630, 2895403,
                                     2895410, 5744319, 5744326, 69928733])
        self.assertEqual((preperiod(7), period(7)), (8593243, 134711203))
        for q in range(7, 535):
            times = visits(q)
            self.assertEqual(len(set(times)), 12)
            self.assertEqual(times, sorted(times))
            self.assertLess(preperiod(q), times[-1])
            self.assertGreater(period(q), 0)
