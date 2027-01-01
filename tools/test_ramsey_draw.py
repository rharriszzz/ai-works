"""Small offline cases for the independent one-board certificate reader."""
from collections import Counter
import unittest

import ramsey_draw as draw


class RamseyDraw(unittest.TestCase):
    def test_encoding(self):
        key, row = draw.parse('def d0 : ND := ⟨2,65538,0,1,2,[],[(1,528,528)]⟩')
        self.assertEqual(key, 0)
        self.assertEqual(row.red, ({1}, {0}))
        self.assertEqual(row.moves, ((1, 528, 528),))
        with self.assertRaisesRegex(ValueError, 'simple graph'):
            draw.graph(2, 1 << 1)
        with self.assertRaisesRegex(ValueError, 'support'):
            draw.graph(2, 1 << 32)

    def test_spine(self):
        red = (frozenset(),)*6
        blue = red
        for x, y in [(0, 1), (0, 2), (1, 2), (0, 3), (1, 3), (0, 4), (1, 4)]:
            red = draw.plus(red, x, y)
        self.assertTrue(draw.rich(red, 0, 1))
        self.assertTrue(draw.counts(red, blue, 0, 1, False))
        almost = draw.plus(red, 1, 5)
        self.assertFalse(draw.counts(almost, blue, 0, 1, False))
        self.assertTrue(draw.counts(almost, draw.plus(blue, 0, 5), 0, 1, False))

    def test_reply_370_needs_continuations(self):
        row = draw.Record(6, draw.graph(6, 166025763217262313494),
                          draw.graph(6, 7253628704664284637167616), 4, 5,
                          (('T', (2, 5, 1, 4)),), ())
        with self.assertRaisesRegex(ValueError, 'no reply d370, case 1, edge 03'):
            draw.inspect({}, 370, row, Counter())


if __name__ == '__main__':
    unittest.main()
