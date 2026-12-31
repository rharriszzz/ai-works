"""Finite checks for K. Josefsson, Hexagon 2612.13461v1, Tables 1 and Definition 6.1.

All matrices are evaluated in integer coordinates. We enumerate the entire bounded
ball by plain breadth first search, without the paper's shortest-neighbour pruning.
We also test every two-sheeted cover over each fixed base, up to relabelling.
This does not check the analytic theorems or the reduction to the finite balls.
"""
from argparse import ArgumentParser
from collections import Counter, deque
from pathlib import Path
import re

# Four rows of images. A word acts from left to right on the labels.
A = (
    (1,0,4,6,2,8,3,11,5,14,15,7,18,19,9,10,22,23,12,13,27,29,16,17,
     31,33,30,20,37,21,26,24,41,25,42,38,43,28,35,46,47,32,34,36,45,44,39,40),
    (2,3,5,7,6,9,10,12,13,0,16,17,1,20,19,21,4,24,25,26,28,30,31,18,
     32,34,35,36,8,38,39,40,11,27,23,14,44,41,45,15,46,47,29,37,33,42,22,43))
B = (
    (1,0,4,6,2,8,3,11,5,14,15,7,18,19,9,10,22,23,12,13,24,28,16,17,
     20,31,33,35,21,37,39,25,41,26,36,27,34,29,45,30,46,32,43,42,47,38,40,44),
    (2,3,5,7,6,9,10,12,13,0,16,17,1,20,19,21,4,24,25,26,27,29,28,18,
     30,32,34,8,36,38,11,40,23,42,14,37,43,44,15,35,33,46,31,22,39,41,47,45))
FLIPS = ({24, 31, 35, 38}, {4, 14, 16, 23, 34, 35, 40, 42, 43, 45, 46, 47})
U = 'xyxyyyxyxyyx'
V = 'xyyyxyxyyy'


def require(ok, message):
    if not ok:
        raise ValueError(message)


def lift(pair, flips):
    return tuple(tuple(p[i] + len(p)*(bit ^ (i in S))
                       for bit in (0, 1) for i in range(len(p)))
                 for p, S in zip(pair, flips))


def cycles(perm):
    left = set(range(len(perm)))
    require(set(perm) == left, 'not a permutation')
    while left:
        i = min(left)
        row = []
        while i in left:
            left.remove(i)
            row.append(i)
            i = perm[i]
        yield row


def check_action(pair):
    x, y = pair
    xy = tuple(y[i] for i in x)
    faces, edges, vertices = [list(cycles(p)) for p in (y, x, xy)]
    for rows, target in zip((faces, edges, vertices), (4, 2, 6)):
        require(all(len(c) == target for c in rows), 'wrong cycle length')
    seen, todo = {0}, [0]
    for i in todo:
        for j in (x[i], y[i]):
            if j not in seen:
                seen.add(j)
                todo.append(j)
    require(len(seen) == len(x), 'disconnected')
    return len(faces), len(edges), len(vertices)


def determinant(matrix):
    # Bareiss elimination over the integers.
    a = [row[:] for row in matrix]
    n = len(a)
    sign = last = 1
    for j in range(n-1):
        k = next((i for i in range(j, n) if a[i][j]), None)
        if k is None:
            return 0
        if k != j:
            a[k], a[j] = a[j], a[k]
            sign *= -1
        for i in range(j+1, n):
            for h in range(j+1, n):
                value = a[i][h]*a[j][j] - a[i][j]*a[j][h]
                a[i][h], rem = divmod(value, last)
                require(rem == 0, 'inexact elimination')
        last = a[j][j]
    return sign*a[-1][-1]


def intertwiner():
    rows = [[0]*48 for _ in range(48)]
    todo = [(0, j) for j in (0, 4, 10, 11, 15, 21, 33, 37, 39, 40)]
    while todo:
        i, j = todo.pop()
        if not rows[i][j]:
            rows[i][j] = 1
            todo.extend((p[i], q[j]) for p, q in zip(A, B))
    for p, q in zip(A, B):
        require(all(rows[p[i]][q[j]] == rows[i][j] for i in range(48)
                    for j in range(48)), 'invariance')
    det = determinant(rows)
    require(det % 53 != 0, 'singular modulo 53')
    return rows, det


# Twice the four coefficients of 1, x, sigma and tau in Section 2.2 have
# square roots given by type k. Store only the four integer multipliers.
ROOT = ((1,6,2,3), (2,3,1,6), (3,2,6,1), (6,1,3,2))
ONE = (0, 2, 0, 0, 0)


