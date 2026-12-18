"""Test Theorem 1.1 of Hexagon 2612.04000v1 by direct integer summation."""
from math import comb, isqrt


def test_primes(limit=1000):
    row = [1]
    factors = [comb(2*j, j)**2 * (-16)**j for j in range(limit // 2 + 1)]
    partial = checked = 0
    for k in range(limit - 1):
        # Pascal's row gives binom(k, 2j). Keep full integers until the last step.
        a = sum(c*c*factors[j] for j, c in enumerate(row[::2]))
        partial += (-1)**k * (42*k + 37) * a
        p = k + 1
        if p >= 2 and all(p % d for d in range(2, isqrt(p) + 1)):
            symbol = 0 if p == 7 else 1 if p % 7 in (1, 2, 4) else -1
            if (partial - p * (21*symbol + 16)) % (p*p):
                raise ValueError(f'Failed at p={p}')
            checked += 1
        row = [1] + [u+v for u,v in zip(row, row[1:])] + [1]
    print(f'All {checked} primes below {limit} passed.')


if __name__ == '__main__':
    test_primes()
