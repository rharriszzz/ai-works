"""Check the four configurations described in Hexagon 2701.01671v1, without Lean.

Read the two published descriptions and two coordinate tables named in
reports/checks-2027-01-02.md. Use Python integers for every angle test.
"""
import argparse
from ast import literal_eval
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, product
from math import lcm
from pathlib import Path
import re

try:
    from math import sumprod
except ImportError:  # Python 3.10–3.11
    def sumprod(a, b):
        return sum(x*y for x, y in zip(a, b, strict=True))

HASHES = {
    'KN9.lean': 'f5d661479be8acae7009fd608d00a9516f2932a94c0e4bece9dd462fa143fb47',
    'KN11.lean': '32e52a81698b458afbf62a9af4eaeb39d163c1b34d07b6c08ae2fc30c79b3273',
    'gram841_coordinates.txt': '995264fe8be616cc546f04ef542dbf4ef6effe9ba5dfa4ceec1aa7e069f476a9',
    'dimensions1-24.txt': '81733b15cbbb82eb73090afb80ce038a482e0e728c16d8472faa95ac4ffbee7c',
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def source(folder, name):
    data = (folder / name).read_bytes()
    require(sha256(data).hexdigest() == HASHES[name], name)
    return data.decode()


def signed(n, places, size):
    for signs in product((size, -size), repeat=len(places)):
        entries = dict(zip(places, signs))
        yield tuple(entries.get(i, 0) for i in range(n))


def list_of_lists(text, name):
    body = text.split('def ' + name + ' :', 1)[1].split(':=', 1)[1]
    return literal_eval(re.search(r'\[\[.*?\]\]', body, re.S)[0])


def vectors9(text):
    for i in range(9):
        yield from signed(9, [i], 2)
    for support in list_of_lists(text, 'supports'):
        yield from signed(9, support, 1)


def vectors11(text):
    # Store a + b sqrt(2) with b supported in the last three positions.
    zero = (0,) * 3
    for i in range(8):
        for v in signed(11, [i], 6):
            yield v, zero
    supports = list_of_lists(text, 'supports')
    groups = re.findall(r'(\[\[.*?\]\])\.map \(·, (\d+)\)', text)
    require(len(groups) == 3, 'missing triples')
    for triples, end in groups:
        supports.extend(row+[int(end)] for row in literal_eval(triples))
    for support in supports:
        for v in signed(11, support, 3):
            yield v, zero
    w = list_of_lists(text, 'W')
    for pair in list_of_lists(text, 'pairs'):
        for v, row, sign in product(signed(11, pair, 3), w, (1, -1)):
            yield v, tuple(sign*x for x in row)
    for p, q in combinations(w, 2):
        for a, b in product((1, -1), repeat=2):
            yield (0,)*11, tuple(a*x+b*y for x, y in zip(p, q))


def row12(line):
    entries = list(map(Fraction, line.split()))
    require(len(entries) == 12, 'bad coordinate row')
    scale = lcm(*(x.denominator for x in entries))
    return tuple(x.numerator*(scale//x.denominator) for x in entries)


def vectors17(text):
    data = text.split('Dimension: 17\n', 1)[1].split('Dimension: 18\n', 1)[0]
    lines = data.strip().splitlines()
    require(lines[:3] == ['Number of points: 5730',
            'Inner product coefficients: '+','.join(['1']*16+['2']), 'Points:'], 'header')
    for line in lines[3:]:
        v = tuple(map(int, line.split(',')))
        require(len(v) == 17, 'wrong dimension')
        yield v


def angle11(a, b):
    """Sign of a + b sqrt(2) - 18. Use rational squares only for like signs."""
    delta = 18-a
    if b == 0:
        return (delta < 0)-(delta > 0)
    if b > 0:
        return -1 if delta > 0 and 2*b*b < delta*delta else 1
    return 1 if delta < 0 and delta*delta > 2*b*b else -1


def verify(dim, rows):
    pts = list(rows)
    n = {9: 306, 11: 604, 12: 841, 17: 5730}[dim]
    require(len(pts) == len(set(pts)) == n, 'point count')
    contacts = [0]*n
    products = Counter()
    if dim == 11:
        for v, w in pts:
            require(sumprod(v, v)+2*sumprod(w, w) == 36 and sumprod(v[-3:], w) == 0, 'norm')
    else:
        dual = [v[:-1]+(2*v[-1],) for v in pts] if dim == 17 else pts
        norms = [sumprod(u, v) for u, v in zip(pts, dual)]
        require(min(norms) > 0, 'zero vector')
        if dim != 12:
            require(set(norms) == {4 if dim == 9 else 72}, 'norm')
    best, maximum, denominator = None, 0, 1
    for i, j in combinations(range(n), 2):
        if dim == 11:
            (x, a), (y, b) = pts[i], pts[j]
            test = angle11(sumprod(x, y)+2*sumprod(a, b), sumprod(x[-3:], b)+sumprod(y[-3:], a))
        else:
            d = sumprod(pts[i], dual[j])
            if dim == 12:
                norm_product = norms[i]*norms[j]
                test = -1 if d <= 0 else 4*d*d - norm_product
                if d > 0 and d*d*denominator > maximum*norm_product:
                    best, maximum, denominator = (i+1, j+1), d*d, norm_product
            else:
                test = 2*d-norms[i]
                products[d] += 1
        if test > 0:
            raise ValueError(f'Angle under 60 degrees at {i}, {j}')
        if test == 0:
            contacts[i] += 1
            contacts[j] += 1
    result = dict(vectors=n, pairs=n*(n-1)//2, contacts=sum(contacts)//2,
                  neighbors=dict(sorted(Counter(contacts).items())),
                  products=dict(sorted(products.items())))
    if best:
        result.update(closest=best, cosine_squared=str(Fraction(maximum, denominator)))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    folder = parser.parse_args().folder
    for dim, name in zip((9, 11, 12, 17), HASHES):
        data = source(folder, name)
        build = {9: vectors9, 11: vectors11, 12: lambda s: map(row12, s.splitlines()), 17: vectors17}
        print(dim, verify(dim, build[dim](data)), flush=True)


if __name__ == '__main__':
    main()
