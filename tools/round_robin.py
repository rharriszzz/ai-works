"""How many rounds must be changeable to connect all six- or eight-team draws?

Round order and order within each pair do not matter. Team names stay fixed.
The general existence question is in Hexagon 2612.13501v1.
"""
from collections import Counter, defaultdict
from functools import reduce
from itertools import combinations
from operator import or_


def schedules(n):
    if n not in (4, 6, 8):
        raise ValueError('enumerator for 4, 6 or 8 named teams')
    pairs = list(combinations(range(n), 2))
    bits = {pair: 1 << i for i, pair in enumerate(pairs)}

    def rounds(teams):
        if not teams:
            yield 0
            return
        a, *rest = teams
        for i, b in enumerate(rest):
            for mask in rounds(rest[:i]+rest[i+1:]):
                yield mask | bits[a, b]

    by_pair = defaultdict(list)
    for mask in rounds(range(n)):
        for bit in bits.values():
            if mask & bit:
                by_pair[bit].append(mask)

    def visit(todo, draw):
        if not todo:
            yield tuple(sorted(draw))
            return
        # Each unused pair appears in exactly one remaining round.
        for mask in by_pair[todo & -todo]:
            if mask & todo == mask:
                yield from visit(todo ^ mask, draw+[mask])
    return list(visit((1 << len(pairs))-1, []))


def components(draws, width):
    # Two draws agreeing on all but width rounds can switch in a single move.
    # Merge the draws in every such group without materialising the cliques.
    parent = list(range(len(draws)))
    first = {}

    def root(i):
        while i != parent[i]:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for i, draw in enumerate(draws):
        for shared in combinations(draw, len(draw)-width):
            j = first.setdefault(shared, i)
            parent[root(i)] = root(j)
    return Counter(Counter(root(i) for i in range(len(draws))).values())


def distances(draws, width):
    """Counts of unordered pairs by shortest distance. Index 0 counts draws."""
    common = defaultdict(list)
    for i, draw in enumerate(draws):
        for key in combinations(draw, len(draw)-width):
            common[key].append(i)
    neighbours = [set() for _ in draws]
    for group in common.values():
        for i in group:
            neighbours[i].update(group)
    # Each integer represents a set of draws. At distance d+1 take the union
    # of the sets reachable from all neighbours, including the draw itself.
    n = len(draws)
    reached = [1 << i for i in range(n)]
    counts = [n]
    total = n
    while total < n*n:
        reached = [reduce(or_, map(reached.__getitem__, row)) for row in neighbours]
        size = sum(bits.bit_count() for bits in reached)
        if size == total:
            raise ValueError('disconnected')
        counts.append((size-total)//2)
        total = size
    return counts


if __name__ == '__main__':
    for n in (6, 8):
        draws = schedules(n)
        print(n, 'teams, distinct draws', len(set(draws)))
        for width in range(2, n):
            counts = components(draws, width)
            print('width', width, 'components by size', sorted(counts.items()))
            if len(draws) in counts:
                print('Unordered pairs by distance, starting at 1:', distances(draws, width)[1:])
                break
