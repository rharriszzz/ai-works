# /// script
# dependencies = ["networkx>=3.0,<4"]
# ///
"""Check Krushkal's bound at 3 + phi on the small graphs in the NetworkX atlas.

Run with uv run tools/golden_coloring.py. Each pair represents a + b*phi.
The finite check of https://hexagonmath.org/2612.07313v1 covers orders 3 to 7.
"""
from itertools import combinations


def times(x, y):
    a, b = x
    c, d = y
    return a*c + b*d, a*d + b*c + b*d  # phi squared equals phi + 1


def positive(x):
    a, b = x
    r = 2*a + b  # twice the value is r + b*sqrt(5)
    if b == 0:
        return r > 0
    if b > 0:
        return r >= 0 or 5*b*b > r*r
    return r > 0 and r*r > 5*b*b


def chromatic(g):
    """Partition vertices into unordered independent sets, then assign colours."""
    vertices = sorted(g, key=lambda v: len(g[v]), reverse=True)
    classes = []

    def visit(i, weight):
        if i == len(vertices):
            return weight
        v = vertices[i]
        a, b = visit_new(i, v, weight)
        for group in classes:
            if group.isdisjoint(g[v]):
                group.add(v)
                c, d = visit(i + 1, weight)
                group.remove(v)
                a, b = a + c, b + d
        return a, b

    def visit_new(i, v, weight):
        # At integer q the next unused colour has q - len(classes) choices.
        factor = 3 - len(classes), 1
        classes.append({v})
        value = visit(i + 1, times(weight, factor))
        classes.pop()
        return value

    return visit(0, (1, 0))


def stacked(g):
    """Undo insertions into triangular faces by deleting degree-three vertices."""
    h = {v: set(g[v]) for v in g}
    while len(h) > 3:
        v = next((v for v in h if len(h[v]) == 3 and
                  all(b in h[a] for a, b in combinations(h[v], 2))), None)
        if v is None:
            return False
        for u in h.pop(v):
            h[u].remove(v)
    return all(len(neighbors) == 2 for neighbors in h.values())


def bound(n):
    result = (1, 0)
    for i in range(n):
        result = times(result, (max(3 - i, 0), 1))
    return result


def main():
    import networkx as nx
    counts = {n: [0, 0] for n in range(3, 8)}
    for g in nx.graph_atlas_g():
        n = len(g)
        if n < 3 or not nx.is_planar(g):
            continue
        p, minimum = chromatic(g), bound(n)
        gap = p[0] - minimum[0], p[1] - minimum[1]
        if (p != minimum and not positive(gap)) or (p == minimum) != stacked(g):
            raise AssertionError((n, list(g.edges()), p, minimum))
        counts[n][0] += 1
        counts[n][1] += int(p == minimum)
    print('vertices   planar   equal')
    for n, (total, equal) in counts.items():
        print(f'{n:8} {total:8} {equal:7}')
    print('Total', sum(a for a, b in counts.values()), 'with equality for',
          sum(b for a, b in counts.values()))


if __name__ == '__main__':
    main()
