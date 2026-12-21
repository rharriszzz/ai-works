"""Finite examples from the December 21 late afternoon report. Python 3, standard library.

Run python3 tools/late21_checks.py to read three small, pinned text files from
GitHub. No code from the source repositories is executed.
"""
from collections import Counter
from itertools import combinations, product
from fractions import Fraction
from math import gcd
from urllib.request import urlopen


def read(repo, path):
    with urlopen(f"https://raw.githubusercontent.com/{repo}/{path}", timeout=18) as r:
        return r.read().decode("ascii").strip()


def check(condition):
    if not condition:
        raise ValueError("Unexpected certificate data")


def inversion_graphs():
    """Four equiprobable physical cards, drawn four times with replacement."""
    for deck, expected in [("1223", 4), ("1123", 2)]:
        bins = [0] * 7
        matching = 0
        for letters in product(deck, repeat=4):
            edges = [(i, j) for i, j in combinations(range(4), 2) if letters[i] > letters[j]]
            bins[len(edges)] += 1
            if len(edges) == 2 and set(edges[0]).isdisjoint(edges[1]):
                matching += 1
        check(bins == [57, 47, 64, 55, 25, 8, 0] and matching == expected)
        print(deck, bins, "matching probability", Fraction(matching, 256))


def octagon():
    # Last line of the proof, using the paper's assumptions on the preceding bounds.
    margin = (Fraction(112, 100) - 1 - Fraction(101, 1600)) / (6 * 30000**2)
    check(margin > Fraction(1, 10**11))
    print("Octagon final margin exceeds", margin)


def tiles():
    repo = "Sinity/consecutive-squares/10d08131c14e190b7f4c67435e25a13a55b7c5fc/paper"
    widths = []
    for square, name, count in [(True, "astra-pattern-tiles", 283),
                                (False, "picture-unit-tiles", 3)]:
        rows = iter(read(repo, name + ".txt").splitlines())
        sizes = []
        for header in rows:
            if square:
                w, n, _, _ = map(int, header.split())
                h = w
            else:
                w, h, n = map(int, header.split())
                widths.append(w)
                check(n == 97)
            cells = [tuple(map(int, next(rows).split())) for _ in range(n)]
            check(len({s for x, y, s in cells}) == n >= 2)
            check(all(0 < s < w and 0 <= x <= w-s and 0 <= y <= h-s
                      for x, y, s in cells))
            # Between any successive vertical boundaries, the y intervals
            # must meet end to end, from the bottom edge to the top.
            cuts = sorted({0, w} | {z for x, y, s in cells for z in (x, x+s)})
            for left in cuts[:-1]:
                top = 0
                for y, s in sorted((y, s) for x, y, s in cells if x <= left < x+s):
                    check(top == y)
                    top += s
                check(top == h)
            sizes.append(n)
        check(len(sizes) == count)
        print(name, len(sizes), "boards,", sum(sizes), "tiles")
    check(all(gcd(x, y) == 1 for x, y in combinations(widths, 2)))
    print("Donor widths are pairwise coprime.")


def books():
    repo = "hamiltoneyeinc/book-ramsey-b410/62b09fcbbfe011369196da9333294f23d098c24d"
    g = read(repo, "data/witness_b410_27v.g6")
    check(g[0] == "Z" and len(g) == 60)
    bits = "".join(f"{ord(c)-63:06b}" for c in g[1:])
    pairs = [(i, j) for j in range(27) for i in range(j)]
    red = {e for e, bit in zip(pairs, bits) if bit == "1"}
    check(len(red) == 135)

    def pages(edges):
        neighbors = [set() for _ in range(27)]
        for a, b in edges:
            neighbors[a].add(b)
            neighbors[b].add(a)
        return max(len(neighbors[a] & neighbors[b]) for a, b in edges)

    blue = set(pairs) - red
    check((pages(red), pages(blue)) == (3, 9))
    for pair in pairs:
        # A newly forbidden book can only appear in the gaining color.
        check(pages(blue | {pair}) >= 10 if pair in red else pages(red | {pair}) >= 4)
    print("27 vertices, book maxima 3 and 9. All 351 single flips break the coloring.")


def triples():
    # R. Belic's construction as printed on page 1 of Hexagon 2612.05611v1.
    blocks = """
        12368AE 1389BCF 23569DG 346CDEF
        12467BF 1479ACE 2357ACF 35679BE
        12478EG 15678BG 2458BCE 3ABDEFG
        12569CD 15ABDEF 249ABDG 45689AF
        134578D 178ACDG 2789DEF 569CEFG
        13789FG 234BCFG 34569AG 678ABCD
    """.split()
    check(len(blocks) == 24 and all(len(set(b)) == len(b) == 7 for b in blocks))
    freq = Counter(t for b in blocks for t in combinations(sorted(b), 3))
    check(set(freq) == set(combinations("123456789ABCDEFG", 3)))
    print("560 triples covered. Multiplicity histogram:", dict(sorted(Counter(freq.values()).items())))
    print("Triples covered only by the first block:",
          sum(freq[t] == 1 for t in combinations(blocks[0], 3)))


if __name__ == "__main__":
    inversion_graphs()
    octagon()
    triples()
    books()
    tiles()
