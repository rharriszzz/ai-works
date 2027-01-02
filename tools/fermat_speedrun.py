"""Rebuild the January 2 FLT comparison and verify the two archived views."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import re

PAGE = Path(__file__).resolve().parents[1] / 'calendar/fermat/index.html'
DATA = '<script type="application/json" id="proofs">\n'
LAST = {'main': 38, 'axioms': 35, 'tokens': 47, 'lines': 6, 'cost': 21}
COUNTER = {'lean': '4.36.0', 'counter': 'DynamoRIO 11.3.0'}
SCORES = {'main': 13063973, 'axioms': 33334215, 'tokens': 537605,
          'lines': 55321, 'cost': 238144660761}
JAN1_LAST = dict(LAST, axioms=34, lines=4)
JAN1_SCORES = dict(SCORES, axioms=35095400, lines=56471)
DEC_LAST = dict(JAN1_LAST, main=37, lines=3)
DEC_SCORES = dict(JAN1_SCORES, main=13772481, lines=56878)


def edition(dec31, jan1):
    if dec31:
        return DEC_LAST, DEC_SCORES, 99
    if jan1:
        return JAN1_LAST, JAN1_SCORES, 100
    return LAST, SCORES, 101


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


def display_name(submitter):
    """The ledger expands the organizer's two accounts, unlike the release files."""
    return 'Andrew Sutherland' if submitter in ('AVSagents', 'AVScodex') else submitter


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
    rec['submitter'] = display_name(rec['submitter'])
    row = dict(row, submitter=display_name(row['submitter']))
    if tag == 'axioms-0035':
        rec['summary'] = rec['summary'].replace('AVSagents in PR #114', 'Andrew Sutherland in PR #114')
    # The immutable metadata predates the model correction in pull request 120.
    if tag == 'main-0038' and row['models'] == ['GPT-6.3 Astra (Codex)']:
        require(rec['models'] == ['GPT-6 (Codex)'], tag + ' original model')
        rec['models'] = row['models']
    require(all(row[k] == v for k, v in rec.items()), tag + ' metadata')
    require(verdict['score'] == score(row) and verdict['total'] == row['total']
            and verdict['main'] == dict(row['fields'], score=row['score'])
            and verdict['export']['sha256'] == row['export']['sha256'], tag + ' verdict')
    expected = {'lean', 'con-ron'} | ({'con-leche'} if row['board'] == 'lines' else set())
    require({k['id'] for k in verdict['kernels'] if k['result'] == 'pass'} == expected,
            tag + ' kernels')


def snapshot(ledger, counts=None, releases=None, *, dec31=False, jan1=False):
    """Use the contest's own cost record when available, then its auxiliary counts."""
    require(ledger['schema'] == 2, 'Unexpected schema')
    if counts is not None:
        require(all(counts[k] == v for k, v in COUNTER.items()), 'Auxiliary counter')
    groups = {}
    official = {}
    limits, scores, _ = edition(dec31, jan1)
    for board, last in limits.items():
        records = ledger['boards'][board][:last + 1]
        require(len(records) == last + 1, board)
        for idx, row in enumerate(records):
            tag = f'{board}-{idx:04}'
            require((row['record'], row['board']) == (idx, board), tag)
            require(size(row['total']) == row['total']['score']
                    and size(row['fields']) == row['score'], tag + ' bytes')
            if idx == last:
                require(score(row) == scores[board], tag + ' winner')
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
            proof['records'].append([tag, row['entry'], display_name(row['submitter'])])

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


