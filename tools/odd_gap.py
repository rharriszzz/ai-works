"""Recheck Riley Sturgill's A114137 counterexample using every exponent residue.

K and the primes are from equation (2) and Table 1 of
https://hexagonmath.org/pdf/2612.04148v1. Periods and offsets are unnecessary.
"""

from collections import Counter
from math import isqrt, prod

K = int("553010223918920803669874020524426937957457428322"
        "339115508707224316759025727961261477633614963770"
        "87880005943114519080261763859041224322117")
PRIMES = (3, 5, 7, 11, 13, 19, 29, 31, 37, 41, 43, 61, 71, 73, 109, 113, 127, 151,
          181, 211, 281, 331, 337, 421, 631, 1321, 1429, 2521, 5419, 14449, 23311,
          29191, 54001, 86171, 92737, 106681, 122921, 152041, 649657, 664441,
          870031, 983431, 1711081, 1765891)
PERIOD = 1260


def main():
    if len(set(PRIMES)) != 44 or K % 2 == 0 or K <= max(PRIMES)**2:
        raise ValueError("Size, parity or distinctness test failed")
    for p in PRIMES:
        if p < 3 or any(p % i == 0 for i in range(2, isqrt(p) + 1)):
            raise ValueError(f"Invalid prime {p}")
        if pow(2, PERIOD, p) != 1:
            raise ValueError(f"Period fails for {p}")
    counts = Counter()
    for r in range(PERIOD):
        n = (1 << r) + K
        hits = sum(n % p == 0 for p in PRIMES)
        if hits < 2:
            raise ValueError(f"Too few distinct prime divisors at residue {r}")
        counts[hits] += 1
    # The two primes have product < K. The quotient contributes another factor.
    # Adding any nonnegative multiple of 2*prod(PRIMES) preserves every test.
    print("Prime divisors from the list and residue counts", sorted(counts.items()))
    print("Excluded odd gaps start at", K, "and have step", 2 * prod(PRIMES))


if __name__ == "__main__":
    main()
