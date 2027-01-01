"""Direct game, backward integer cutoffs and counts for Hexagon 2612.13554v1."""
from argparse import ArgumentParser
from collections import Counter
from functools import cache
from math import factorial
from fractions import Fraction


def cutoffs(n):
    """First losing minimum row length for each positive number of rows."""
    if n < 1:
        raise ValueError('positive total required')
    a = [0]*n + [1]
    for k in range(n-1, 0, -1):
        a[k] = (n - a[k+1])//k + 1
    return a


def counts(n):
    """All and losing counts by number of rows. One partition table column at a time."""
    limits = cutoffs(n)
    data = [1] + [0]*n
    for k in range(1, n+1):
        for r in range(k, n+1):
            data[r] += data[r-k]
        excess = n - k*limits[k]
        yield k, data[n-k], 0 if excess < 0 else data[excess]


def partitions(n, maximum=None):
    if not n:
        yield ()
    for top in range(min(maximum or n, n), 0, -1):
        for tail in partitions(n-top, top):
            yield (top,)+tail


def legal(before, after):
    """The three indexed rules of Hida, Definition 1, on positive partitions."""
    k = len(before)
    s = before[-1]
    return (len(after) > k and sum(after) == sum(before)
            and all(a <= b for a, b in zip(after, before))
            and all(x == s for x in after[k-1:-1])
            and (after[-1] >= s or after[0] == s))


def moves(rows):
    """Enumerate retained rows once. Their complement must fill whole new rows,
    except when every retained row has been reduced to the old minimum.
    """
    s, k, n = rows[-1], len(rows), sum(rows)

    def fill(i, last, left):
        if i == k or last == s:
            if left % s == 0:
                yield (s,)*(left//s)
            return
        for x in range(min(rows[i], last, left-(k-i)*s), s-1, -1):
            for rest in fill(i+1, x, left-x):
                yield (x,)+rest

    if n >= (k+1)*s:
        yield from fill(0, rows[0], n)
    if n % s:
        yield (s,)*(n//s)+(n % s,)


@cache
def losing(rows):
    return not any(losing(child) for child in moves(rows))


def bracket(k, j):
    """Two consecutive partial sums for beta_k, strictly on opposite sides."""
    total = Fraction()
    for i in range(j+1):
        total += Fraction((-1)**i*factorial(k-1), factorial(k+i))
    return sorted((total, total+Fraction((-1)**(j+1)*factorial(k-1), factorial(k+j+1))))


def verify(top):
    boards = steps = 0
    for n in range(1, top+1):
        a = cutoffs(n)
        by_k, by_loss = Counter(), Counter()
        for rows in partitions(n):
            k = len(rows)
            by_k[k] += 1
            by_loss[k] += losing(rows)
            assert losing(rows) == (rows[-1] >= a[k]), rows
            for target in moves(rows):
                assert legal(rows, target), (rows, target)
                steps += 1
            boards += 1
        for k, total, lost in counts(n):
            assert (total, lost) == (by_k[k], by_loss[k]), (n,k)
            lo, hi = bracket(k, 14)
            assert a[k]-1 <= n*lo < n*hi <= a[k], (n,k)
    return boards, steps


if __name__ == '__main__':
    p = ArgumentParser(description=__doc__)
    p.add_argument('--through', type=int, default=25)
    args = p.parse_args()
    print('Boards, legal moves:', verify(args.through))
    for n in (12, 22, 32, 50, 100, 200, 500, 1000):
        totals = list(counts(n))
        total = sum(t for k,t,b in totals)
        lost = sum(b for k,t,b in totals)
        print(n, lost, 'of', total, f'{100*lost/total:.7g}%')
