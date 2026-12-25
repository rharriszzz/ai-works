"""Exhaustive checks of Enyan Li's Sardine rule (Hexagon 2612.07782v1, Eq. 1)."""
from collections import Counter

START = '1110011100110011000'


def rotate(x, n, shift):
    shift %= n
    return ((x << shift) & ((1 << n) - 1)) | (x >> (n - shift))


def tick(x, n):
    """Site i is bit n-1-i. Compute simultaneous updates with bit operations."""
    left = rotate(x, n, -1)
    right = rotate(x, n, 1)
    empty_neighbours = ((1 << n) - 1) ^ (left | right)
    from_right = right & (x ^ rotate(right, n, 1))
    from_left = x & left & rotate(left, n, -1)
    return empty_neighbours | from_left | from_right


def trace(word):
    n = len(word)
    x = start = int(word, 2)
    rotations = {rotate(start, n, k): k for k in reversed(range(n))}
    seen, relative = set(), None
    while x not in seen:
        seen.add(x)
        x = tick(x, n)
        if relative is None and x in rotations:
            relative = (len(seen), rotations[x])
    if x == start:
        return relative, len(seen)
    return None, None


def census(n):
    """Classify every labelled starting state. Include the cycle in its basin."""
    labels = [0] * (1 << n)
    periods = Counter()
    for start in range(len(labels)):
        if labels[start]:
            continue
        path = {}
        x = start
        while not labels[x] and x not in path:
            path[x] = len(path)
            x = tick(x, n)
        length = labels[x]
        if not length:
            length = len(path) - path[x]
            periods[length] += 1
        for state in path:
            labels[state] = length
    return periods, Counter(labels)


if __name__ == '__main__':
    print('First rotation (step, left shift) and exact return', trace(START))
    for n in (18, 19, 20):
        periods, basins = census(n)
        print(n, 'sites. Longest cycle', max(periods), 'total cycles', sum(periods.values()))
        if n == 19:
            print('period, cycles, states on cycles, starting states')
            for p in sorted(periods):
                print(p, periods[p], p * periods[p], basins[p])
