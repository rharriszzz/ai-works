"""Check every prescribed matching on the 2-, 3- and 4-cubes.

An undirected tour is counted once, ignoring the starting vertex and direction.
Small cases only. This does not test the large-dimension theorem.
"""
from collections import Counter


def neighbours(v, n):
    for bit in range(n):
        yield v ^ (1 << bit)


def edge(u, v):
    return (min(u, v), max(u, v))


def matchings(free, n):
    """Remove the least free vertex, either alone or with its partner."""
    if not free:
        yield frozenset()
        return
    v = min(free)
    rest = free - {v}
    yield from matchings(rest, n)
    for w in neighbours(v, n):
        if w in rest:
            for smaller in matchings(rest - {w}, n):
                yield smaller | {(v, w)}


def tours(n):
    """Start at zero. Choose the orientation with the smaller first step."""
    def walk(path, free):
        if not free:
            if path[-1].bit_count() == 1 and path[1] < path[-1]:
                yield path
            return
        for v in neighbours(path[-1], n):
            if v in free:
                yield from walk(path + (v,), free - {v})

    yield from walk((0,), set(range(1, 1 << n)))


def coverage(n):
    # One bit per tour. Intersect the lists of tours using each required edge.
    uses = {}
    count = 0
    for count, path in enumerate(tours(n), 1):
        for u, v in zip(path, path[1:] + (0,)):
            key = edge(u, v)
            uses[key] = uses.get(key, 0) | (1 << (count - 1))
    histogram = Counter()
    for prescribed in matchings(set(range(1 << n)), n):
        possible = (1 << count) - 1
        for key in prescribed:
            possible &= uses.get(key, 0)
        if not possible:
            raise ValueError(f'No tour for {prescribed}')
        histogram[possible.bit_count()] += 1
    return count, histogram


if __name__ == '__main__':
    for dimension in (2, 3, 4):
        total, counts = coverage(dimension)
        print(f'Q{dimension}: {total} tours, {sum(counts.values())} matchings, '
              f'minimum {min(counts)} tours per matching')
