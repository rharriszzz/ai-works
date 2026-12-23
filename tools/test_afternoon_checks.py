"""Small regression cases for the 23 December examples."""
import unittest

from ant import check_highway, check_spiral
from e_blocks import decimal_digits, first_endings
from maxdet51 import determinant
from space_triangles import check


class Examples(unittest.TestCase):
    def test_spiral_and_deletion(self):
        self.assertEqual(check_spiral(12), (51785, -48+48j, 1951))
        self.assertEqual(check_highway(), (13-14j, -1, 2-2j, 5))

    def test_decimal_windows(self):
        self.assertEqual(first_endings('00100', 2), {'00': 2, '01': 3, '10': 4})
        pairs = first_endings(decimal_digits(371), 2)
        self.assertEqual((len(pairs), pairs['12']), (100, 371))

    def test_integer_determinant(self):
        self.assertEqual(determinant([[1, 1], [1, 1]]), 0)
        self.assertEqual(determinant([[1, 1], [1, -1]]), -2)
        self.assertEqual(determinant([[0, 1], [1, 0]]), -1)

    def test_small_array(self):
        self.assertEqual(check(m=5)[:3], (15, 19, 171))
