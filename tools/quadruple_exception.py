"""Recheck the 24 comparisons in Appendix A, https://hexagonmath.org/2612.04473v1.

Start with the published line parameters for the single flagged triple.
This checks the comparisons, not the reduction to that line or the full search.
Optionally pass the path to certificates/resolution/resolution.json from
https://doi.org/10.5281/zenodo.25428913 to compare the individual residues.
"""

import argparse
import json
from math import isqrt
from pathlib import Path


A, B, C = 18_634_163_456, 18_757_772_823, 285_658_508_687_983_644_003_761_760
P, Q, ELL = 687_109_243, 687_162_097, -52_854
U = 2**32
MODULUS = 2**128 - 159


def square_root(n):
    r = isqrt(n)
    if r*r != n:
        raise ValueError(f"{n} is not a square")
    return r


def term(root, z, x, index, modulus):
    """Use the scalar recurrence from trace 2*root and determinant one.

    Reduce X**index to u + v*X modulo X**2 - 2*root*X + 1.
    Each binary digit squares the polynomial, then optionally multiplies by X.
    """
    trace = 2*root
    u, v = 1, 0
    for bit in bin(index)[2:]:
        u, v = u*u - v*v, 2*u*v + trace*v*v
        if bit == '1':
            u, v = -v, u + trace*v
        u, v = u % modulus, v % modulus
    return (u*z + v*(root*z + C*x)) % modulus


def comparisons(modulus):
    r, s, t = (square_root(a*b + 1) for a, b in [(A, B), (A, C), (B, C)])
    # Solve P*j - Q*k = ELL, starting with the smallest j >= 6.
    j0 = 6 + (ELL*pow(P, -1, Q) - 6) % Q
    for seed, (z1, z2, x) in enumerate([(1, 1, 1), (-1, -1, 1), (t, s, r), (-t, -s, r)]):
        parity = seed // 2
        for j in range(j0, 2*U, Q):
            k, rem = divmod(P*j - ELL, Q)
            if rem or j % 2 != parity or k % 2 != parity:
                continue
            m, n = j // 2, k // 2
            if 0 < n < m < 2*n:
                yield (seed, m, n), (term(s, z1, x, j, modulus),
                                     term(t, z2, x, k, modulus))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('resolution', type=Path, nargs='?')
    args = parser.parse_args()
    found = dict(comparisons(MODULUS))
    if len(found) != 24 or any(v == w for v, w in found.values()):
        raise ValueError("Unexpected line count or equal residues")
    print("All 24 pairs differ modulo 2^128 - 159.")
    if args.resolution:
        data = json.loads(args.resolution.read_text())
        stored = {(s['seed'], row['m'], row['n']): (row['V'], row['W'])
                  for s in data['seeds'] for row in s['line']}
        if found != stored:
            raise ValueError("Published and computed residues differ")
        print("All 48 residues match the saved computation.")
    for modulus in range(2, 1000):
        if all(v != w for _, (v, w) in comparisons(modulus)):
            print(f"Smallest modulus separating all 24 pairs: {modulus}")
            break


if __name__ == '__main__':
    main()
