"""Check Chung's example and optionally audit Kobayakawa's computation logs.

No arguments are required. With --graph6, compare every edge with the four
comma-separated graph6 strings at www.ramseygraphs.org/download/m/3-3-3-3.txt.
With --main, point to the main directory at PIN. Only data files are read.
Counting proof lengths in a log cannot verify a proof.
"""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import re

PIN = '145500ebd18ceb595544f50e3ba0c1ee88aedc95'
# Row of the three-color K16 used in the repository's reconstruction, with
# 0 standing for the diagonal. The other rows are translations under XOR.
ROW = (0, 2, 3, 3, 4, 4, 4, 3, 2, 4, 2, 3, 2, 3, 4, 2)
N = 50


def require(ok, why):
    if not ok:
        raise ValueError(why)


def color(a, b):
    """Vertices 0..49 and colors 1..4. A loop is represented by 0."""
    if a == b:
        return 0
    if a > b:
        a, b = b, a
    i, j = a//16, b//16
    if j == 3:
        return i+1
    c = ROW[(a ^ b) % 16]
    if i == j:
        return c if c == 4 else (c+i-1) % 3+1
    if c == 4:
        return c
    if c == 0:
        return 6-(i+1)-(j+1)
    # Between adjacent blocks on the cycle 0,1,2, color 3 is the source
    # block's color, color 2 the destination's.
    source, dest = (i, j) if j-i == 1 else (j, i)
    return (source if c == 3 else dest)+1


def matrix():
    return [[color(i, j) for j in range(N)] for i in range(N)]


def check_graph6(path, graph):
    parts = path.read_text(encoding='ascii').strip().split(',')
    require(len(parts) == 4, 'Expected four graph6 strings')
    for c, part in enumerate(parts, 1):
        require(len(part) == 206 and ord(part[0])-63 == N, 'Graph size')
        require(all(63 <= ord(x) <= 126 for x in part[1:]), 'Bad graph6 character')
        bits = ''.join(f'{ord(x)-63:06b}' for x in part[1:])
        expected = ''.join('1' if graph[v][u] == c else '0'
                           for v in range(N) for u in range(v))
        require(bits == expected.ljust(len(bits), '0'), f'Color {c} mismatch')


def audit(graph):
    edges = Counter(graph[i][j] for i, j in combinations(range(N), 2))
    require(edges == {1: 288, 2: 288, 3: 288, 4: 361}, 'Edge counts')
    triangles = Counter(len({graph[i][j], graph[j][k], graph[k][i]})
                        for i, j, k in combinations(range(N), 3))
    require(triangles == {2: 14208, 3: 5392}, 'Triangle counts')
    changed = Counter()
    safe = set()
    for a, b in combinations(range(N), 2):
        for c in range(1, 5):
            if graph[a][b] != c:
                n = sum(graph[a][x] == graph[b][x] == c for x in range(N))
                changed[n] += 1
                if n == 0:
                    safe.add((a, b, c))
    require(safe == {(i, j, 4) for i in range(48) for j in (48, 49)}, 'Safe moves')
    for v in (48, 49):
        require([graph[v].count(c) for c in range(1, 5)] == [16, 16, 16, 1],
                'Special neighborhoods')
    require(graph[48][49] == 4, 'Special edge')
    return edges, triangles, changed


def logs(main):
    """Count the author's per-formula receipts and rectangle search nodes."""
    lines = (main/'SHA256SUMS').read_text(encoding='utf8').splitlines()
    require(len(lines) == 499, 'Wrong manifest')
    for line in lines:
        checksum, name = line.split(maxsplit=1)
        path = (main/name).resolve()
        require(path.is_relative_to(main.resolve()), 'Unexpected path')
        require(sha256(path.read_bytes()).hexdigest() == checksum, name)
    root = main/'局所'/'検査記録'

    def rows(name):
        for row in (root/('59'+name)).read_text(encoding='utf8').splitlines():
            yield row.split()

    files = {
        'nm': ['十六から十六と別の高色', '十六から高い三色に十六あり',
               '十六から十六なし', '十六から高い三色に十六なし'],
        'x': ['十五から十六あり'], 'five': ['平らな十五の五人ずつ'],
        'four': ['平らな十五の四人と五人'], 'p': ['一色十六の排除']}
    n = total = 0
    for family, names in files.items():
        seen = set()
        size = 0
        for name in names:
            for r in rows(name+'.tsv'):
                require(re.fullmatch('[a-f0-9]{64}', r[-1]), name)
                key = tuple(r[:3]) if family == 'p' else (r[0], r[2])
                amount = int(r[4 if family == 'p' else 5])
                require(key not in seen and amount > 0, (family, key))
                seen.add(key)
                size += amount
        print(f'{family:8} {len(seen):6,} formulas {size:17,} proof bytes')
        n += len(seen)
        total += size
    require((n, total) == (36013, 1996339463748), 'SAT receipt totals')

    counts = {}
    for width in [15, 16]:
        group = [r for letter in 'UT' for r in rows(f'共通色と{width}列{letter}.txt')
                 if len(r) >= 3 and r[0] in ('U', 'T') and r[1] == letter]
        counts['m'+str(width)] = group, 3
    counts.update(one=(list(rows('共通色79と十五行.tsv')), 7),
                  two=(list(rows('共通色78と十四行.tsv')), 7),
                  weighted=(list(rows('二種類の十六行.tsv')), 4))
    for name, (group, idx) in counts.items():
        require(len(group) == len({tuple(r[:2]) for r in group})
                == (4 if name.startswith('m') else 664), name)
        require(all(r[2] == 'NO' for r in group), name)
        print(f'{name:8} {len(group):6,} pairs    {sum(int(r[idx]) for r in group):17,} nodes')
    nodes = sum(int(r[idx]) for group, idx in counts.values() for r in group)
    require(nodes == 48031835402, 'Rectangle node total')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--graph6', type=Path)
    parser.add_argument('--main', type=Path)
    args = parser.parse_args()
    g = matrix()
    e, t, m = audit(g)
    print(f'{sum(e.values()):,} edges and {sum(t.values()):,} triangles, {t[1]} monochromatic.')
    print(f'{m[0]} of {sum(m.values()):,} single-edge changes also avoid every triangle of one color.')
    if args.graph6:
        check_graph6(args.graph6, g)
        print('Every edge matches the four graph6 strings.')
    if args.main:
        logs(args.main)
