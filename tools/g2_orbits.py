"""Check the two exceptional classes of Jaswal 2701.01318v1, Lemma 5.5(b).

Move the ordered A2 roots instead of the two weights. Compare the 13,440
ordered pairs with the twelve cases of the hand count and check the two
representatives in the paper. Coordinates in code are twice their true value.
No external imports or downloads. See reports/g2-transfer-2027-01-01.md.
"""
from collections import Counter
from itertools import combinations, product
from math import comb
from operator import add, sub


def check(condition, reason):
    if not condition:
        raise ValueError(reason)


def plus(a, b):
    return tuple(map(add, a, b))


def minus(a, b):
    return tuple(map(sub, a, b))


def neg(a):
    return tuple(-x for x in a)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


E = [tuple(2*int(i == j) for j in range(8)) for i in range(8)]
SIMPLE = [(1, -1, -1, -1, -1, -1, -1, 1), plus(E[0], E[1])]
SIMPLE += [minus(b, a) for a, b in zip(E, E[1:7])]
H = (SIMPLE[7], plus(E[5], E[7]))
WEIGHTS = ((0, 0, 0, 0, 0, 0, 0, 4), (0, 0, 0, 0, 2, 2, 2, 6))
D4 = [op(a, b) for a, b in combinations(E[:4], 2) for op in (plus, minus)]
A2 = [minus(a, b) for a, b in combinations(E[4:7], 2)]


def roots():
    for i, j in combinations(range(8), 2):
        for a, b in product((1, -1), repeat=2):
            yield tuple(a*x+b*y for x, y in zip(E[i], E[j]))
    for r in product((1, -1), repeat=8):
        if sum(r) % 4 == 0:
            yield r


def reflected(x, root):
    k, rem = divmod(dot(x, root), 4)
    check(rem == 0, 'Nonintegral pairing')
    return tuple(t-k*a for t, a in zip(x, root))


def moves(pair):
    r, s = pair
    # The two reflections acting on the choice of simple pair of H.
    yield neg(r), plus(r, s)
    yield plus(r, s), neg(s)
    # The six reflections fixing both weights.
    for a in SIMPLE[1:5] + SIMPLE[6:8]:
        yield reflected(r, a), reflected(s, a)


def class_of(pair):
    group = {pair}
    queue = [pair]
    for p in queue:
        for q in moves(p):
            if q not in group:
                group.add(q)
                queue.append(q)
    return group


def profile(pair):
    def count(block):
        return sum(not dot(a, pair[0]) and not dot(a, pair[1]) for a in block)
    d = count(D4)
    return d + count(A2), d


def block_type(pair):
    r, s = pair
    t = plus(r, s)
    whole = [v for v in (r, s, t) if v[0] % 2 == 0]
    check(len(whole) in (1, 3), 'Unexpected parity')
    occupied = [any(row[i] for row in whole) for i in range(8)]
    return ('I' if len(whole) == 3 else 'M',
            sum(occupied[:4]), sum(occupied[4:7]), int(occupied[7]))


def by_roots():
    rs = set(roots())
    check(len(rs) == 240 and all(dot(r, r) == 8 for r in rs), 'Wrong root system')
    remaining = {(r, s) for r in rs for s in rs if dot(r, s) == -4}
    check(len(remaining) == 13440, 'Wrong pair count')
    cases = Counter()
    special = {}
    size = 0
    while remaining:
        pair = next(iter(remaining))
        group = class_of(pair)
        check(group <= remaining, 'Classes overlap or contain non-pairs')
        remaining.difference_update(group)
        n, d = profile(pair)
        kind = block_type(pair)
        check(all(block_type(q) == kind for q in group), 'Changed block type')
        check(all(profile(q) == (n, d) for q in group), 'Changed root counts')
        cases[kind, n, d] += 1
        size += 45 * len(group)
        if (n, d) == (3, 3):
            # With the integral root first, the sign of s_8 is invariant.
            signs = {s[7] for r, s in group if r[0] % 2 == 0}
            check(len(signs) == 1 and not signs.intersection(special), 'Eighth sign')
            special[signs.pop()] = group
    return cases, special, size