def audit(rows, *, dec31=False, jan1=False):
    limits, scores, n = edition(dec31, jan1)
    require(len(rows) == len({p['sha256'] for p in rows}) == n, f'Expected {n} exports')
    tags = [tag for p in rows for tag, _, _ in p['records']]
    require(sorted(tags) == sorted(f'{b}-{i:04}' for b, n in limits.items() if b != 'lines'
                                   for i in range(n + 1)), 'Missing or duplicate board record')
    require(all(0 < p['bytes'] < 2**53 and 0 < p['cost'] < 2**53 for p in rows), 'Bad score')
    ordered = sorted(rows, key=lambda p: (p['bytes'], p['cost']))
    require(ordered == rows, 'Rows out of order')
    small, fast = frontier(rows)
    archived = jan1 or dec31
    require(small == rows[0] and fast == rows[3 if archived else 4], 'Unexpected frontier')
    small_cost = 13620830013636 if archived else 11253713137253
    require((small['bytes'], small['cost']) == (scores['axioms'], small_cost)
            and (fast['bytes'], fast['cost']) == (36259333, 238144660761), 'Unexpected scores')
    require(all(any(q['bytes'] < p['bytes'] and q['cost'] < p['cost']
                    for q in (small, fast)) for p in rows if p not in (small, fast)),
            'Another export survives the strict test')
    if not archived:
        require(small['records'] == [['axioms-0035', 103, 'Andrew Sutherland']], 'Entry 103')
        audit(january1(rows), jan1=True)
    elif jan1:
        require(rows[20]['records'] == [['main-0038', 101, 'Andrew Sutherland']], 'Entry 101')
        require((rows[20]['bytes'], rows[20]['cost']) == (138473462, 4754631154107),
                'Entry 101 measurements')
        audit(december(rows), dec31=True)
    return small, fast


def january1(rows):
    return [p for p in rows if not any(t == 'axioms-0035' for t, _, _ in p['records'])]


def december(rows):
    return [p for p in january1(rows) if not any(t == 'main-0038' for t, _, _ in p['records'])]


def embedded(html):
    return json.loads(html.split(DATA, 1)[1].split('</script>', 1)[0])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('ledger', type=Path, nargs='?', help='Official records.json')
    parser.add_argument('--instructions', type=Path, help='Official auxiliary instructions.json')
    parser.add_argument('--releases', type=Path, help='Directory with release metadata and verdicts')
    parser.add_argument('--write', action='store_true', help='Replace only the embedded observations')
    archive = parser.add_mutually_exclusive_group()
    archive.add_argument('--dec31', action='store_true', help='Verify the December 31 chart only')
    archive.add_argument('--jan1', action='store_true', help='Verify the January 1 chart only')
    args = parser.parse_args()
    if args.write and (args.dec31 or args.jan1):
        parser.error('Archived views share the January 2 data. Verify them without --write.')
    html = PAGE.read_text(encoding='utf8')
    def displayed():
        data = embedded(html)
        return december(data) if args.dec31 else january1(data) if args.jan1 else data

    if args.ledger:
        counts = json.loads(args.instructions.read_bytes()) if args.instructions else None
        rows = snapshot(json.loads(args.ledger.read_bytes()), counts, args.releases,
                        dec31=args.dec31, jan1=args.jan1)
    elif args.write or args.instructions or args.releases:
        parser.error('Provide the official ledger for this option')
    else:
        rows = displayed()
    small, fast = audit(rows, dec31=args.dec31, jan1=args.jan1)
    if args.write:
        before, tail = html.split(DATA, 1)
        data = ',\n'.join(json.dumps(r, ensure_ascii=False, separators=(',', ':')) for r in rows)
        html = before + DATA + '[\n' + data.replace('<', r'\u003c') + '\n]\n</script>' + tail.split('</script>', 1)[1]
        PAGE.write_text(html, encoding='utf8')
    require(displayed() == rows, 'Embedded points differ from the ledger')
    print(f"{len(rows)} distinct exports with counts. {fast['bytes']-small['bytes']:,} extra bytes "
          f"({fast['bytes']/small['bytes']-1:.4%}), {small['cost']/fast['cost']:.6f}× as many "
          "instructions for the smaller proof.")


if __name__ == '__main__':
    main()
