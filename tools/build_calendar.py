"""Build the standalone digest from explicitly listed research files."""
import argparse
from base64 import b64encode
from datetime import date
import json
from pathlib import Path
from shutil import copyfile
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
GROUPS = {'arts', 'ai-research', 'ai-society', 'science', 'mathematics', 'ai-music',
          'physics', 'condensed-matter', 'electronics', 'semiconductors'}
ROLES = ('recommendations', 'updates', 'readings', 'references', 'studies', 'leads',
         'resources', 'corrections', 'retrospective')
REPO = 'https://github.com/rharriszzz/ai-works/blob/main/'


def check(value, message):
    if not value:
        raise ValueError(message)


def day(value):
    check(date.fromisoformat(value).isoformat() == value, f'Invalid date {value}')
    return value


def load(stem):
    return json.loads((ROOT / 'data' / (stem + '.json')).read_text(encoding='utf-8'))


def report_url(name):
    path = Path(name)
    check(path.parent in (Path('reports'), Path('reports/history'))
          and path.suffix == '.md' and (ROOT / path).is_file(), f'Unknown report {path}')
    return REPO + str(path)


def assemble(ledger):
    records = {}

    def add(key, item):
        check(key and key not in records, f'Duplicate item {key}')
        check(item['title'] and item['summary'] and item['creator'] and item['format'], key)
        check(item['categories'] and set(item['categories']) <= GROUPS, key)
        groups = set(item['categories'])
        if 'condensed-matter' in groups:
            check('physics' in groups, f'Missing physics category for {key}')
        if groups & {'electronics', 'semiconductors'}:
            check(item.get('stage') in {'product', 'samples', 'prototype', 'research'},
                  f'Unknown electronics stage for {key}')
        if item.get('beyondSilicon'):
            check('semiconductors' in groups and item.get('tags'), f'Missing material for {key}')
        if item.get('published'):
            day(item['published'])
        previous = -1
        for moment in item.get('moments', []):
            t = moment['seconds']
            check(type(t) is int and previous < t < item['duration']
                  and moment['label'].strip(), f'Invalid video timestamp for {key}')
            previous = t
        for url in [item.get('url'), item.get('essay'), *item.get('related', [])]:
            if url is not None:
                parsed = urlsplit(url)
                check(parsed.scheme == 'https' and parsed.hostname and not parsed.username, key)
        if item.get('url'):
            check(all(i.get('url') != item['url'] for i in records.values()), key)
        records[key] = dict(item, id=key, events=[])

    for w in load('works'):
        evidence = [' · '.join(w['analyzed'])]
        notes = [w['why_watch']]
        reading = w.get('close_reading')
        if reading:
            notes.append(reading['reading'])
        for session in ('session_2', 'session_3'):
            if session in w:
                e = w[session]
                evidence.append('Session ' + session[-1] + ' — ' + ' · '.join(e['evidence']))
                if e.get('reading'):
                    notes.append(e['reading'])
        add(w['youtube_id'], dict(
            title=w['short_title'], original=w['title'], creator=w['creator'],
            published=w['published_utc'], dateLabel='Uploaded (UTC)', url=w['url'],
            duration=w['duration_seconds'], format='Video', essay=reading['url'] if reading else None, medium=w['format'],
            categories=w.get('categories', ['arts']), tags=w['themes'], summary=w['synopsis'],
            **{k: w[k] for k in ('stage', 'beyondSilicon') if k in w},
            **({'moments': w['moments']} if w.get('moments') else {}),
            notes=notes, ai=w['ai_participation'], evidence=evidence, warning=w['warning'],
            related=[u for u in w['sources'][1:] if '&lc=' not in u]))
    for stem, fmt in [('poems', 'Poem'), ('drama', 'Play')]:
        for w in load(stem):
            add(w['url'], dict(
                title=w['title'], creator=w.get('poet') or w['creator'], format=fmt,
                published=w['published'], dateLabel='Edition or premiere', url=w['url'],
                categories=['arts'], tags=w['themes'], summary=w['why_read'],
                notes=[w['publication']] + ([w['scansion']] if 'scansion' in w else []),
                ai=w['ai_participation'], evidence=[w['evidence']], related=w.get('sources', [])))
    for key, row in ledger['items'].items():
        add(key, row)

    reports = []
    for n, entry in enumerate(ledger['reports']):
        path = Path(entry['path'])
        check(set(entry) <= {'title', 'path', 'date', 'route', 'notes', 'anchor', 'feature', *ROLES}, str(path))
        url = report_url(entry['path'])
        date_str = day(entry['date'])
        check(date_str >= ledger['start'], f'Before start: {date_str}')
        if 'anchor' in entry:
            url += '#' + entry['anchor']
        elif path.stem == date_str[:7]:
            d = date.fromisoformat(date_str)
            url += f'#{d:%B}-{d.day}'.lower()
        reports.append(dict(title=entry['title'], url=url, date=date_str))
        notes = entry.get('notes', {})
        seen = set()
        for role in ROLES:
            for key in entry.get(role, []):
                check(key in records and key not in seen, f'{path}: duplicate or missing {key}')
                seen.add(key)
                # Place retrospective discoveries in their original month when possible.
                source_day = records[key].get('published')
                use_source_day = (role == 'retrospective' and source_day
                                  and ledger['start'] <= source_day <= date_str)
                event = dict(report=n, role=role,
                             calendarDate=source_day if use_source_day else date_str)
                if key in notes:
                    check(isinstance(notes[key], str) and notes[key].strip(), key)
                    event['note'] = notes[key]
                records[key]['events'].append(event)
        check(set(notes) <= seen, f'Orphan note in {path}')
        if seen and seen == set(entry.get('corrections', [])):
            reports[n]['correctionOnly'] = True
        if 'feature' in entry:
            check(entry['feature'] and any(records[k].get('essay') == entry['feature'] for k in seen),
                  f'Unknown feature in {path}')
            reports[n]['feature'] = entry['feature']
        route = entry.get('route', [])
        check(len(set(route)) == len(route) and set(route) <= seen, f'Bad route in {path}')
        if route:
            check(all(records[key].get('duration') for key in route), f'Missing runtime in {path}')
            reports[n]['route'] = route
        check(seen, f'Empty report {path}')

    for key, item in records.items():
        check(item['events'], f'Assign a dated report to {key} in data/digest.json')
    undated = [dict(title=u['title'], summary=u['summary'], url=report_url(u['path']))
               for u in ledger.get('undated', [])]
    return dict(start=day(ledger['start']), reports=reports,
                items=list(records.values()), undated=undated)