def same_sign_pairs(total, positive):
    return comb(positive, 2) + comb(total-positive, 2)


def by_signs():
    cases = Counter()
    for m in (0, 1):
        for j in range(4-m):
            i = 3-j-m
            d = 2*comb(4-i, 2)
            cases[('I', i, j, m), d+comb(3-j, 2), d] += (j+1)*2**m

        for j in range(3-m):
            i = 2-j-m
            d = same_sign_pairs(4, i)
            # Marked signs in the last two blocks up to simultaneous reversal.
            marked = {min((v, w), (j-v, m-w))
                      for v in range(j+1) for w in range(m+1)}
            for u in range(4-j):
                for v, _ in marked:
                    n = d + same_sign_pairs(3-j, u) + same_sign_pairs(j, v)
                    cases[('M', i, j, m), n, d] += 2**(1-m)
    return cases


# The two representatives of Lemma 5.5(b) via Appendix A.4, page 45.
def witnesses():
    def root_sum(*indices):
        v = (0,)*8
        for i in indices:
            v = plus(v, SIMPLE[i-1])
        return v

    delta = root_sum(2, 3, 4, 5, 6, 7, 8)
    d1 = plus(delta, root_sum(4, 5, 6, 7))
    d2 = minus(delta, SIMPLE[2])
    d3 = plus(d1, SIMPLE[0])
    d4 = plus(minus(delta, SIMPLE[7]), root_sum(1, 4, 3))
    check({delta, d1, d2, d3, d4} <= set(roots()), 'Unknown root in the two words')

    def act(x, word):
        for d in word:
            x = reflected(x, d)
        return x

    for word in ((d1, d2, d3), (d1, d2, d3, d4)):
        # If the weights move by w, move the marked pair by its inverse.
        pair = tuple(act(a, word[::-1]) for a in H)
        weights = tuple(act(x, word) for x in WEIGHTS)
        labels = tuple(tuple(dot(a, x)//4 for a in SIMPLE) for x in weights)
        h = tuple(tuple(dot(a, x)//4 for x in weights) for a in (*H, plus(*H)))
        yield pair, labels, h


def verify():
    cases, exceptional, total = by_roots()
    check(cases == by_signs(), 'The two counts disagree')
    frequencies = Counter()
    for (_, n, d), multiplicity in cases.items():
        frequencies[n, d] += multiplicity
    check(frequencies == {(3, 0): 1, (3, 2): 6, (3, 3): 2, (4, 3): 6, (5, 2): 6,
                          (6, 3): 2, (6, 6): 9, (7, 6): 12, (12, 12): 10},
          'Mismatch with Appendix A.4 or the supplied program')
    check(total == 604800, 'Weight count')
    check({k: len(v) for k, v in exceptional.items()} == {-1: 1152, 1: 1152},
          'Exceptional classes')
    first = [(0, 0, 1, 0, 0, 0, -1, 0), (0, 0, 0, 0, 1, 0, -2, 1)]
    signs = []
    for i, (pair, labels, h) in enumerate(witnesses()):
        check(labels == (first[i], (1, 1, 0, 0, 0, 1, -3, 1)), 'Weight labels')
        check(h == ((i, 1), (1-i, 1), (1, 2)), 'A2 pairings')
        sign, = (s for s, group in exceptional.items() if pair in group)
        signs.append(sign)
    check(set(signs) == {-1, 1}, 'Representatives do not cover both classes')
    return frequencies, signs


if __name__ == '__main__':
    counts, signs = verify()
    print('Ordered pairs 13,440. Weight pairs 604,800. Classes', sum(counts.values()))
    print('By (total, in D4)', sorted(counts.items()))
    print('Signs for rows eight and nine, respectively', signs)
