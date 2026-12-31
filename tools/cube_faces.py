"""Read the published face tables from Tang and Yi's cube47-proof directory.

Use a local copy of revision 54f15729705b1e5b9772ad89b071350102328c6c.
Tests individual tilings and uniqueness, without establishing completeness.
"""
from argparse import ArgumentParser
from collections import Counter
from math import gcd, lcm
from pathlib import Path


def face(row, aspect=1):
    n, count, *flat = map(int, row.split())
    width, height = n * aspect, n
    if n < 1 or count < 2 or len(flat) != count * 3:
        raise ValueError('Invalid header')
    tiles = list(zip(flat[::3], flat[1::3], flat[2::3]))
    if gcd(n, *flat[2::3]) != 1:
        raise ValueError('Nonprimitive side lengths')
    covered = [0] * height
    weight = count
    for x, y, s in tiles:
        if not (0 < s and 0 <= x <= width-s and 0 <= y <= height-s):
            raise ValueError('Tile out of bounds')
        if 0 < x < width-s and 0 < y < height-s:
            weight += 1
        stripe = ((1 << s) - 1) << x
        for j in range(y, y+s):
            if covered[j] & stripe:
                raise ValueError('Overlap')
            covered[j] |= stripe
    if any(v != (1 << width)-1 for v in covered):
        raise ValueError('Hole')

    def symmetries():
        for horizontal in (False, True):
            for vertical in (False, True):
                transformed = [(width-x-s if horizontal else x,
                                height-y-s if vertical else y, s)
                               for x, y, s in tiles]
                yield tuple(sorted(transformed))
                if aspect == 1:
                    yield tuple(sorted((y, x, s) for x, y, s in transformed))

    return weight, (n, min(symmetries()))


def audit(folder, aspect=1):
    names = (['db19.txt'] if aspect == 1 else
             ['bxrect15.txt', 'bxrect16.txt', 'bxrect17.txt'])
    seen = set()
    counts = Counter()
    first = []
    for name in names:
        lines = (folder / name).read_text().splitlines()
        for i, line in enumerate(lines, start=1):
            weight, key = face(line, aspect)
            if key in seen:
                raise ValueError(f'Repeated layout in {name} row {i}')
            seen.add(key)
            counts[weight] += 1
            if aspect == 1 and weight <= 17:
                first.append(line)
    if aspect == 1 and first != (folder / 'first.txt').read_text().splitlines():
        raise ValueError('Different table of faces of weight at most 17')
    return counts


def orient(side, tiles, code):
    """Turn a square layout to face its neighbour, as indexed in Appendix I."""
    out = []
    for x, y, s in tiles:
        if code & 1:
            x, y = y, x
        out.append((side-x-s if code & 2 else x, side-y-s if code & 4 else y, s))
    return tuple(sorted(out))


def edge(tiles):
    lengths = [s for _, y, s in tiles if y == 0]
    unit = gcd(*lengths)
    return tuple(s//unit for s in lengths)


def fixed_cubes(a, b, opposite):
    """Raise both faces into the common grid. Test every occupied cell."""
    n, f = a
    m, g = b
    side = lcm(n, m)
    p, q = side//n, side//m
    base = {(x*p, y*p, 0, s*p) for x, y, s in f}
    if opposite:
        other = {(x*q, y*q, side-s*q, s*q) for x, y, s in g}
    else:
        other = {(x*q, 0, z*q, s*q) for x, z, s in g}
        if {c for c in base if c[1] == 0} != {c for c in other if c[2] == 0}:
            raise ValueError('Common edge mismatch')
    cubes = base | other
    cells = set()
    for x, y, z, s in cubes:
        for i in range(x, x+s):
            for j in range(y, y+s):
                for k in range(z, z+s):
                    if (i, j, k) in cells:
                        raise ValueError('Overlapping cubes')
                    cells.add((i, j, k))
    return side, cubes


def check_pairs(folder):
    """Reconstruct the final 240 inputs, without using the completion search."""
    rows = []
    for line in (folder / 'db19.txt').read_text().splitlines():
        n, _, *flat = map(int, line.split())
        rows.append((n, tuple(zip(flat[::3], flat[1::3], flat[2::3]))))
    pairs = [tuple(map(int, line.split()[:7]))
             for line in (folder / 'logs' / 'last240.txt').read_text().splitlines()]
    # Only the edge types and record indices requested by adjacent pairs matter.
    needed = {}
    for i, code, j, *_ in pairs:
        if code < 8:
            key = edge(orient(*rows[i], code))
            needed[key] = max(j, needed.get(key, 0))
    index = {k: [] for k in needed}
    for side, tiles in rows:
        if not needed:
            break
        for v in sorted({orient(side, tiles, turn) for turn in range(8)}):
            key = edge(v)
            if key in needed:
                index[key].append((side, v))
                if len(index[key]) > needed[key]:
                    del needed[key]
    if needed:
        raise ValueError('Missing oriented faces')
    kinds = Counter()
    for i, code, j, w, v, left, scale in pairs:
        n, tiles = rows[i]
        a = n, orient(n, tiles, code)
        b = rows[j] if code >= 8 else index[edge(a[1])][j]
        for (length, squares), weight in ((a, w), (b, v)):
            inside = sum(x > 0 and y > 0 and x+s < length and y+s < length
                         for x, y, s in squares)
            if len(squares) + inside != weight:
                raise ValueError('Incorrect face weight')
        side, cubes = fixed_cubes(a, b, code >= 8)
        if scale != side or left != 47-len(cubes):
            raise ValueError('Incorrect common scale or remaining count')
        kinds['opposite' if code >= 8 else 'adjacent'] += 1
    return kinds


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    folder = parser.parse_args().folder
    for aspect in (1, 2):
        counts = audit(folder, aspect)
        print(f'{aspect}:1 faces by weight', sorted(counts.items()))
        print('Total unique layouts', sum(counts.values()))
    print('Last pairs', dict(check_pairs(folder)))
