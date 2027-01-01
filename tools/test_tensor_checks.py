"""Tests for the January 1 record reader. No network or Lean installation needed."""
from copy import deepcopy
import unittest

import tensor_checks as tc


class CheckRecords(unittest.TestCase):
    def test_snapshot(self):
        s = tc.snapshot()
        tc.validate(s)
        self.assertEqual(s['files'], 267)
        self.assertEqual(s['rows'][0]['declarations'], [37278, 342399])
        self.assertEqual(s['rows'][1]['declarations'], [28709, 356151])
        self.assertEqual(s['rows'][11]['declarations'], [17066, 214126])
        self.assertEqual(sum(len(r['extra'])+8 for r in s['rows']), 161)
        altered = deepcopy(s)
        altered['rows'][-1]['codes'][7] = 0
        with self.assertRaisesRegex(ValueError, 'exit'):
            tc.validate(altered)

    def test_exits(self):
        record = '2027-01-01T00:00:00Z Target-nanoda-2 exit=0'

        class Example:
            def __init__(self, tail):
                self.tail = tail

            def read(self, key):
                if key.endswith('timeline.txt'):
                    return record + '\n2027-01-01T00:00:00Z NOT ALL EXIT 0: old job\n'
                return 'Exit status: 0\n' + self.tail + '\n'

        self.assertEqual(tc.read_runs(Example(record), 'run')['Target-nanoda-2'][0], 0)
        with self.assertRaisesRegex(ValueError, 'timeline disagrees'):
            tc.read_runs(Example(record[:-1] + '2'), 'run')

    def test_name(self):
        sample = ('con-ron: accepted 19 declarations, 1 axioms justified by the solution '
                  'example.ndjson (104 declarations accepted) (--verified)\n'
                  'con-ron: theorem Example.one justified by the solution\n')
        self.assertEqual(tc.compare(sample, ['Example.one']), [19, 104])
        with self.assertRaisesRegex(ValueError, 'theorem names'):
            tc.compare(sample, ['Example.other'])

    def test_comment_change(self):
        self.assertEqual(tc.without_comments('/- notes -/\nfoo'), '\nfoo')
        with self.assertRaisesRegex(ValueError, 'nested'):
            tc.without_comments('/- /- notes -/ -/')


if __name__ == '__main__':
    unittest.main()
