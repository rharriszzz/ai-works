"""An integer straight-line drawing of Sulanke's nine-colour example.

The two embeddings were found by splitting the edges and adjusting the
coordinates for legibility. Verification requires only the standard library.
See Volec, Hexagon 2612.13496v1, page 1, for the graph.
"""
from itertools import combinations, product

# Points A through K. Edges are specified by their endpoints.
LAYERS = (([[0, 0], [341, 376], [718, 209], [923, 718], [1000, 0], [1000, 1000], [758, 591], [575, 492],
   [486, 228], [77, 265], [0, 1000]],
  [(0, 4), (0, 9), (0, 10), (1, 2), (1, 5), (1, 7), (1, 8), (1, 9), (2, 4), (2, 7), (3, 5), (3, 6),
   (4, 5), (4, 6), (4, 7), (4, 8), (4, 9), (5, 6), (5, 7), (5, 9), (5, 10), (6, 7), (8, 9)]),
 ([[0, 0], [187, 268], [835, 80], [278, 658], [298, 445], [1000, 0], [176, 85], [136, 774],
   [87, 1000], [496, 334], [503, 150]],
  [(0, 1), (0, 2), (0, 3), (0, 5), (0, 6), (0, 7), (0, 8), (1, 3), (1, 4), (1, 6), (1, 10), (2, 3),
   (2, 5), (2, 6), (2, 8), (2, 9), (2, 10), (3, 4), (3, 7), (3, 8), (3, 9), (3, 10), (4, 10),
   (5, 8), (6, 10), (7, 8), (9, 10)]))


def orient(a, b, c):
    return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])


def layer(points, edges):
    if len(points) != 11 or len({tuple(p) for p in points}) != 11:
        raise ValueError('Expected 11 different vertices')
    seen = set()
    for i, j in edges:
        if not 0 <= i < j < 11 or (i, j) in seen:
            raise ValueError('Unexpected edge')
        seen.add((i, j))
        a, b = points[i], points[j]
        for k, c in enumerate(points):
            if k not in (i, j) and not orient(a, b, c):
                if all(min(x, y) <= z <= max(x, y) for x, y, z in zip(a, b, c)):
                    raise ValueError('Vertex on another edge')
    for (i, j), (u, v) in combinations(edges, 2):
        a, b, c, d = (points[k] for k in (i, j, u, v))
        if orient(a, b, c)*orient(a, b, d) < 0 and orient(c, d, a)*orient(c, d, b) < 0:
            raise ValueError('Crossing')
    return seen


def count_ring(k):
    return sum(all(row[i-1] != row[i] for i in range(5))
               for row in product(range(k), repeat=5))


def check():
    first, second = (layer(*data) for data in LAYERS)
    wanted = {(i, j) for i, j in combinations(range(11), 2)
              if i < 6 or j-i in (1, 4)}
    if first & second or first | second != wanted:
        raise ValueError('Wrong graph')
    # The clique takes six different colours, all prohibited on the ring.
    return len(first), len(second), count_ring(2), count_ring(3)


if __name__ == '__main__':
    earth, moon, eight, nine = check()
    print(f'Earth {earth}, Moon {moon}, total {earth+moon}. No intersections away from shared endpoints.')
    print(f'Completions after fixing A through F: {eight} with 8 colours, {nine} with 9.')
