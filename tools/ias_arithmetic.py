"""Recheck two examples in C. M. Hong's December 29 preprints.

Recreate the division steps of Burks, Goldstine and von Neumann §5.14,
then evaluate Ramanujan's inequality (70) at the divisor-count records.
https://hexagonmath.org/2612.11603v1 and https://hexagonmath.org/2612.11595v1
"""
from bisect import bisect_right
from math import log, sqrt


def divide(a, b, n):
    r, q = a, 0
    for step in range(1, n+1):
        digit = 1 if r >= 0 else -1
        r, q = 2*r - digit*b, 2*q + digit
        if not (-b <= r < b and (a << step) == b*q + r):
            raise ArithmeticError((a, b, step))
    return q, r


def count(n):
    scale = 1 << n
    endpoints = 0
    for b in range(2, scale):
        for a in range(1, b):
            q, remainder = divide(a, b, n)
            exact = q*b - scale*a == b
            if not (exact == (remainder == -b) == ((scale//2)*a % b == 0)):
                raise ArithmeticError((a, b))
            endpoints += exact
    if endpoints != (n - 2)*(scale//2) + 1:
        raise ArithmeticError(n)
    return endpoints


def ramanujan(limit):
    counts = [0]*(limit+1)
    for k in range(1, limit+1):
        for m in range(k, limit+1, k):
            counts[m] += 1
    primes = [k for k, d in enumerate(counts) if d == 2]
    best = 0
    for n, total in enumerate(counts):
        if total <= best:
            continue
        best = total
        if n < 12:
            continue
        powers, rest = {}, n
        for p in primes:
            while rest % p == 0:
                powers[p] = powers.get(p, 0) + 1
                rest //= p
            if rest == 1:
                break
        j = bisect_right(primes, max(powers))
        k = j - j % 2
        mu, lam = primes[k-1], primes[j]
        t = log(lam)/k
        if any(powers[p]*log(p) <= t for p in primes[:k]):
            raise ArithmeticError(f'Hypothesis failed at {n}')
        denominator = (sqrt((1+powers[2])*log(2)) - sqrt(log(2*mu)))**2
        base = 1 - (t + log(mu))/denominator
        if not base < -1 or base**k <= .5:
            raise ArithmeticError(f'No counterexample at {n}')
        yield n, base, base**k


if __name__ == '__main__':
    for n in range(2, 11):
        print(n, 'fractional bits:', count(n), 'pairs reach the endpoint')
    results = list(ramanujan(100000))
    print(len(results), 'divisor records from 12 to', results[-1][0])
    print('N, base and right side at first record:', results[0])
