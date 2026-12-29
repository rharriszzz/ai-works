"""Checks for the two Azimuth feeds, daily limit, and arithmetic examples."""
from datetime import datetime, timedelta, timezone
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
import unittest

import check_new
import ias_arithmetic


class Evening(unittest.TestCase):
    def test_liu_once_per_new_york_date(self):
        self.assertFalse(any('jihaoliu.org' in url for _, url in check_new.feeds([], 0)))
        with TemporaryDirectory() as name:
            folder = Path(name) / 'marks'
            for month, hour in [(1, 5), (7, 4)]:
                midnight = datetime(2027, month, 12, hour, tzinfo=timezone.utc)
                self.assertTrue(check_new.claim_liu_day(folder, midnight - timedelta(hours=8)))
                self.assertFalse(check_new.claim_liu_day(folder, midnight - timedelta(seconds=1)))
                self.assertTrue(check_new.claim_liu_day(folder, midnight))
                self.assertFalse(check_new.claim_liu_day(folder, midnight))

    def test_baez_replies_survive_post_deduplication(self):
        now = datetime(2026, 12, 29, 23, tzinfo=timezone.utc)
        post = check_new.AZIMUTH + '/2026/12/25/sample/'
        rss = '<rss xmlns:dc="http://purl.org/dc/elements/1.1/"><channel>' + ''.join(
            f'<item><title>Reply</title><dc:creator>{author}</dc:creator>'
            f'<link>{post}#comment-{i}</link><pubDate>Tue, 29 Dec 2026 22:05:12 +0000</pubDate></item>'
            for i, author in enumerate(['John Baez', 'Another commenter', 'John Baez'])
        ) + '</channel></rss>'
        rows = [(*r, 'comments') for r in check_new.read_feed(rss, author='John Baez')]
        found = check_new.compare(rows, [post], now - timedelta(days=2), now)
        self.assertEqual({r[2] for r in found}, {post+'#comment-0', post+'#comment-2'})

    def test_records(self):
        results = list(ias_arithmetic.ramanujan(100000))
        self.assertEqual((len(results),results[0][0],results[-1][0]), (25,12,83160))
        self.assertAlmostEqual(results[0][-1], 31262.8582918, places=5)

    def test_endpoint(self):
        self.assertEqual(ias_arithmetic.divide(4,8,4), (9,-8))
        self.assertEqual(ias_arithmetic.count(10),4097)

    @unittest.skipUnless(shutil.which('node'), 'requires Node')
    def test_display_against_exact_fractions(self):
        page = Path(__file__).resolve().parents[1] / 'calendar/division/index.html'
        js = page.read_text().split('<script>')[1].split('const el=')[0]
        js += """
const assert=require('node:assert/strict');
for(let n=2;n<=10;n++){
  const m=2**n;
  let hits=0;
  for(let b=2;b<m;b++)for(let a=1;a<b;a++){
    const steps=divide(a,b,n),{q,r}=steps.at(-1);
    assert.equal(q,2*Math.floor(m*a/(2*b))+1);
    assert.equal(r,m*a-b*q);
    if(r===-b)hits++;
  }
  assert.equal(hits,(n-2)*m/2+1);
}
"""
        subprocess.run(['node', '-e', js], check=True)
