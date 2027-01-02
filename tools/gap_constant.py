#!/usr/bin/env python3
"""Independent rational bounds for (3.12) of Hexagon 2701.01268v1.

No external data or numerical libraries. See reports/prime-gap-pairs-2027-01-01.md
for the reduction of the three-variable integral and the error estimates.
"""
from fractions import Fraction as F
from math import comb

A, B = F(67, 500), F(52, 250)
CAP, THRESHOLD = F(56715, 100000), F(39523, 10000)


def require(value, message):
    if not value:
        raise ValueError(message)


def logarithm(x, n):
    """Enclose log x, x >= 1, from the positive series for 2 atanh((x-1)/(x+1))."""
    require(isinstance(x, F) and x >= 1 and n >= 1, 'log series domain')
    r = (x-1)/(x+1)
    lo = 2*sum(r**(2*k+1)/(2*k+1) for k in range(n))
    err = 2*r**(2*n+1)/((2*n+1)*(1-r*r))
    return lo, lo+err


def inverse_log(left, right, shift, sign, degree):
    """Integrate log(u-1)/(shift+sign*u), for sign = 1 or -1, by Taylor bounds."""
    require(isinstance(left, F) and isinstance(right, F) and 2 <= left < right
            and sign in (-1, 1) and degree >= 1, 'integral domain')
    c, h = (right+left)/2, (right-left)/2
    d = shift+sign*c
    require(d > h and c-1 > h, 'series convergence')
    p, q = h/(c-1), -sign*h/d
    lo, hi = logarithm(c-1, degree)
    # Coefficients of log(c-1+h*t) and 1/(d+sign*h*t) for -1 <= t <= 1.
    poly = [lo] + [(-1)**(k+1)*p**k/k for k in range(1, degree+1)]
    reciprocal = [q**k/d for k in range(degree+1)]
    # Odd powers integrate to zero. Integrate each even monomial exactly.
    value = 2*h*sum(x*y/(i+j+1) for i, x in enumerate(poly)
                    for j, y in enumerate(reciprocal) if (i+j) % 2 == 0)
    log_err = hi-lo + p**(degree+1)/((degree+1)*(1-p))
    inv_err = abs(q)**(degree+1)/(d-h)
    error = 2*h*(log_err/(d-h) + sum(map(abs, poly))*inv_err)
    return value-error, value+error


def integrals(degree=24):
    end = 1/(2*A)-1
    start = (F(1, 2)-B)/A
    one = inverse_log(F(2), end, 0, 1, degree)
    # 1/[u(1/2-au)] = 2/u + 2/[1/(2a)-u].
    first = inverse_log(start, end, 0, 1, degree)
    second = inverse_log(start, end, 1/(2*A), -1, degree)
    two = tuple(2*(x+y) for x, y in zip(first, second))

    # The Buchstab factor is in [1/2, CAP] on the whole integration domain.
    vmin = (1-3*B)/B
    require(1 < vmin < 2 and 1/vmin <= CAP, 'small arguments')
    require(logarithm(1/CAP, degree)[1] < CAP, 'log tangent bound')
    lo, hi = logarithm(B/A, degree)
    kernel = tuple((1/A+1/B)*x - 2*(1/A-1/B) for x in (lo, hi))
    require(kernel[0] > 0, 'kernel sign')
    three = kernel[0]/2, CAP*kernel[1]
    return one, two, three


def combine(one, two, three, *, reverse=False):
    negative = two if reverse else (-two[1], -two[0])
    return tuple(4+4*x+y+2*z for x, y, z in zip(one, negative, three))


def blocks(d, bound=THRESHOLD):
    require(type(d) is int and d >= 2 and isinstance(bound, F) and bound > 0, 'block inputs')
    value = 2*d*d*bound - 4*d + 2
    return value.numerator//value.denominator + 1


def cutoff(d, m, n):
    """Split at r to test for a volume strictly larger than 1/n."""
    require(type(d) is int and type(m) is int and 2 <= d < m, 'dimensions')
    k = comb(m-1, d)
    require(k < n < (d+1)*k, 'nontrivial denominator')
    r = F((d+1)*k-n, d*k)
    lower = (F(1, k)-r**(d+1))/((d+1)*(1-r))
    return r, lower


def denominator(d, m):
    """Least n for which the weighted premise alone forces volume > 1/n."""
    require(type(d) is int and type(m) is int and 2 <= d < m, 'dimensions')
    k = comb(m-1, d)
    # At t = n^(-1/d), (d+1)*t^d - d*t^(d+1) < 1/k precisely when
    # n*((d+1)*k - n)^d < (d*k)^d. The profile is increasing on [0,1].
    lo, hi = k, (d+1)*k
    while lo+1 < hi:
        mid = (lo+hi)//2
        if mid*((d+1)*k-mid)**d < (d*k)**d:
            hi = mid
        else:
            lo = mid
    return hi


def outward(pair, digits=10):
    """Format the lower endpoint down and the upper endpoint up in base ten."""
    scale = 10**digits
    low, high = pair
    left, right = low*scale // 1, -((-high)*scale // 1)
    return tuple(f'{n//scale}.{n%scale:0{digits}d}' for n in (left, right))


def main():
    parts = integrals()
    total = combine(*parts)
    reversed_sign = combine(*parts, reverse=True)
    for label, interval in zip(('I1', 'I2', 'I3', 'C', 'C with plus sign'),
                               (*parts, total, reversed_sign)):
        print(label, *outward(interval))
    require(F('3.937776') < total[0] <= total[1] < F('3.952216') < THRESHOLD,
            'published enclosure')
    require(4 < reversed_sign[0], 'negative control')
    for d in (2, 3, 4):
        m = blocks(d)
        n = denominator(d, m)
        r, lower = cutoff(d, m, n)
        require(lower > F(1, n), 'insufficient volume')
        print(f'd={d} m={m} K={comb(m-1,d)} r={r} volume >= {lower} > 1/{n}')


if __name__ == '__main__':
    main()
