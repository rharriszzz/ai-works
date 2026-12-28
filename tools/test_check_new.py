"""Offline tests for digest discovery."""
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

import check_new as scan


class DiscoveryTests(unittest.TestCase):
    now = datetime(2026, 12, 18, 2, tzinfo=timezone.utc)

    def leads(self, urls, known=()):
        rows = [(self.now, url, "sample title", "source") for url in urls]
        return scan.compare(rows, known, self.now - timedelta(days=2), self.now)

    def test_revisions_and_separate_archives(self):
        base = "https://arxiv.org/abs/2612.25432"
        pdf = "https://arxiv.org/pdf/2612.25432v1.pdf#page=5"
        other = "https://hexagonmath.org/2612.25432v1"
        rows = self.leads([pdf, base+"v2", base+"v3", other, other], [base])
        self.assertEqual({r[2]: r[-1] for r in rows},
                         {base+"v3": "check version", other: "lead"})
        self.assertEqual(self.leads([pdf, base], [base+"v2"]), [])

    def test_arxiv_guid(self):
        rss = """<rss><channel><item><title>Replacement</title>
          <guid>oai:arXiv.org:2612.25432v2</guid><link>https://arxiv.org/abs/2612.25432</link>
          <pubDate>Thu, 17 Dec 2026 00:00:00 -0500</pubDate></item></channel></rss>"""
        stamp, url, _ = next(scan.read_feed(rss))
        self.assertEqual(url, "https://arxiv.org/abs/2612.25432v2")
        self.assertEqual(stamp.astimezone(scan.NY).hour, 0)

    def test_hexagon_subject_feeds_fill_gaps_without_duplicates(self):
        feeds = dict(scan.feeds([], 0))
        for code in ("math.CO", "math.NT", "math-ph"):
            self.assertEqual(feeds["Hexagon " + code], "https://hexagonmath.org/rss/" + code)
        old = "https://hexagonmath.org/2612.04037v1"
        new = "https://hexagonmath.org/2612.04069v1"
        rows = [(self.now, new, "new", "Hexagon"),
                (self.now, new, "new", "Hexagon math.CO"),
                (self.now - timedelta(hours=3), old, "earlier", "Hexagon math.CO")]
        result = scan.compare(rows, [], self.now - timedelta(days=1), self.now)
        self.assertEqual([r[2] for r in result], [new, old])

    def test_science_music_and_instrument_channels_stay_visible_without_duplicates(self):
        prefix = "https://www.youtube.com/feeds/videos.xml?channel_id="
        main = "UC1yNl2E66ZzKApQdRuTQ4tw"
        applied = "UCivA7_KLKWo43tFcCkFvydw"
        instruments = "UCKxRARSpahF1Mt-2vbPug-g"
        music = "UCxZd3YThMQKZZ49kqjOkyJg"
        other = "UC" + "A" * 22
        works = [dict(channel_url="https://www.youtube.com/channel/" + key, creator=key)
                 for key in (other, main, music, instruments, applied)]
        for sample in (works, works[::-1], works[:1]):
            urls = [url for _, url in scan.feeds(sample, 1) if url.startswith(prefix)]
            self.assertCountEqual(urls, [prefix + main, prefix + music, prefix + other,
                                          prefix + instruments, prefix + applied])
        no_video = dict(scan.feeds(works, 0))
        self.assertFalse(any(url.startswith(prefix) for url in no_video.values()))
        for field in ("cs.SD", "eess.AS", "quant-ph", "physics.atom-ph", "gr-qc", "hep-ex", "astro-ph.CO",
                      "physics.optics", "cond-mat.quant-gas", "hep-ph", "cond-mat.str-el"):
            self.assertEqual(no_video[field], "https://rss.arxiv.org/rss/" + field)

    def test_youtube_uses_publication_and_exact_id(self):
        xml = """<feed xmlns="http://www.w3.org/2005/Atom" xmlns:yt="urn:yt">
          <entry><yt:videoId>gnOr9TbViPk</yt:videoId><title>Oxford</title>
          <published>2026-12-18T01:00:00Z</published>
          <updated>2026-12-19T01:00:00Z</updated></entry></feed>"""
        stamp, url, title = next(scan.read_feed(xml))
        self.assertEqual(stamp.astimezone(scan.NY).day, 17)
        self.assertEqual(self.leads([url], ["https://youtu.be/gnOr9TbViPk?t=47"]), [])
        rows = [(stamp + timedelta(days=i), url, title, "video") for i in (-3, 1)]
        self.assertFalse(scan.compare(rows, [], self.now - timedelta(days=2), self.now))

    def test_empty_arxiv_batch_keeps_comparisons_and_updates_other_sources(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "seen.tsv"
            paper = "a\tTitle\thttps://arxiv.org/abs/2612.25432v1"
            video = "b\tLecture\thttps://www.youtube.com/watch?v=gnOr9TbViPk"
            scan.changes([paper], path, True)
            self.assertEqual(scan.changes([video], path, True, keep_arxiv=True), [video])
            self.assertEqual(scan.changes([video], path, True, keep_arxiv=True), [])
            self.assertEqual(scan.changes([paper, video], path, True), [])
            revision = paper.replace("v1", "v2")
            self.assertEqual(scan.changes([revision], path, True), [revision])

    def test_snapshot_preserves_changes_and_survives_partial_runs(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "seen.tsv"
            a = "a\tTitle\thttps://arxiv.org/abs/2612.25432v1"
            b = a.replace("v1", "v2")
            self.assertEqual(scan.changes([a], path, True), [a])
            self.assertEqual(scan.changes([b], path, False), [b])
            self.assertEqual(scan.changes(["b"+a[1:], b], path, True), [b])
            self.assertEqual(scan.changes([b], path, True), [])
            edit = b.replace("Title", "Correction")
            self.assertEqual(scan.changes([edit], path, True), [edit])

    def test_aps_rdf_and_doi_deduplication(self):
        xml = """<rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"
                   xmlns="http://purl.org/rss/1.0/" xmlns:dc="http://purl.org/dc/elements/1.1/">
          <channel/><item><title>Iron &lt;sub&gt;2&lt;/sub&gt; at x &lt; y</title>
          <link>http://link.aps.org/doi/10.1103/ABCD</link>
          <dc:date>2026-12-17T10:00:00Z</dc:date></item></rdf:RDF>"""
        stamp, url, title = next(scan.read_feed(xml))
        self.assertEqual(stamp.hour, 10)
        self.assertEqual(title, 'Iron 2 at x < y')
        self.assertTrue(url.startswith('https://'))
        self.assertFalse(self.leads([url], ['https://doi.org/10.1103/abcd']))
        self.assertFalse(self.leads([url], ['https://journals.aps.org/prb/abstract/10.1103/abcd']))

    def test_ieee_contents_and_board_news(self):
        xml = """<rss xmlns:dc="http://purl.org/dc/elements/1.1/"><channel>
          <item><title>Front Cover</title><link>http://ieeexplore.ieee.org/document/3</link></item>
          <item><title>Thin films</title><link>http://ieeexplore.ieee.org/document/4</link>
          <pubDate>TUE, 08 DEC 2026 00:00:00 -0500</pubDate></item>
          <item><title>Boards &amp;#8212; new</title><link>https://example.com/boards</link>
          <dc:date>2026-12-12T05:00:00Z</dc:date></item></channel></rss>"""
        rows = list(scan.read_feed(xml))
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0][1], 'https://ieeexplore.ieee.org/document/4')
        self.assertEqual(rows[1][2], 'Boards — new')

    def test_compound_news_and_physics_sources(self):
        parser = scan.CompoundHeadlines()
        parser.feed('<a href="about">Other</a><a href="news_items/2026/dec/iaf-281226.shtml">'
                    '<strong>InGaAs</strong> &amp; GaN</a>')
        stamp, url, title = parser.rows[0]
        self.assertEqual((stamp.day, stamp.month, stamp.year), (28, 12, 2026))
        self.assertEqual(url, scan.COMPOUND + 'news_items/2026/dec/iaf-281226.shtml')
        self.assertEqual(title, 'InGaAs & GaN')
        sources = dict(scan.feeds([], 0))
        for code in ('cond-mat.supr-con', 'cond-mat.mtrl-sci', 'cond-mat.mes-hall',
                     'physics.app-ph', 'nucl-ex', 'APS prb', 'APS prapplied',
                     'IEEE Electron Devices', 'Semiconductor Today', 'EDN'):
            self.assertIn(code, sources)
        self.assertEqual(len(sources), len(set(sources.values())))
