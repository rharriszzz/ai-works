"""Check the finite part of arXiv:2612.26449 with a different set of primes.

Run with python3 tools/brocard_check.py. This tests n below one million.
The bound on n is a separate result and is not derived by this program.
"""
from math import factorial, isqrt

LIMIT = 1_000_000


def primes():
    # The published certificate uses primes congruent to 3 modulo 4.
    for p in range(LIMIT + 1, 2 * LIMIT, 4):
        if all(p % d for d in range(3, isqrt(p) + 1, 2)):
            yield p


def check():
    small = [n for n in range(8) if isqrt(factorial(n) + 1) ** 2 == factorial(n) + 1]
    remaining = range(8, LIMIT)
    print("Solutions below 8:", small)
    for p in primes():
        squares = bytearray(p)
        for x in range(p // 2 + 1):
            squares[x * x % p] = 1
        # Only retest indices that survived all the previous primes.
        survivors = []
        first, residue = 1, 1
        for n in remaining:
            for k in range(first, n + 1):
                residue = residue * k % p
            first = n + 1
            if squares[(residue + 1) % p]:
                survivors.append(n)
        print(f"Modulo {p}: {len(survivors)} remaining")
        if not survivors:
            return small
        remaining = survivors
    raise RuntimeError(f"Could not exclude all candidates: {len(remaining)} left")


if __name__ == "__main__":
    if check() != [4, 5, 7]:
        raise ValueError("Unexpected solution set")
