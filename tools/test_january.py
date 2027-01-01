"""Offline numerical checks for the January 1 morning report."""
from fractions import Fraction
from hashlib import sha256
import unittest

import history_counts as history
import ramsey_59 as ramsey
import tensor_spectrum as spectrum


class JanuaryTests(unittest.TestCase):
    def test_recolorings(self):
        matrix = ramsey.matrix()
        self.assertTrue(all(matrix[i][j] == matrix[j][i]
                            for i in range(50) for j in range(50)))
        self.assertEqual(sha256(bytes(x for row in matrix for x in row)).hexdigest(),
                         '7f34b72c403948c6ed870855364d36e3551444cf5fa5655d06d6e8efa52cc184')
        edges, triples, edits = ramsey.audit(matrix)
        self.assertEqual((sum(edges.values()), sum(triples.values())), (1225, 19600))
        self.assertEqual(edits, {0: 96, 1: 240, 2: 480, 3: 960, 4: 720, 5: 288,
                                 6: 840, 15: 48, 16: 3})

    def test_local_spectrum(self):
        self.assertEqual(spectrum.verify(), (256, 17136, 15624))
        self.assertEqual(spectrum.verify(32, 60), (256, 85680, 84096))
        self.assertEqual(spectrum.possible_values(2), [0])
        self.assertEqual(spectrum.possible_values(7), [0, 5, 8])
        self.assertEqual(spectrum.possible_values(7, 1), [0, 3])
        self.assertEqual(spectrum.possible_values(8), [0, 6, 10, 12])
        for n, k in [(3, 1), (7, 3), (6, -1)]:
            with self.assertRaises(ValueError):
                spectrum.possible_values(n, k)
        with self.assertRaises(ValueError):
            spectrum.verify(7, 5)

    def test_counts(self):
        self.assertEqual(history.earliest(), (1512, 11520))
        self.assertEqual(history.rook_bound(), Fraction(430592269, 1049760000))