def step(g, letter):
    k, a, b, c, d = g
    if letter == 'x':
        t, coeff = k ^ 3, (-b, a, d, -c)
    elif letter == 'y':
        # Multiplying sqrt(r) by sqrt(p) extracts p if p divides r.
        i, j, h, l = ROOT[k]
        nums = (a*(2 if i%2 == 0 else 1) - b*(3 if j%3 == 0 else 1) + c,
                b*(2 if j%2 == 0 else 1) + a*(3 if i%3 == 0 else 1) + d,
                c*(2 if h%2 == 0 else 1) + d*(3 if l%3 == 0 else 1) + a,
                d*(2 if l%2 == 0 else 1) - c*(3 if h%3 == 0 else 1) + b)
        require(all(n%2 == 0 for n in nums), 'half-integral step')
        t, coeff = k ^ 1, tuple(n//2 for n in nums)
    else:
        raise ValueError('use x or y')
    if next(s for s in coeff if s) < 0:  # work up to overall sign
        coeff = tuple(-s for s in coeff)
    return (t, *coeff)


def measures(g):
    a, b, c, d = (r*v*v for r, v in zip(ROOT[g[0]], g[1:]))
    require(a + b - c - d == 4, 'determinant must be 1')
    return (a + b + c + d)//2, a  # squared norm and squared trace


def word_matrix(word):
    g = ONE
    for letter in word:
        g = step(g, letter)
    return g


def ball(limit):
    # y inverse is y^3 up to sign. x steps are free in the norm.
    found = {ONE: ''}
    queue = deque([ONE])
    while queue:
        g = queue.popleft()
        for suffix in ('x', 'y', 'yyy'):
            h = g
            for letter in suffix:
                h = step(h, letter)
            if h not in found and measures(h)[0] <= limit:
                found[h] = found[g]+suffix
                queue.append(h)
    return found


def walk(pair, word, start, edge_bits=None):
    i = start
    mask = 0
    for letter in word:
        if letter == 'x' and edge_bits is not None:
            mask ^= edge_bits[i]
        i = pair[letter == 'y'][i]
    return i, mask


def cover_space(pair, base):
    """Choose lifts of faces along a spanning tree. The other 13 edges
    carry bits, with even sum around each vertex. A valid nonzero labelling
    gives a connected double cover. This counts covers over the fixed base.
    """
    x, y = pair
    faces = list(cycles(y))
    face = {i: f for f, row in enumerate(faces) for i in row}
    tree, todo, visited = set(), [face[base]], {face[base]}
    for f in todo:
        for i in faces[f]:
            other = face[x[i]]
            if other not in visited:
                todo.append(other)
                visited.add(other)
                tree.add(min(i, x[i]))
    seams = [i for i in range(48) if i < x[i] and i not in tree]
    bits = [0]*48
    for j, i in enumerate(seams):
        bits[i] = bits[x[i]] = 1 << j
    vertex = [walk(pair, 'xy'*6, row[0], bits)[1]
              for row in cycles(tuple(y[j] for j in x))]
    covers = [k for k in range(1 << len(seams))
              if all((k & m).bit_count()%2 == 0 for m in vertex)]
    require(len(tree) == 11 and len(seams) == 13 and len(covers) == 64, 'cover dimension')
    return bits, covers


def cover_minima(pair, base, elements):
    bits, covers = cover_space(pair, base)
    # One shortest witness per parity pattern suffices for all the covers.
    shortest = {}
    for g, word in elements.items():
        trace = measures(g)[1]
        if g == ONE or trace > 100:
            continue
        for start in range(48):
            end, mask = walk(pair, word, start, bits)
            if end == start:
                shortest[mask] = min(shortest.get(mask, 101), trace)
    return {k: min(t for m, t in shortest.items() if (k & m).bit_count()%2 == 0)
            for k in covers if k}


def check_table(path):
    text = Path(path).read_text()
    for label, (x, y) in zip('AED', (A, B, lift(A, FLIPS))):
        z = tuple(y[y[y[i]]] for i in range(len(y)))
        for letter, perm in zip('xyz', (x, y, z)):
            match = re.search(r'def tab'+label+letter+r'\s*:.*?=\s*0x([0-9a-fA-F]+)', text)
            require(match and int(match[1], 16) == int.from_bytes(bytes(perm), 'little'),
                    'Lean table mismatch '+label+letter)


def check():
    double = lift(A, FLIPS)
    for pair in A, B, double:
        print('Faces, edges, vertices:', check_action(pair))
    matrix, det = intertwiner()
    print('Intertwiner ones, determinant, residue mod 53:', sum(map(sum, matrix)), det, det%53)
    for word, expected in ((U, 12), (V, 12), (U+V, 64)):
        require(walk(B, word, 22)[0] == 22 and measures(word_matrix(word))[1] == expected,
                'missing short loop')
    print('Squared traces at 22:', *(measures(word_matrix(w))[1] for w in (U, V, U+V)))
    small, large = ball(24), ball(784)
    require(set(small) == {g for g in large if measures(g)[0] <= 24}, 'ball mismatch')
    for pair, elements, bound in ((A, small, 5), (B, small, 5), (double, large, 100)):
        fixed = [measures(g)[1] for g, w in elements.items() if g != ONE
                 and any(walk(pair, w, i)[0] == i for i in range(len(pair[0])))]
        require(all(t >= bound for t in fixed), 'trace below cutoff')
        print('Elements up to sign, nonidentity fixing a sheet, least trace²:',
              len(elements), len(fixed), min(fixed, default=None))
    for pair, base in ((A, 0), (B, 22)):
        stats = cover_minima(pair, base, large)
        print('Connected covers by least trace²:', dict(sorted(Counter(stats.values()).items())))
        print('No short loop, seam masks:', [k for k, t in stats.items() if t == 100])


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('tables', nargs='?', help='optional IsospectralG3/Tables.lean')
    args = parser.parse_args()
    if args.tables:
        check_table(args.tables)
        print('Nine encoded Lean tables match.')
    check()
