"""Count shortest paths on four labelled pegs without assuming a particular split.

Each state has two bits per disk, with the smallest disk first. A disk can move
between two pegs iff neither peg holds a smaller disk. Hence the first occurrence
of either peg in the state determines the unique legal move for that pair.
"""
from array import array
from itertools import combinations


def count(n):
    if not 1 <= n <= 11:
        raise ValueError('Choose 1 through 11 disks')
    # Meet in the middle. An odd distance has one central edge per shortest path.
    size = 4**n
    depth = array('b', [-1]) * size
    paths = [0] * size
    depth[0] = 0
    paths[0] = 1
    pairs = [(a, b, a ^ b) for a, b in combinations(range(4), 2)]

    def moves(state):
        for a, b, mask in pairs:
            for shift in range(0, 2*n, 2):
                peg = (state >> shift) & 3
                if peg == a or peg == b:
                    yield state ^ (mask << shift)
                    break

    # Interchanging peg 0 with 3 and peg 1 with 2 complements every bit.
    flip = size - 1
    edge = [0]
    level = 0
    while edge:
        result = sum(paths[x] * paths[x ^ flip] for x in edge if depth[x ^ flip] == level)
        if result:
            return 2 * level, result
        next_level = []
        for x in edge:
            for y in moves(x):
                if depth[y ^ flip] == level:
                    result += paths[x] * paths[y ^ flip]
                if depth[y] == -1:
                    depth[y] = level + 1
                    next_level.append(y)
                if depth[y] == level + 1:
                    paths[y] += paths[x]
        if result:
            return 2 * level + 1, result
        edge = next_level
        level += 1
    raise RuntimeError('No path')


if __name__ == '__main__':
    for disks in range(1, 12):
        print(disks, *count(disks), flush=True)
