"""Independent checks for the Christmas Eve late report. Standard library only.

Run python3 tools/late_checks.py with the source archive downloaded from
https://hexagonmath.org/src/2612.07537v1 as the optional first argument.
Only the printed boundary words are read. No downloaded code is executed.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb
from pathlib import Path
import re
from string import digits, ascii_lowercase, ascii_uppercase
import sys
from zipfile import ZipFile


def switch_law(special):
    """Distribution of a single joint flip, from Zhou, section 1."""
    four = sorted(set(range(1, 6)) - {special})
    law = Counter()
    for n, weight, include in [(2, F(3, 4), F(2, 3)), (4, F(1, 4), F(1, 2))]:
        for group in combinations(four, n):
            mass = weight / comb(4, n)
            law[frozenset(group)] += mass * (1 - include)
            law[frozenset(group) | {special}] += mass * include
    return law


def pair_counts(law, i, j):
    counts = Counter()
    for group, prob in law.items():
        counts[i in group, j in group] += prob
    return counts


def diffusion(e):
    """Both event rates are one. Use the note's long-time moment formula."""
    a, b = switch_law(5), switch_law(4)
    rate = sum(((1 - e)*a[m] + e*b[m]) for m in a.keys() | b.keys()
               if len(m - {5}) % 2)
    return rate / (2 * (1 + rate))


def replay(n, word):
    """Apply a boundary list to decreasing ranks. Check final order."""
    ranks = list(range(2*n, 0, -1))
    alphabet = digits + ascii_lowercase + ascii_uppercase
    for ch in word:
        i = alphabet.index(ch)
        if not 1 <= i < n:
            raise ValueError((n, ch))
        k = 2 * i - 2
        a, b, c, d = ranks[k:k+4]
        ranks[k:k+4] = sorted([a, c]) + sorted([b, d])
    return ranks == list(range(1, 2*n + 1))


def verify_printed(path):
    with ZipFile(path) as archive:
        source = archive.read('main.tex').decode()
    validated = {}
    for section in source.split(r'\cert{')[1:]:
        m = re.match(r'(\d+)\}\{(\d+)\}', section)
        if not m:
            continue
        n, claimed = map(int, m.groups())
        word = ''.join(re.findall(r'\\linecode\{([a-zA-Z0-9]+)\}', section))
        if (n in validated or len(word) != claimed or claimed != (n*(2*n-1)+2)//3
                or not replay(n, word)):
            raise ValueError(f'Invalid word for {n} bins')
        validated[n] = claimed
    expected = (set(range(2, 39, 2)) - {6}) | {11}
    if set(validated) != expected:
        raise ValueError('Unexpected selection of words')
    return validated


def midpoint(reverse=False):
    """All states 11 full blocks away from one end in the six-bin puzzle."""
    start = tuple(range(1, 13))
    layer = {start if reverse else start[::-1]}
    for _ in range(11):
        nxt = set()
        for state in layer:
            for k in range(0, 10, 2):
                a, b, c, d = state[k:k+4]
                if reverse:
                    if not (a < b and c < d and a < d):
                        continue
                    block = (b, d, a, c)
                else:
                    if not (b > c and a > c and b > d):
                        continue
                    block = (c, a, d, b)
                nxt.add(state[:k] + block + state[k+4:])
        layer = nxt
    return layer


if __name__ == '__main__':
    left, right = midpoint(), midpoint(True)
    print('Six bins, midpoint counts and intersection', len(left), len(right), len(left & right))
    print('Six bins, 23 moves work', replay(6, '11232134543213254321432'))
    if len(sys.argv) > 1:
        checked = verify_printed(Path(sys.argv[1]))
        print('Printed words and total moves', len(checked), sum(checked.values()))
        print(checked)
    a, b = switch_law(5), switch_law(4)
    print('Matching pairs', sum(pair_counts(a, *p) == pair_counts(b, *p)
                                for p in combinations(range(1, 6), 2)))
    slow, fast = diffusion(F(1, 100)), diffusion(F(99, 100))
    print('D at 1% and 99%, ratio', slow, fast, float(fast/slow))
