"""Check the three-row game by minimizing over interchangeable columns.

A sorted tuple of masks encodes the nonempty columns. No theorem about the
winner is assumed. Equal columns can be chosen in any order.
"""
from functools import cache
from itertools import product
from collections import Counter
from math import comb


def moves(board):
    groups = Counter(board)
    # Any nonempty subset of one column.
    for mask in groups:
        sub = mask
        while sub:
            child = list(board)
            child.remove(mask)
            if mask != sub:
                child.append(mask ^ sub)
            yield tuple(sorted(child))
            sub = (sub - 1) & mask
    # Choose a count of each column type for a single row.
    for bit in (1, 2, 4):
        choices = [range(n+1) if col & bit else range(1) for col, n in groups.items()]
        for take in product(*choices):
            if sum(take) < 2:  # All singleton moves were already counted.
                continue
            child = []
            for (mask, n), removed in zip(groups.items(), take):
                child.extend([mask] * (n - removed))
                if mask != bit:
                    child.extend([mask ^ bit] * removed)
            yield tuple(sorted(child))


@cache
def winning(board):
    return any(not winning(child) for child in moves(board))


def openings(n):
    board = (7,) * n
    return {child for child in moves(board) if not winning(child)}


if __name__ == '__main__':
    for n in range(1, 10):
        actual = openings(n)
        if n == 1:
            assert actual == {()}
        if n == 3:
            assert not actual
        if n % 2 == 0:
            assert (6,) * n in actual
        if n >= 5 and n % 2:
            assert actual == {(c,) * (n-3) + (7,) * 3 for c in (3, 5, 6)}
        # A full board has identical columns, so count all choices of columns
        # that give each winning shape. A whole-column deletion leaves only 7s.
        count = sum(comb(n, n - child.count(7)) for child in actual)
        print(f'3 x {n}: {count} winning openings')
