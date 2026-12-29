"""Exhaust every oriented path and four-step increasing walk in the Q4 example."""
from collections import Counter
from itertools import product


def schedule():
    # Theorem 15. Bits are numbered from the left. The order within each
    # class is immaterial since those four edges have no common endpoints.
    groups = [(3, 0), (1, 1), (2, 1), (4, 0), (1, 0), (3, 1), (2, 0), (4, 1)]
    edges = []
    for direction, parity in groups:
        flag = 16 >> direction
        other = 0b0101 if direction % 2 else 0b1010
        edges += [(x, x | flag) for x in range(16)
                  if not x & flag and (x & other).bit_count() % 2 == parity]
    return edges


def check(edges):
    edges = [tuple(sorted(edge)) for edge in edges]
    expected = {(v, v ^ bit) for v in range(16) for bit in (1, 2, 4, 8) if not v & bit}
    if len(edges) != 32 or set(edges) != expected:
        raise ValueError('Each edge must occur once')
    rank = {pair: i for i, pair in enumerate(edges, 1)}
    counts = Counter()
    for step in range(1, 5):
        for start, *flips in product(range(16), *((1, 2, 4, 8),) * step):
            path, labels = [start], []
            for bit in flips:
                x = path[-1]
                y = x ^ bit
                labels.append(rank[min(x, y), max(x, y)])
                path.append(y)
            simple = len(set(path)) == len(path)
            if simple:
                counts['paths', step] += 1
            if all(a < b for a, b in zip(labels, labels[1:])):
                if simple:
                    counts['rising', step] += 1
                elif step == 4 and path[0] == path[-1]:
                    counts['loops', step] += 1
                else:
                    raise ValueError('Unexpected repeated vertex')
    return counts


if __name__ == '__main__':
    result = check(schedule())
    print('Steps   paths   rising paths   rising loops')
    for size in range(1, 5):
        print(size, result['paths', size], result['rising', size], result['loops', size])
    if result['rising', 4] or not result['rising', 3]:
        raise SystemExit('Unexpected longest rising path')
