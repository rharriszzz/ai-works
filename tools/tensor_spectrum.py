"""Local arithmetic in Ma Yicen's 2701.00569v1, sections 3–7.

An independent finite calculation. It tests neither the global hypothesis H
nor the existence of eigenfunctions. Coordinates use units of 1 / denominator.
"""

import argparse
from collections import Counter
from fractions import Fraction


def possible_values(n, k=0):
    """Formula for the allowed eigenvalues strictly below threshold."""
    if n < 2 or not 0 <= k < n // 2:
        raise ValueError('Expected n ≥ 2 and 0 ≤ k < (n−1)/2')
    return [(j-k) * (n-1-j-k) for j in range(k, n//2)]


def local_grid(n, k, denominator):
    """Vary the first coordinate, ignoring tail-only roots for parity.

    All tail coordinates are congruent modulo one to (n-1)/2. Roots using
    only the tail therefore have integral value, including the doubled
    coordinates in type C. Their multiplicities cannot change the parity
    test for a noninteger. For n=2,3 no tail-only root can supply +1.
    """
    if denominator <= 0 or denominator % 2:
        raise ValueError('The denominator must be positive and even')
    predicted = possible_values(n, k)
    d = denominator
    rho = (n-1) * d // 2
    tail = list(range(rho, -1, -d))
    limit = tail.pop(k)
    failures = 0
    values = []
    for s in range(1, limit+1):
        # Keep just the positive frequencies. The negative ones are their
        # reflections, and zero is integral regardless of its multiplicity.
        counts = Counter(s+b for b in tail)
        counts.update(abs(s-b) for b in tail)
        if n % 2 == 0:
            counts[2*s] += 1
        if n >= 4 and (rho-s) % d:
            top = s+tail[0]
            if not top % d or counts[top] != 1:
                raise ValueError(('missing simple noninteger root', n, k, s))
            failures += 1
        reject = any((2*t) % d or (t % d and count % 2)
                     for t, count in counts.items())
        if not reject and (n >= 4 or d in counts):
            values.append(Fraction(limit**2-s**2, d**2))
        if n == 3 and s == d//2 and (reject or d in counts):
            raise ValueError('Unexpected low-dimensional behavior')
    if values[::-1] != predicted:
        raise ValueError((n, k, values, predicted))
    return limit, failures


def verify(through=32, denominator=12):
    if through < 2:
        raise ValueError('Start with dimension 2')
    pairs = points = simple = 0
    for n in range(2, through+1):
        for k in range(n//2):
            trials, hits = local_grid(n, k, denominator)
            pairs += 1
            points += trials
            simple += hits
    return pairs, points, simple


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--through', type=int, default=32)
    parser.add_argument('--denominator', type=int, default=12)
    args = parser.parse_args()
    pairs, points, simple = verify(args.through, args.denominator)
    print(f'{pairs} dimension/degree pairs, {points:,} grid points, '
          f'{simple:,} simple noninteger witnesses for n ≥ 4.')
    print('Dimension 7, scalar values below 9:', possible_values(7))
