"""Examples for Fang's 2701.00031 and 2701.00036. Check the formulae, not the lower bounds."""
from fractions import Fraction
from math import inf, nextafter, sqrt


def strategy(p):
    """Numerically minimize the worst of the two families of turn costs."""
    if not .5 <= p <= 1:
        raise ValueError('give the probability of the more likely outcome')
    t = (2*p-1)**2

    def sign(r):
        # The numerator N is strictly convex. Thus (r-1) N' - N increases.
        s = sqrt(1 + t*(r*r-1))
        return (r-1)*(2*r+s+t*r*r/s) - (r*r+r*s)

    lo, hi = 1., 3.
    assert sign(lo) < 0 < sign(hi)
    for _ in range(60):
        r = (lo+hi)/2
        if sign(r) > 0:
            hi = r
        else:
            lo = r
    r = (lo+hi)/2
    h = (r*r+r*sqrt(1+t*(r*r-1)))/(2*(r-1))
    q = 1-p
    c = 1/(1-q*(1+r)/h)
    assert abs(h - (p*r*r+q*c)/(r-1)) < 1e-12
    assert abs(h - (q*r*r+p*r*r/c)/(r-1)) < 1e-12
    return r, c, 1+2*h


def walk(p, turns=50):
    """Simulate targets just beyond each turn, always on the side of that turn."""
    r, c, ratio = strategy(p)
    routes = [[scale*r**n for n in range(turns+3)] for scale in (1., c)]

    def distance(route, side, x):
        total = 0.
        for j, radius in enumerate(route):
            if j%2 == side and x <= radius:
                return total+x
            total += 2*radius
        raise ValueError('route too short')

    for route in routes:
        for j, radius in enumerate(route[:turns]):
            x = nextafter(radius, inf)
            a, b = (distance(row, j%2, x) for row in routes)
            value = (p*a+(1-p)*b)/x
            assert value <= ratio + 1e-12
            yield value


def cake(n):
    """Evaluate the balanced-count expression exactly. The theorem assumes n >= 10**6."""
    if n < 2:
        raise ValueError('at least two people required')
    best, den, winner = 0, 1, None
    for k in range(1, n):
        d, rem = divmod(n-1, k)
        # k-rem counts d and rem counts d+1. Clear n(d+1)(d+2).
        s = (d+1)*(d+2)
        a = (k*n+n-k)*s
        b = (n-k)*s+n*(k*(d+2)-rem)
        if a*den > b*best:
            best, den, winner = a, b, (k, d, rem)
    return winner, Fraction(best, den)


if __name__ == '__main__':
    for p in (.5, .6, .75, .9, 1):
        print('probability, multiplier, second start, ratio, observed:', p, *strategy(p), max(walk(p)))
    case, price = cake(1_000_000)
    print('k, smaller count, number of larger counts:', case, 'price:', price, float(price))
