"""Count the coefficient triples for which Euler's Theorem VI fails.

A finite check of Michel Hua, https://hexagonmath.org/2612.06781v1.
"""
from itertools import product
from math import isqrt


def failures(p):
    # For an odd prime there are two possible sets of values a*x^2 (x != 0).
    # Collect their multiplicities directly, without assuming the classification.
    nonzero = range(1, p)
    squares = {x*x % p for x in nonzero}
    classes = {}
    for a in nonzero:
        values = frozenset(a*s % p for s in squares)
        classes[values] = classes.get(values, 0) + 1
    count = 0
    for a, b, c in product(classes, repeat=3):
        if all((-x-y) % p not in c for x in a for y in b):
            count += classes[a]*classes[b]*classes[c]
    return count


if __name__ == '__main__':
    primes = [p for p in range(2, 1001) if all(p % k for k in range(2, isqrt(p)+1))]
    counts = {p: failures(p) for p in primes}
    exceptions = {p: n for p, n in counts.items() if n}
    assert exceptions == {2: 1, 3: 6, 5: 16}
    print(len(primes), 'primes through', primes[-1])
    print('Ordered coefficient triples covered', sum((p-1)**3 for p in primes))
    print('Failures by prime', exceptions)
