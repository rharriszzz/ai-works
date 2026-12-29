"""Compare MIT's Family 387 register with the machine timelines and patch manifest.

Run with python3 tools/bsd_timelines.py. This checks the public records only.
No Lean build or proof export is required.
"""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from hashlib import sha256
import re
from urllib.request import urlopen

from check_full_bsd import Tables, URL

# Final full runs only. q-st and q-sbsd are preliminary two-check experiments.
RUNS = {
    'NumberFieldBSD': 'q-nfbsd',
    'AbelianVarietyLFunctionNonvanishing': 'q-avl',
    'StrongBSD': 'r-sbsd',
    'FCStrongBSD': 'q-fcbsd',
    'EllipticCurveRiemannHypothesis': 'erh',
    'ConjugateEigenformRanks': 'q-conj',
    'EquivariantBSDRank': 'q-equiv',
    'SatoTate': 'r-st',
    'MonodromyIndependence': 'mono',
    'PrescribedSha': 'q-sha',
    'KatoMainConjecture': 'q-kato',
}
COLUMNS = {
    'challenge export': 'challenge-export', 'comparator': 'comparator',
    'con-leche --compare': 'con-leche-compare', 'con-ron --compare': 'con-ron-compare',
    'Lean paranoid': 'lean-paranoid', 'nanoda': 'nanoda',
    'con-leche': 'con-leche-v4.37', 'con-ron': 'con-ron-v4.37',
}


def download(path):
    with urlopen(URL + path, timeout=30) as response:
        return response.read()


def compare(name, row, text):
    """Match each process by name, exit status and UTC minute. Preserve declines."""
    events = {}
    for stamp, program, status in re.findall(
            r'^(\S+) ' + re.escape(name) + r'-(\S+) exit=(\d+)$', text, re.M):
        if program in events:
            raise ValueError(f'{name} duplicate event for {program}')
        events[program] = (datetime.fromisoformat(stamp), int(status))
    for column, program in COLUMNS.items():
        stamp, status = events[program]
        label = stamp.strftime('%d %b %H:%M UTC')
        if status or not row[column].startswith('pass exit 0') or label not in row[column]:
            raise ValueError(f'{name} {program} disagrees with {row[column]} at {stamp}')
    if set(events) != set(COLUMNS.values()) | {'con-leche', 'con-ron'}:
        raise ValueError(f'Unexpected set of checks for {name}')
    for old in ('con-leche', 'con-ron'):
        if events[old][1] != 2:
            raise ValueError(f'Review legacy {old} status for {name}')
    return max(events[p][0] for p in COLUMNS.values())


def check_patches():
    manifest = download('patches/SHA256SUMS').decode().splitlines()
    checks = {line.split()[1]: line.split()[0] for line in manifest}
    for filename in ['0001-support-opacity.patch', '0002-local-field-conversions.patch',
                     'combined.diff']:
        body = download('patches/' + filename)
        if sha256(body).hexdigest() != checks[filename]:
            raise ValueError(f'Checksum mismatch for {filename}')
        if filename == 'combined.diff':
            lines = body.decode().splitlines()
    # Inspect the paths and line counts in the combined diff.
    files = []
    for line in lines:
        if line.startswith('diff --git '):
            _, _, a, b = line.split()
            if a[2:] != b[2:] or not a.startswith('a/lean/OAI/NumberTheory/BirchSwinnertonDyer/BSD/'):
                raise ValueError(f'Unexpected change in {line}')
            files.append(a[2:])
    added = sum(s.startswith('+') and not s.startswith('+++ ') for s in lines)
    removed = sum(s.startswith('-') and not s.startswith('--- ') for s in lines)
    if (len(set(files)), added, removed) != (6, 31, 12):
        raise ValueError('Review the combined diff')
    print('Three checksums match. Six solution files changed, +31/-12.')


def main():
    parser = Tables()
    parser.feed(download('').decode())
    table, = (t for t in parser.tables if t and t[0][:3] ==
              ['Challenge', 'challenge export', 'comparator'])
    labels, *rows = table
    if set(labels[1:]) != set(COLUMNS) or len(rows) != len(RUNS):
        raise ValueError('Review table structure')
    records = {row[0].split()[0]: dict(zip(labels, row, strict=True)) for row in rows}
    if records.keys() != RUNS.keys():
        raise ValueError('Review list of challenges')
    paths = [f'record/check-{run}/timeline.txt' for run in RUNS.values()]
    with ThreadPoolExecutor(3) as pool:
        for name, log in zip(RUNS, pool.map(download, paths), strict=True):
            end = compare(name, records[name], log.decode())
            print(f'{name} 8/8 through {end.isoformat()}')
    print('88 exits and minutes match. 22 older checker invocations exited 2 separately.')
    check_patches()


if __name__ == '__main__':
    main()
