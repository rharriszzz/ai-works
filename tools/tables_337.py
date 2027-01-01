"""Check the tables in Nelson, Hexagon 2612.13621v1, without its grading code.

The two base rows are from the section 'The cyclic case'. A lookup only needs
the six lists of differences. Pass a directory of exported CSVs to also
audit all twenty designs by recording each guest's tablemates in a bit set.
"""
from argparse import ArgumentParser
from itertools import permutations
from pathlib import Path

ORDERS = (337, 736, 785, 1065, 1128, 1177, 1233, 1240, 1296, 1345,
          1401, 1408, 1457, 1464, 1513, 1520, 1737, 2241, 3305, 3473)
SEEDS = ((0, 1, 10, 53, 190, 237, 257, 298), (0, 4, 27, 35, 170, 199, 277, 295))


def rows():
    for seed in SEEDS:
        for factor in (1, 128, 128**2):
            yield tuple(x*factor % 337 for x in seed)


def shift(row, s):
    return tuple((x+s) % 337 for x in row)


def table(a, b):
    if not (0 <= a < 337 and 0 <= b < 337 and a != b):
        raise ValueError('choose two different numbers from 0 to 336')
    matches = [shift(row, a-x) for row in rows() for x, y in permutations(row, 2)
               if (y-x) % 337 == (b-a) % 337]
    only, = matches
    return only


def audit(v, blocks):
    """Rows need not be in any particular order. Use bit k for guest k."""
    friends = [0]*v
    total = 0
    for block in blocks:
        if len(block) != 8 or len(set(block)) != 8 or min(block) < 0 or max(block) >= v:
            raise ValueError(('invalid block', block))
        mask = sum(1 << i for i in block)
        for i in block:
            others = mask ^ (1 << i)
            if others & friends[i]:
                raise ValueError(('already met', i, block))
            friends[i] |= others
        total += 1
    all_guests = (1 << v)-1
    if any((f | (1 << i)) != all_guests for i, f in enumerate(friends)):
        raise ValueError('missing pair')
    if 56*total != v*(v-1):
        raise ValueError('wrong table count')
    return total


def verify_exports(folder):
    total = 0
    for v in ORDERS:
        with (folder/f'{v}.csv').open() as f:
            blocks = (tuple(map(int, row.split(','))) for row in f)
            if v == 337:
                blocks = list(blocks)
                if blocks != [shift(r, s) for r in rows() for s in range(v)]:
                    raise ValueError('cyclic ordering differs from the two published seeds')
            total += audit(v, blocks)
    return total, 28*total


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('exports', type=Path, nargs='?')
    parser.add_argument('--guests', type=int, nargs=2, default=(31, 62))
    args = parser.parse_args()
    print('337 guests, tables', audit(337, (shift(r, s) for r in rows() for s in range(337))))
    print('Their table', *table(*args.guests))
    if args.exports:
        print('Tables and pairs for all 20 orders', *verify_exports(args.exports))
