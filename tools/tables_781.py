"""Reconstruct and audit all five designs of Nelson, Hexagon 2701.01306v1.

The integers in SEEDS are a reformatting of the base rows from Section 4,
Christopher Nelson / Multitude, https://hexagonmath.org/2701.01306v1
(CC BY 4.0, https://creativecommons.org/licenses/by/4.0/). For 781 the
row lengths determine the omitted tags. No external libraries or input needed.
"""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from itertools import product
import json
from pathlib import Path

SEEDS = {
    445: (
        (35, 37, 44, 193, 271, 148),
        (129, 127, 100, 393, 381, 302),
        (0, 267, 151, 198, 339, 309, 412),
        (0, 187, 231, 246, 305, 415, 340),
        (0, 1, 36, 237, 146, 345, 296),
        (0, 17, 55, 247, 180, 348, 327),
    ),
    451: (
        (0, 164, 216, 284, 289, 386, 371),
        (0, 166, 219, 285, 325, 426, 367),
        (0, 189, 230, 251, 327, 425, 366),
        (0, 185, 238, 247, 320, 416, 352),
        (0, 49, 100, 250, 161, 316, 357),
        (0, 50, 205, 257, 356, 385),
    ),
    781: (
        (204, 457, 74, 255, 352, 137, 102, 523, 128, 633, 70, 59),
        (444, 649, 374, 711, 424, 341, 30, 319, 404, 165, 574, 23),
        (0, 129, 95, 209, 223, 256, 494),
        (0, 105, 371, 461, 619, 352, 542),
        (0, 525, 299, 77, 643, 136, 434),
        (0, 119, 683, 695, 272, 512, 704),
        (0, 99, 519, 123, 141, 261, 357),
        (0, 89, 365, 293, 151, 415, 187),
        (0, 195, 303, 243, 341, 713, 425),
        (0, 20, 164, 572, 286, 670, 538),
        (279, 664, 533, 477, 238, 47),
        (0, 49, 710, 78, 250, 263),
        (0, 625, 422, 210, 202, 359),
        (0, 61, 338, 462, 310, 143),
    ),
}

# Decompose the point number into digits. For 451 the last four digits
# are bits. Their addition is modulo two, not modulo four as for 445.
RADICES = {445: (3, 3, 3, 4, 4), 451: (3, 3, 3, 2, 2, 2, 2), 781: (61, 2, 2, 3)}


def rotate(v, point):
    a, b, z, *xy = point
    if v == 445:
        x, y = xy
        tail = (-y % 4, (x-y) % 4)
    else:
        # Multiplying the nonzero elements of F4 by a generator
        # cycles 01, 10 and 11.
        u, w, x, y = xy
        tail = (u ^ w, u, x ^ y, x)
    return (a, (a+b) % 3, (b+z) % 3, *tail)


def companion(v, row, turn, t):
    """Extra guest at a translated table, or None for an untagged row."""
    if v == 445 and row < 2:
        return 433 + (3*t[3] + 8*t[2] - 5*row) % 12
    if v == 451 and row == 5:
        for _ in range((-turn) % 3):
            t = rotate(v, t)
        return 433 + 6*turn + 3*t[-1] + (t[1]+t[2]) % 3
    if v == 781:
        _, u, w, z = t
        if row < 2:
            return 733 + 12*row + 6*u + 3*w + z
        if row >= 10:
            return 757 + 6*(row-10) + 3*u + z


def tables(v):
    rad = RADICES[v]
    group = list(product(*(range(b) for b in rad)))
    label = {t: i for i, t in enumerate(group)}
    special = len(group)
    cosets = defaultdict(list)
    for t, i in label.items():
        key = {445: (t[0], t[-2] % 2, t[-1] % 2), 451: t[:2], 781: t[0]}[v]
        cosets[key].append(i)
    for members in cosets.values():
        yield (*members, special)
    yield tuple(range(special, v))
    for i, seed in enumerate(SEEDS[v]):
        points = [group[x] for x in seed]
        for turn in range(3 if v != 781 and i >= 4 else 1):
            if turn:
                points = [rotate(v, p) for p in points]
            for t in group:
                guests = [label[tuple((a+b) % m for a, b, m in zip(p, t, rad))]
                          for p in points]
                extra = companion(v, i, turn, t)
                if extra is not None:
                    guests.append(extra)
                yield tuple(sorted(guests))


def plane(guests):
    """The 56 lines of the seven-by-seven affine plane."""
    if len(guests) != 49 or len(set(guests)) != 49:
        raise ValueError('Expected 49 different guests')
    for i in range(7):
        yield tuple(guests[7*i:7*i+7])
    for slope, intercept in product(range(7), repeat=2):
        yield tuple(guests[7*x + (slope*x + intercept) % 7] for x in range(7))


def split(groups, mask):
    """Each set bit replaces another group of 49. All other tables stay."""
    for g in groups:
        if len(g) == 49:
            replace = mask & 1
            mask >>= 1
            if replace:
                yield from plane(g)
                continue
        yield g
    if mask:
        raise ValueError('No such large table')


def audit(v, groups):
    """For each guest, use one bit for each person yet to be met."""
    unseen = [(1 << v) - 1 - (1 << i) for i in range(v)]
    profile = Counter()
    for table in groups:
        n = len(table)
        if n not in {7, 13, 19, 37, 49} or len(set(table)) != n:
            raise ValueError('Invalid table')
        if any(type(i) is not int or not 0 <= i < v for i in table):
            raise ValueError('Invalid guest')
        profile[n] += 1
        guests = sum(1 << i for i in table)
        for i in table:
            others = guests ^ (1 << i)
            if unseen[i] & others != others:
                raise ValueError('Repeated meeting')
            unseen[i] ^= others
    if any(unseen):
        raise ValueError('Missing meeting')
    return dict(sorted(profile.items()))


def main():
    ap = ArgumentParser(description=__doc__)
    ap.add_argument('folder', type=Path, nargs='?', help='Compare the author’s five exported lists')
    args = ap.parse_args()
    count = 0
    for v in RADICES:
        base = list(tables(v))
        n = sum(len(g) == 49 for g in base)
        for mask in ([0, 2**n-1] if n else [0]):
            name = str(v) + ('refined' if mask else '')
            groups = list(split(base, mask))
            print(name, len(groups), audit(v, groups))
            count += v*(v-1)//2
            if args.folder:
                other = json.loads((args.folder/(name+'.json')).read_text())
                if sorted(groups) != sorted(tuple(sorted(g)) for g in other):
                    raise ValueError('Tables differ in '+name)
    print(count, 'pairs across five designs')


if __name__ == '__main__':
    main()
