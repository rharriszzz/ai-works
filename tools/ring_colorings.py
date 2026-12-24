"""Test Welsh's inequality on the cylinders in Ireland, hexagon:2612.07342v1.

Each ring has width vertices in cyclic order. Vertex c on a new ring touches
vertices c and c+1 on the old ring, as well as its two new neighbours.
Counts include every labelling of the colours, including unused colours.
"""
from collections import Counter
from functools import cache


def normalize(row):
    """Rename colours in order of first appearance."""
    names = {}
    return tuple(names.setdefault(c, len(names)) for c in row)


@cache
def representative(row):
    """Cyclic shifts and global colour permutations preserve extension counts."""
    return min(normalize(row[i:] + row[:i]) for i in range(len(row)))


def extensions(old, colors):
    """Count labelled successors by orbit. The initial row uses a dummy -1."""
    totals = Counter()
    row = []
    width = len(old)

    def extend(i):
        if i == width:
            totals[representative(normalize(row))] += 1
            return
        for c in range(colors):
            if c == old[i] or c == old[(i + 1) % width]:
                continue
            if (row and c == row[-1]) or (i == width - 1 and c == row[0]):
                continue
            row.append(c)
            extend(i + 1)
            row.pop()

    extend(0)
    return totals


def counts(colors, rings=8, width=9):
    """Yield the number of colourings after each ring is added."""
    if colors < 1 or rings < 1 or width < 3:
        raise ValueError("Need positive colours and rings and width at least three")
    ways = extensions((-1,) * width, colors)
    yield sum(ways.values())
    if rings == 1:
        return
    transitions = {old: extensions(old, colors) for old in ways}
    for _ in range(1, rings):
        new = Counter()
        for old, number in ways.items():
            for row, multiplicity in transitions[old].items():
                new[row] += number * multiplicity
        ways = new
        yield sum(ways.values())


if __name__ == '__main__':
    print('Rings   P(3)   P(4)   P(5)   P(3)P(5)/P(4)^2   fails')
    for n, (a, b, c) in enumerate(zip(*(counts(k) for k in (3, 4, 5))), 1):
        print(n, a, b, c, f'{a*c/(b*b):.8f}', a*c > b*b)
