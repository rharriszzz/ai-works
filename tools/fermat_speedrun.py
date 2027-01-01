"""Rebuild or verify the 31 December FLT speedrun comparison from public records."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import re

PAGE = Path(__file__).resolve().parents[1] / 'calendar/fermat/index.html'
DATA = '<script type="application/json" id="proofs">\n'
LAST = {'main': 37, 'axioms': 34, 'tokens': 47, 'lines': 3, 'cost': 21}
COUNTER = {'lean': '4.36.0', 'counter': 'DynamoRIO 11.3.0'}
SCORES = {'main': 13772481, 'axioms': 35095400, 'tokens': 537605,
          'lines': 56878, 'cost': 238144660761}


def require(ok, why):
    if not ok:
        raise ValueError(why)


def size(fields):
    return sum(fields[k + 'Bytes'] for k in ('level', 'expr', 'decl'))


def score(row):
    board = row['board']
    return {'main': lambda: row['score'],
            'axioms': lambda: row['total']['score'],
            'cost': lambda: row['cost']['instructions'],
            'lines': lambda: row['lines']['lines'],
            'tokens': lambda: row['source']['tokens']}[board]()


def check_release(folder, tag, row):
    meta = json.loads((folder / (tag + '.json')).read_bytes())

    def asset(name):
        data = (folder / (tag + '-' + name)).read_bytes()
        info, = [a for a in meta['assets'] if a['name'] == name]
        require(info['digest'] == 'sha256:' + sha256(data).hexdigest(), tag + ' ' + name)
        return json.loads(data)

    rec = asset('record.json')
    verdict = asset('verdict.json')
    require(meta['tag_name'] == tag and verdict['valid'] and verdict['verdict'] == 'record', tag)
    # The public site expands the organizer's account to his name.
    if rec['submitter'] == 'AVSagents':
        rec['submitter'] = 'Andrew Sutherland'
    require(all(row[k] == v for k, v in rec.items()), tag + ' metadata')
    require(verdict['score'] == score(row) and verdict['total'] == row['total']
            and verdict['main'] == dict(row['fields'], score=row['score'])
            and verdict['export']['sha256'] == row['export']['sha256'], tag + ' verdict')
    expected = {'lean', 'con-ron'} | ({'con-leche'} if row['board'] == 'lines' else set())
    require({k['id'] for k in verdict['kernels'] if k['result'] == 'pass'} == expected,
            tag + ' kernels')


def snapshot(ledger, counts=None, releases=None):
    """Use the contest's own cost record when available, then its auxiliary counts."""
    require(ledger['schema'] == 2, 'Unexpected schema')
    if counts is not None:
        require(all(counts[k] == v for k, v in COUNTER.items()), 'Auxiliary counter')
    groups = {}
    official = {}
    for board, last in LAST.items():
        records = ledger['boards'][board][:last + 1]
        require(len(records) == last + 1, board)
        for idx, row in enumerate(records):
            tag = f'{board}-{idx:04}'
            require((row['record'], row['board']) == (idx, board), tag)
            require(size(row['total']) == row['total']['score']
                    and size(row['fields']) == row['score'], tag + ' bytes')
            if idx == last:
                require(score(row) == SCORES[board], tag + ' winner')
                if releases:
                    check_release(releases, tag, row)
            if board == 'lines':
                require(row.get('kernel_instructions') is None, tag + ' different base')
                continue
            key = row['export']['sha256']
            require(re.fullmatch('[0-9a-f]{64}', key), tag + ' export')
            if board == 'cost':
                require(all(row['cost'][k] == v for k, v in COUNTER.items()), tag + ' counter')
                official[key] = score(row)
            proof = groups.setdefault(key, dict(bytes=row['total']['score'],
                                               cost=row['kernel_instructions'], records=[]))
            require(proof['bytes'] == row['total']['score']
                    and proof['cost'] == row['kernel_instructions'], tag + ' inconsistent export')
            proof['records'].append([tag, row['entry'], row['submitter']])

    for key, proof in groups.items():
        if key in official:
            require(official[key] == proof['cost'], 'Wrong cost record')
        elif counts is not None:
            require(counts['exports'][key] == proof['cost'], 'Wrong auxiliary count')
        proof['sha256'] = key
    return sorted(groups.values(), key=lambda p: (p['bytes'], p['cost'], p['sha256']))


def frontier(rows):
    """Minimize both coordinates. A tie in one needs strict improvement in the other."""
    return [p for p in rows if not any(
        q['bytes'] <= p['bytes'] and q['cost'] <= p['cost'] and
        (q['bytes'] < p['bytes'] or q['cost'] < p['cost']) for q in rows)]


def audit(rows):
    require(len(rows) == len({p['sha256'] for p in rows}) == 99, 'Expected 99 exports')
    tags = [tag for p in rows for tag, _, _ in p['records']]
    require(sorted(tags) == sorted(f'{b}-{i:04}' for b, n in LAST.items() if b != 'lines'
                                   for i in range(n + 1)), 'Missing or duplicate board record')
    require(all(0 < p['bytes'] < 2**53 and 0 < p['cost'] < 2**53 for p in rows), 'Bad score')
    ordered = sorted(rows, key=lambda p: (p['bytes'], p['cost']))
    require(ordered == rows, 'Rows out of order')
    small, fast = frontier(rows)
    require(small == rows[0] and fast == rows[3], 'Unexpected frontier')
    require((small['bytes'], small['cost']) == (35095400, 13620830013636)
            and (fast['bytes'], fast['cost']) == (36259333, 238144660761), 'Unexpected scores')
    require(all(any(q['bytes'] < p['bytes'] and q['cost'] < p['cost']
                    for q in (small, fast)) for p in rows if p not in (small, fast)),
            'Another export survives the strict test')
    return small, fast


def embedded(html):
    return json.loads(html.split(DATA, 1)[1].split('</script>', 1)[0])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('ledger', type=Path, nargs='?', help='Official records.json')
    parser.add_argument('--instructions', type=Path, help='Official auxiliary instructions.json')
    parser.add_argument('--releases', type=Path, help='Directory with release metadata and verdicts')
    parser.add_argument('--write', action='store_true', help='Replace only the embedded observations')
    args = parser.parse_args()
    html = PAGE.read_text(encoding='utf8')
    if args.ledger:
        counts = json.loads(args.instructions.read_bytes()) if args.instructions else None
        rows = snapshot(json.loads(args.ledger.read_bytes()), counts, args.releases)
    elif args.write or args.instructions or args.releases:
        parser.error('Provide the official ledger for this option')
    else:
        rows = embedded(html)
    small, fast = audit(rows)
    if args.write:
        before, tail = html.split(DATA, 1)
        data = ',\n'.join(json.dumps(r, ensure_ascii=False, separators=(',', ':')) for r in rows)
        html = before + DATA + '[\n' + data.replace('<', r'\u003c') + '\n]\n</script>' + tail.split('</script>', 1)[1]
        PAGE.write_text(html, encoding='utf8')
    require(embedded(html) == rows, 'Embedded points differ from the ledger')
    print(f"{len(rows)} distinct exports with counts. {fast['bytes']-small['bytes']:,} extra bytes "
          f"({fast['bytes']/small['bytes']-1:.4%}), {small['cost']/fast['cost']:.6f}× as many "
          "instructions for the smaller proof.")


if __name__ == '__main__':
    main()
