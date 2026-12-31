"""Check the polynomials in daesaka's Hexagon 2612.12949v1 against the logs.

With no file, print the q=7 example. Optionally supply the public ZIP at
https://github.com/daesaka/langton-terminal-highway-verification/tree/8cf4746118cb0bac3fde7e62fd5442e592d119ac
This reads data only. It does not regenerate the compressed ant trajectories.
"""
import argparse
from hashlib import sha256
import json
from zipfile import ZipFile


def poly(q, *coefficients):
    result = 0
    for c in coefficients:
        result = q*result + c
    return result


def visits(q):
    if q < 7:
        raise ValueError(q)
    a = poly(q, 1, -13, 58, -70, -207, 670, -500, -87, 41, 0)
    b = poly(q, 2, -26, 116, -142, -399, 1321, -1072, -30, 77, 0)
    c = poly(q, 1, -17, 114, -358, 348, 1078, -3985, 5279, -2765, -32, 168, 0)
    return [0, q, 2*q, q*q, q**3-3*q, q*(q*q+q-5), 2*q*(q*q-4),
            a, a+q, b, b+q, c]


def period(q):
    return poly(q, 2, -33, 207, -557, 190, 2449, -5769, 5196, -1671, 3, -20, 4)


def preperiod(q):
    return poly(q, 3, -39, 174, -214, -591, 1972, -1644, 27, 114, 1)


def audit(z):
    manifest = z.read('SHA256SUMS').decode().splitlines()
    covered = set()
    for line in manifest:
        digest, name = line.split(maxsplit=1)
        if digest != sha256(z.read(name)).hexdigest():
            raise ValueError(name)
        covered.add(name)
    if covered != set(z.namelist()) - {'SHA256SUMS'}:
        raise ValueError('Incomplete manifest')
    runs = json.loads(z.read('optimize/final_results.json'))['records']
    origins = json.loads(z.read('origin_audit/results.json'))['records']
    if sorted(row['q'] for row in runs) != list(range(7, 535)):
        raise ValueError('Unexpected period range')
    if sorted(row['q'] for row in origins) != list(range(7, 65)):
        raise ValueError('Unexpected return range')
    for row in runs:
        q = row['q']
        data = z.read(row['source']).decode().splitlines()
        logs = [line for line in data if line.startswith('PERMANENT_RESULT ')]
        if len(logs) != 1:
            raise ValueError(row['source'])
        fields = logs[0].split()[1:]
        found = dict(zip(fields[::2], map(int, fields[1::2])))
        if (found['q'] != q or found['result'] != 1 or found['checked'] != row['checks']
                or found['period'] != period(q) or row['period'] != period(q)
                or found['prefix'] != row['prefix']):
            raise ValueError(f'Period at {q}')
    for row in origins:
        q = row['q']
        log = z.read(f'origin_audit/trie{q}.log').decode().strip()
        head, times = log.split(' times ')
        if (not head.startswith(f'ORIGIN q {q} count 12 ')
                or visits(q) != list(map(int, times.split())) or visits(q) != row['times']):
            raise ValueError(f'Visits at {q}')
    return len(covered), len(runs), len(origins)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', nargs='?')
    args = parser.parse_args()
    print('Origin visits at q = 7:', visits(7))
    print('Preperiod and period:', preperiod(7), period(7))
    if args.archive:
        with ZipFile(args.archive) as z:
            print('File hashes, period logs, origin logs:', audit(z))