def with_favicon(html):
    """Keep the main calendar and each individual article portable offline."""
    icon = (ROOT / 'calendar' / 'favicon.svg').read_text(encoding='utf-8').encode('utf-8')
    uri = 'data:image/svg+xml;base64,' + b64encode(icon).decode('ascii')
    tag = f'<link rel="icon" type="image/svg+xml" sizes="any" href="{uri}">'
    return html.replace('<title>', tag + '\n<title>', 1)


def build():
    archive = assemble(load('digest'))
    payload = json.dumps(archive, ensure_ascii=False, separators=(',', ':')).replace('<', r'\u003c')
    template = (ROOT / 'calendar' / 'index.html').read_text(encoding='utf-8')
    return (with_favicon(template).replace('/*STYLE*/', (ROOT / 'calendar/style.css').read_text())
            .replace('/*SCRIPT*/', (ROOT / 'calendar/app.js').read_text())
            .replace('/*ARCHIVE*/', payload))


if __name__ == '__main__':
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument('--output', type=Path, default=ROOT / 'calendar/dist/index.html')
    dest = args.parse_args().output
    html = build()
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(html, encoding='utf-8')
    for page in ('leak', 'digit', 'hold-still', 'rectangles', 'pawns', 'worm', 'ant', 'hear', 'sardines', 'hanoi', 'drums', 'empty', 'districts', 'bsd', 'beeps', 'six', 'cycles', 'signs', 'tromino', 'cube-walk', 'tables', 'friends', 'division', 'matching', 'triangles', 'packing', 'curve', 'pinwheel', 'cubes', 'genus', 'wake', 'earth-moon', 'flatten', 'magnets', 'cluster', 'fermat', 'tensor-curve', 'ramsey', 'sampling', 'checks', 'schur', 'book', 'waves', 'modes', 'gaps', 'seven', 'eight'):
        target = dest.parent / page / 'index.html'
        target.parent.mkdir(parents=True, exist_ok=True)
        source = (ROOT / 'calendar' / page / 'index.html').read_text(encoding='utf-8')
        target.write_text(with_favicon(source), encoding='utf-8')
    for filename in ('zeros.js', 'waves.js'):
        copyfile(ROOT / 'calendar' / 'waves' / filename, dest.parent / 'waves' / filename)
    copyfile(ROOT / 'calendar/modes/mixture.js', dest.parent / 'modes/mixture.js')
    copyfile(ROOT / 'calendar/wake/field.js', dest.parent / 'wake/field.js')
    for filename in ('catalog.js', 'solve.js'):
        copyfile(ROOT / 'calendar' / 'packing' / filename, dest.parent / 'packing' / filename)
    guide = dest.parent / 'semiconductors'
    guide.mkdir(parents=True, exist_ok=True)
    for filename in ('index.html', 'guide-2026-12-28.pdf'):
        copyfile(ROOT / 'semiconductors' / filename, guide / filename)
    print(f'Wrote {dest} ({dest.stat().st_size:,} bytes)')
