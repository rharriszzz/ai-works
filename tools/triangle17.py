"""Exhaust the 17-point circle in C. M. Hong, Hexagon 2612.12335v1, Theorem 3.

Tests the construction only. The lower bound needs a separate search.
"""
from itertools import combinations
from collections import Counter

POINTS = tuple(range(1, 18))


def red(a, b):
    step = abs(a - b)
    return min(step, 17 - step) <= 3


def triangles():
    for triple in combinations(POINTS, 3):
        colours = {red(i, j) for i, j in combinations(triple, 2)}
        if len(colours) == 1:
            yield sum(1 << (n - 1) for n in triple), colours.pop()


def survey(size=9):
    masks = list(triangles())
    counts, example = Counter(), {}
    for chosen in combinations(POINTS, size):
        sample = sum(1 << (n - 1) for n in chosen)
        r = b = 0
        for mask, is_red in masks:
            if sample & mask == mask:
                if is_red:
                    r += 1
                else:
                    b += 1
        counts[r, b] += 1
        example.setdefault((r, b), chosen)
    return counts, example


if __name__ == '__main__':
    for n in (8, 9):
        counts, examples = survey(n)
        print(n, 'points,', sum(counts.values()), 'choices')
        for i, colour in enumerate(('red', 'blue')):
            low = min(x[i] for x in counts)
            cases = sum(v for k, v in counts.items() if k[i] == low)
            print('Minimum', colour, low, 'in', cases, 'choices')
