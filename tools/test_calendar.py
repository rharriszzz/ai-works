"""Offline checks of the research calendar."""
from base64 import b64decode
import json
import re
import unittest
from unittest.mock import patch

import build_calendar as calendar
import fermat_speedrun as fermat
import tensor_curve


class CalendarTest(unittest.TestCase):
    def setUp(self):
        self.ledger = calendar.load('digest')
        self.data = calendar.assemble(self.ledger)
        self.items = {w['id']: w for w in self.data['items']}

    def test_sources_and_overlap(self):
        expected = {w['youtube_id'] for w in calendar.load('works')}
        for stem in ('poems', 'drama'):
            expected.update(w['url'] for w in calendar.load(stem))
        expected.update(self.ledger['items'])
        self.assertEqual(set(self.items), expected)
        self.assertEqual(len(self.items), len(self.data['items']))
        self.assertEqual(set(self.items['twEZnlF8jdY']['categories']), {'mathematics', 'ai-research'})
        self.assertGreaterEqual(len(self.items['s91rdFlXHGI']['events']), 2)

    def test_january_afternoon(self):
        report, = [j for j, r in enumerate(self.data['reports'])
                   if r['url'].endswith('/afternoon-2027-01-01.md')]
        self.assertEqual(self.data['reports'][report]['route'], ['ayDjBYgv9C8'])
        for video, day in [('fmV4e_zWnyI', '2026-12-03'), ('ayDjBYgv9C8', '2027-01-01')]:
            self.assertEqual(self.items[video]['published'], day)
            self.assertEqual(self.items[video]['duration'], 266)
        for key in ('tensor-checks', 'ramsey-draw', 'schur-order', 'gln-bridges',
                    'network-capacity', 'vortex-filament', 'five-orbits', 'samarium-zero'):
            event, = [e for e in self.items[key]['events'] if e['report'] == report]
            self.assertEqual((event['role'], event['calendarDate']), ('readings', '2027-01-01'))
        verdict, = [e for e in self.items['flt-speedrun']['events'] if e['report'] == report]
        self.assertIn('timed out', verdict['note'])
        app = (calendar.ROOT / 'calendar/app.js').read_text(encoding='utf8')
        for name in ('checks', 'book', 'schur'):
            self.assertIn(name+'/index.html', app)
            self.assertTrue((calendar.ROOT / 'calendar' / name / 'index.html').is_file())

    def test_january_morning(self):
        report, = [j for j, r in enumerate(self.data['reports'])
                   if r['url'].endswith('/morning-2027-01-01.md')]
        route = self.data['reports'][report]['route']
        self.assertEqual(route, ['ib-mA3sG1bs', 'bc4-1zymQdU'])
        self.assertEqual(sum(self.items[k]['duration'] for k in route), 510)
        self.assertTrue(self.items['nitride-depth']['beyondSilicon'])
        self.assertEqual(self.items['nitride-depth']['published'], '2026-12-31')
        for key, role in [('ma-spectrum', 'readings'), ('ramsey-59', 'readings'),
                          ('yong-histories', 'readings'), ('nitride-depth', 'readings'),
                          ('arithmetic-tensor-curve', 'updates'), ('flt-speedrun', 'updates'),
                          ('WnDyNPVCa5Y', 'references'), *[(k, 'recommendations') for k in route]]:
            event, = [e for e in self.items[key]['events'] if e['report'] == report]
            self.assertEqual((event['calendarDate'], event['role']), ('2027-01-01', role))
        self.assertIn('lines-0004', fermat.PAGE.read_text(encoding='utf8'))

    def test_tensor_curve(self):
        report, = [j for j, r in enumerate(self.data['reports'])
                   if r['url'].endswith('/year-end-2026-12-31.md')]
        video = self.items['WnDyNPVCa5Y']
        self.assertEqual(self.data['reports'][report]['route'], [video['id']])
        self.assertEqual(video['published'], '2027-01-01')
        self.assertEqual([m['seconds'] for m in video['moments']], [166, 509, 650, 782])
        for key, role in [(video['id'], 'recommendations'), ('arithmetic-tensor-curve', 'readings'),
                          ('euler-gamma', 'readings'), ('baez-p2', 'updates'), ('flt-speedrun', 'updates')]:
            event, = [e for e in self.items[key]['events'] if e['report'] == report]
            self.assertEqual(event['calendarDate'], '2026-12-31')
            self.assertEqual(event['role'], role)
        html = tensor_curve.PAGE.read_text(encoding='utf8')
        papers = tensor_curve.embedded(html)
        tensor_curve.check_papers(papers)
        self.assertIn(tensor_curve.PIN, html)
        self.assertEqual([p[2] for p in papers if p[0] in {'VII', 'XXIX'}], [218, 850])
        for moment in video['moments']:
            self.assertIn(f"{video['id']}&amp;t={moment['seconds']}s", html)

    def test_fermat_competition(self):
        reports = self.data['reports']
        correction, = [r for r in reports if r['url'].endswith('/fermat-speedrun-2026-12-31.md')]
        self.assertTrue(correction['correctionOnly'])
        events = self.items['flt-speedrun']['events']
        event, = [e for e in events if reports[e['report']] == correction]
        self.assertEqual(event['role'], 'corrections')
        self.assertIn('238,144,660,761', event['note'])

        html = fermat.PAGE.read_text(encoding='utf-8')
        rows = fermat.embedded(html)
        small, fast = fermat.audit(rows)
        self.assertEqual(fast['bytes'] - small['bytes'], 2925118)
        self.assertEqual(round(small['cost'] / fast['cost'], 1), 47.3)
        self.assertEqual(len(fermat.december(rows)), 99)
        self.assertEqual(len(fermat.january1(rows)), 100)
        self.assertEqual(len(rows), 101)
        for delta, winner in [(-1, small), (0, fast)]:
            eligible = [p for p in rows if p['bytes'] <= fast['bytes'] + delta]
            self.assertEqual(min(eligible, key=lambda p: p['cost']), winner)
        self.assertEqual(sum(any(entry == 76 for _, entry, _ in p['records']) for p in rows), 2)
        self.assertTrue(any({entry for _, entry, _ in p['records']} == {29, 30} for p in rows))
        for board, record in fermat.LAST.items():
            self.assertIn(f'/releases/tag/{board}-{record:04}', html)
            self.assertIn(f"{fermat.SCORES[board]:,}", html)

    def test_goriely_lecture(self):
        item = self.items['gnOr9TbViPk']
        self.assertEqual(item['categories'], ['ai-society', 'mathematics', 'ai-research'])
        self.assertEqual(item['duration'], 3736)
        self.assertEqual(item['published'], '2026-12-17')
        self.assertIn(2869, [m['seconds'] for m in item['moments']])
        self.assertTrue(any(self.data['reports'][e['report']]['url'].endswith(
            '/goriely-2026-12-17.md') for e in item['events']))

    def test_video_timestamp_bounds(self):
        self.ledger['items']['paths'].update(duration=4, moments=[dict(seconds=4, label='End')])
        with self.assertRaisesRegex(ValueError, 'Invalid video timestamp'):
            calendar.assemble(self.ledger)

    def test_music_research_and_cross_subject_evaluations(self):
        video = self.items['A5dqJqYgR70']
        self.assertEqual(video['categories'], ['ai-music', 'ai-research', 'ai-society'])
        self.assertEqual(video['duration'], 1031)
        self.assertEqual(video['published'], '2026-12-25')
        self.assertEqual(video['events'][0]['calendarDate'], '2026-12-25')
        self.assertIn(751, [moment['seconds'] for moment in video['moments']])
        self.assertIn('ai-music', self.items['lyria']['categories'])
        for key in ('A5dqJqYgR70', 'beyond-meter'):
            self.assertIn('Researcher evaluations', self.items[key]['tags'])

    def test_december_15_report(self):
        idx, report = next((n, r) for n, r in enumerate(self.data['reports'])
                           if r['url'].endswith('/digest-2026-12-15.md'))
        selected = [w for w in self.items.values()
                    if any(e['report'] == idx and e['role'] == 'recommendations'
                           for e in w['events'])]
        self.assertEqual(len(selected), 15)
        self.assertEqual(report['date'], '2026-12-15')
        self.assertEqual(self.items['KgFjC6g00oo']['published'], '2026-12-16')
        self.assertEqual(sum(self.items[k]['duration'] for k in report['route']), 1850)
        self.assertEqual(len(report['route']), 5)

    def test_dates_and_missing_sources(self):
        self.assertEqual(self.items['paths']['published'], '2026-12-12')
        self.assertNotIn('published', self.items['security'])
        self.assertIn('dynamic-weird-machine', self.items['security']['url'])
        self.assertEqual(self.items['tilings']['published'], '2026-11-19')
        with self.assertRaises(ValueError):
            calendar.day('2026-02-29')

    def test_recovered_history(self):
        reports = self.data['reports']
        self.assertEqual(self.data['start'], '2026-08-01')
        self.assertTrue({f'2026-{m:02}' for m in range(8, 13)}
                        <= {r['date'][:7] for r in reports})
        self.assertEqual(reports[self.items['gr-revised']['events'][0]['report']]['date'],
                         '2026-08-19')
        fluid = self.items['archive-navier-stokes-millennium-prize-announcement']
        events = {reports[e['report']]['date']: e for e in fluid['events']}
        self.assertTrue({'2026-09-11', '2026-09-18', '2026-10-30'} <= events.keys())
        self.assertEqual(events['2026-09-18']['role'], 'corrections')
        self.assertIn('volumetric', events['2026-09-18']['note'])
        self.assertIn('Audio Twin', self.data['undated'][0]['summary'])
        self.assertNotIn('date', self.data['undated'][0])
        moon = self.items['archive-moon']
        self.assertEqual(moon['published'], '2026-08-01')
        self.assertEqual(moon['events'][0]['role'], 'retrospective')
        self.assertEqual(reports[moon['events'][0]['report']]['date'], '2026-12-15')

    def test_single_timeline(self):
        for item in self.items.values():
            for event in item['events']:
                report_date = self.data['reports'][event['report']]['date']
                self.assertTrue(self.data['start'] <= event['calendarDate'] <= report_date)
                if event['role'] != 'retrospective':
                    self.assertEqual(event['calendarDate'], report_date)
        self.assertEqual(self.items['archive-moon']['events'][0]['calendarDate'], '2026-08-01')
        for source in (None, '2026-07-31', '2026-12-16'):
            self.ledger['items']['archive-moon']['published'] = source
            archive = calendar.assemble(self.ledger)
            moon = next(i for i in archive['items'] if i['id'] == 'archive-moon')
            self.assertEqual(moon['events'][0]['calendarDate'], '2026-12-15')

    def test_physics_and_electronics_backfill(self):
        idx = next(i for i, r in enumerate(self.data['reports'])
                   if r['url'].endswith('physics-electronics-2026-12-28.md'))
        dates = {i['id']: e['calendarDate'] for i in self.data['items']
                 for e in i['events'] if e['report'] == idx}
        self.assertEqual({s[:7] for s in dates.values()},
                         {f'2026-{m:02}' for m in range(8, 13)})
        self.assertEqual(dates['sic-ultraviolet'], '2026-12-14')
        self.assertEqual(dates['epc-low'], '2026-08-20')
        self.assertEqual(self.data['reports'][idx]['date'], '2026-12-28')
        self.assertIn('condensed-matter', self.items['triplet-chromium']['categories'])
        self.assertIn('physics', self.items['W9f1h89iTg0']['categories'])
        self.assertTrue(self.items['cnt-stretch']['beyondSilicon'])
        self.assertEqual(self.items['epc-100']['stage'], 'product')
        self.assertEqual(self.items['vl53lb']['stage'], 'samples')
        self.assertEqual(self.items['sic-wafer']['stage'], 'prototype')
        self.ledger['items']['vl53lb']['stage'] = 'expected'
        with self.assertRaisesRegex(ValueError, 'electronics stage'):
            calendar.assemble(self.ledger)

    def test_semiconductor_reading_and_instruments(self):
        guide = self.items['semiconductor-guide']
        self.assertTrue(guide['beyondSilicon'])
        self.assertIn('semiconductors/', guide['url'])
        self.assertIn('href="semiconductors/"', calendar.build())
        folder = calendar.ROOT / 'semiconductors'
        article = (folder / 'index.html').read_text(encoding='utf-8')
        for url in guide['related']:
            if url.endswith('.pdf'):
                path = folder / url.split('/')[-1]
                self.assertTrue(path.read_bytes().startswith(b'%PDF-'))
                self.assertIn(path.name, article)
        for key in ('DXYje2B04xE', '2GBXDwmsotI'):
            record = self.items[key]
            self.assertIn(record['url'], article)
            self.assertEqual(record['creator'], 'The Signal Path')
            self.assertEqual(record['events'][0]['role'], 'references')
            self.assertEqual(record['events'][0]['calendarDate'], '2026-12-28')

    def test_orphan_notes_and_paths(self):
        self.ledger['reports'][0]['notes'] = {'missing': 'test'}
        with self.assertRaisesRegex(ValueError, 'Orphan note'):
            calendar.assemble(self.ledger)
        for name in ('README.md', 'reports/history/../../README.md', 'local/reaction.md'):
            with self.assertRaises(ValueError):
                calendar.report_url(name)

    def test_lateholocene(self):
        report = next(r for r in self.data['reports'] if r['url'].endswith('hold-still-2026-12-16.md'))
        self.assertEqual(report['route'], ['5djT6VegKIo', 'yOimin9a0oU', 'y9RlD4GiNHY'])
        self.assertEqual(sum(self.items[i]['duration'] for i in report['route']), 740)
        self.assertEqual(report['feature'], self.items['y9RlD4GiNHY']['essay'])
        self.assertFalse(self.items['LQlMVAPjGEU'].get('essay'))
        self.assertIn('y9RlD4GiNHY', (calendar.ROOT / 'calendar/hold-still/index.html').read_text())

    def test_invalid_ledger(self):
        for key in ('bogus', 'beal'):
            ledger = calendar.load('digest')
            next(r for r in ledger['reports'] if 'beal' in r.get('updates', []))['updates'].append(key)
            with self.assertRaises(ValueError):
                calendar.assemble(ledger)
        self.ledger['items']['beal']['url'] = 'javascript:alert(1)'
        with self.assertRaises(ValueError):
            calendar.assemble(self.ledger)

    def test_offline_tab_icon(self):
        expected = (calendar.ROOT / 'calendar/favicon.svg').read_bytes()
        for page in [calendar.build(), *(
                calendar.with_favicon(path.read_text())
                for path in (calendar.ROOT / 'calendar').glob('*/index.html')
                if path.parent.name != 'dist')]:
            icons = re.findall(r'<link rel="icon" [^>]*href="data:image/svg\+xml;base64,([^"]+)"', page)
            self.assertEqual(len(icons), 1)
            self.assertEqual(b64decode(icons[0], validate=True), expected)

    def test_only_explicit_inputs_and_safe_embedding(self):
        allowed = {calendar.ROOT / 'data' / (name + '.json')
                   for name in ('works', 'drama', 'poems', 'digest')}
        allowed.update(calendar.ROOT / 'calendar' / name
                       for name in ('index.html', 'style.css', 'app.js', 'favicon.svg'))
        original = calendar.Path.read_text

        def read(path, *args, **kwargs):
            self.assertIn(path, allowed)
            if path.name == 'digest.json':
                self.ledger['items']['beal']['title'] = 'Test </script> & <text>'
                return json.dumps(self.ledger)
            return original(path, *args, **kwargs)

        with patch.object(calendar.Path, 'read_text', read):
            html = calendar.build()
        payload = re.search(r'<script id="data" type="application/json">(.*?)</script>', html)[1]
        self.assertNotIn('<', payload)
        self.assertIn('Test </script> & <text>', [w['title'] for w in json.loads(payload)['items']])


if __name__ == '__main__':
    unittest.main()
