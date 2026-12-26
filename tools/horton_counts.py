"""Count convex polygons and empty ones in a specific integer Horton set.

Following Horton's construction as presented by C. M. Hong, Hexagon
2612.08635v1. The counts below use our own heights and exact arithmetic.
"""
from collections import defaultdict
from functools import cmp_to_key
from itertools import combinations


def horton(n):
    """Coordinates in increasing x order, with the odd columns raised."""
    if n <= 1:
        return [(0, 0)] if n else []
    lower, upper = horton((n+1)//2), horton(n//2)
    # Within a half, points are at least 2 columns apart. A secant
    # changes height by at most (n-1)*height/2 over the whole picture.
    rise = n * (1 + max(y for x, y in lower + upper))
    return sorted([(2*x, y) for x, y in lower] +
                  [(2*x+1, y+rise) for x, y in upper])


def turn(a, b, c):
    return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])


def counts(points, limit=7):
    """Map length to (convex subsets, empty convex subsets).

    Give each polygon its unique leftmost vertex. The other vertices lie
    in a half-plane, so increasing polar angle gives a simple fan. Extend
    its outer chain with left turns only. The two turns at the ends and
    the turn at the root are automatic. An interior point must belong
    to one of the fan triangles because no three points are collinear.
    """
    p = sorted(points)
    n = len(p)
    if len({x for x, _ in p}) != n:
        raise ValueError('Need distinct x coordinates')
    side = [[0]*n for _ in p]
    for i, j, k in combinations(range(n), 3):
        cross = turn(p[i], p[j], p[k])
        if not cross:
            raise ValueError('Collinear points')
        a, b, c = (i, j, k) if cross > 0 else (i, k, j)
        side[a][b] |= 1 << c
        side[b][c] |= 1 << a
        side[c][a] |= 1 << b

    result = {size: [0, 0] for size in range(3, limit+1)}
    for r in range(n-2):
        order = sorted(range(r+1, n), key=cmp_to_key(
            lambda a, b: -turn(p[r], p[a], p[b])))
        empty = {(a, b): not (side[r][a] & side[a][b] & side[b][r])
                 for a, b in combinations(order, 2)}
        # The last two indices determine which vertices can come next.
        tails = {(a, b): [1, int(e)] for (a, b), e in empty.items()}
        for size in result:
            more = defaultdict(lambda: [0, 0])
            for (a, b), (all_count, clear_count) in tails.items():
                result[size][0] += all_count
                result[size][1] += clear_count
                if size == limit:
                    continue
                for c in order:
                    if (b, c) in empty and (side[a][b] >> c) & 1:
                        pair = more[b, c]
                        pair[0] += all_count
                        if empty[b, c]:
                            pair[1] += clear_count
            tails = more
    return result


if __name__ == '__main__':
    for size, (total, clear) in counts(horton(63)).items():
        print(f'{size} sides, {total:,} convex, {clear:,} empty')
