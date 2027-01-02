#!/usr/bin/env python3
"""Reproduce the finite waves. Defaults to an offline check of the published numbers.

Optional --tables expects local text files from
https://www.lmfdb.org/zeros/zeta/list?N=1&limit=10000
https://www-users.cse.umn.edu/~odlyzko/zeta_tables/zeros1
"""
from argparse import ArgumentParser
from decimal import Decimal
from hashlib import sha256
from math import cos, fsum, log, pi, sin, sqrt
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'calendar/waves/zeros.js'
CUTOFFS = (100, 500, 2000, 8000)
PREFIX = '// First 7,831 positive zeta zero heights in nanounits. Rounded from LMFDB.\nconst ordinates = '
HASH = '5f11902d4fd8d77f5247ea6f43da075e55f873602f0c4e95f91b1d13a162e2a8'


def require(test, message):
    if not test:
        raise ValueError(message)


def from_tables(lmfdb, odlyzko):
    heights = []
    for n, row in enumerate(lmfdb.read_text().splitlines(), 1):
        i, height = row.split()
        require(int(i) == n, f'Wrong index at {n}')
        heights.append(Decimal(height))
    other = [Decimal(line) for line in odlyzko.read_text().splitlines()[:10000]]
    require(len(heights) == len(other) == 10000, 'Need the first 10,000 in both tables')
    differences = [abs(x - y) for x, y in zip(heights, other)]
    require(max(differences) <= Decimal('3e-9'), 'Tables disagree')
    require(all(x < y for x, y in zip(heights, heights[1:])), 'Unsorted heights')
    print(f'Largest difference among 10,000 pairs: {max(differences):.5E}')
    end = next(i for i, z in enumerate(heights) if z >= max(CUTOFFS))
    return [round(h * 10**9) for h in heights[:end + 1]]


def encode(numbers):
    rows = [','.join(map(str, numbers[i:i + 8])) for i in range(0, len(numbers), 8)]
    return PREFIX + '[\n' + ',\n'.join(rows) + '\n];\n'


def read_data():
    text = DATA.read_text()
    require(sha256(text.encode()).hexdigest() == HASH, 'Unexpected data digest')
    values = json.loads(text.removeprefix(PREFIX).removesuffix(';\n'))
    require(len(values) == 7831 and all(type(v) == int and 0 < v < 2**53 for v in values),
            'Invalid nanounits')
    return [v / 1e9 for v in values]


def wave(zeros, T, x, c=0):
    """At x exp(c/T). Repeated ordinates automatically count with multiplicity."""
    phase = log(x) + c / T
    return -4 * pi / T * fsum((1 - z / T) * cos(z * phase) for z in zeros if z < T)


def base(n):
    """Prime base of an integer power, or None if it has distinct factors."""
    if n < 2:
        return None
    p = next(d for d in range(2, n + 1) if n % d == 0)
    while n % p == 0:
        n //= p
    return p if n == 1 else None


def target(n, c=0):
    p = base(n)
    factor = (sin(c / 2) / (c / 2))**2 if c else 1
    return factor * log(p) / sqrt(n) if p else 0.0


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--tables', type=Path, nargs=2, metavar=('LMFDB', 'ODLYZKO'))
    parser.add_argument('--write', action='store_true', help='refresh data from the two tables')
    args = parser.parse_args()
    if args.write and not args.tables:
        parser.error('--write needs both --tables')
    if args.tables:
        text = encode(from_tables(*args.tables))
        require(sha256(text.encode()).hexdigest() == HASH, 'Unexpected table digest')
        if args.write:
            DATA.write_text(text)
        require(DATA.read_text() == text, 'Public file differs')
    heights = read_data()
    require(heights[-2] < max(CUTOFFS) < heights[-1], 'Missing the upper boundary')
    print('    T   zeros       at 6       at 8      at 9     8 at −3π   8 at +3π')
    for T in CUTOFFS:
        full = [z for z in heights if z < T]
        values = [wave(full, T, n) for n in (6, 8, 9)]
        values.extend(wave(full, T, 8, sign * 3 * pi) for sign in (-1, 1))
        print(f'{T:5d} {len(full):7d}', ' '.join(f'{v:10.7f}' for v in values))
    print('Limit        ', ' '.join(f'{target(n, c):10.7f}'
          for n, c in [(6, 0), (8, 0), (9, 0), (8, -3*pi), (8, 3*pi)]))


if __name__ == '__main__':
    main()
