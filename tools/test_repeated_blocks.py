"""Cross-check the bitset search against direct string repetition and sets."""
import unittest

from repeated_blocks import decompose, reachable, triples


class RepeatedBlocks(unittest.TestCase):
    def test_small_sums(self):
        limit = 4096
        terms = [int(format(b, 'b') * 3, 2) for b in range(1, limit + 1)]
        terms = [v for v in terms if v <= limit]
        self.assertEqual(list(triples(limit)), terms)
        sums = {0}
        rows = reachable(limit, 7)
        for k, row in enumerate(rows):
            self.assertEqual({i for i in range(limit + 1) if (row >> i) & 1}, sums)
            if k < 7:
                sums = sums | {n + v for n in sums for v in terms if n + v <= limit}

    def test_seven(self):
        rows = reachable(1_000_000, 7)
        self.assertEqual(rows[6].bit_count() - 1, 620135)
        self.assertEqual(rows[7].bit_count() - 1, 862640)
        new = rows[7] & ~rows[6]
        self.assertEqual(new & -new, 1 << 287)
        for n in (287, 999999):
            self.assertIsNone(decompose(n, rows[:7]))
            witness = decompose(n, rows)
            self.assertEqual(len(witness), 7)
            self.assertEqual(sum(witness), n)
            self.assertTrue(set(witness) <= set(triples(n)))

    def test_eight_and_nine_through_first_finite_band(self):
        limit = 8_594_497
        rows = reachable(limit, 9)
        for count, expected in [(8, (26778, 1076424)), (9, (4921, 147615))]:
            missing = ((1 << (limit + 1)) - 1) ^ rows[count]
            self.assertEqual((missing.bit_count(), missing.bit_length() - 1), expected)

    def test_boundary(self):
        self.assertEqual(list(triples(6)), [])
        self.assertEqual(list(triples(7)), [7])
        self.assertEqual(decompose(0, reachable(0, 0)), [])


if __name__ == '__main__':
    unittest.main()
