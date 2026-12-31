"""Reconstruct and check the five-connected example in Hexagon 2612.12782v1.

Construction and witness adapted from Adam Taheri, sections 1, 3, 4 and 6,
https://hexagonmath.org/pdf/2612.12782v1 (CC BY 4.0,
https://creativecommons.org/licenses/by/4.0/). This is a separate checker.
Run offline with python3 tools/forest267.py. With --compare, give the path
of the author's verification folder at commit 6787c151 of adamtaheri/math.
"""
from argparse import ArgumentParser
from collections import Counter, deque
from itertools import combinations
import json
from math import comb
from pathlib import Path


def adjacency(edges):
    neighbours = {}
    for a, b in edges:
        if a == b or b in neighbours.get(a, ()):
            raise ValueError("Loop or duplicate edge")
        neighbours.setdefault(a, set()).add(b)
        neighbours.setdefault(b, set()).add(a)
    return neighbours


def disk():
    edges = []
    for a, b, q in [([6, 11, 16, 20, 19], [5, 13, 17, 18, 15], 14),
                    ([7, 8, 10, 12, 9], [25, 24, 23, 22, 21], 26)]:
        for i in range(5):
            edges.extend([(a[i-1], a[i]), (b[i-1], b[i]), (b[i], q),
                          (a[i], b[i]), (a[i], b[i-1])])
    edges.remove((6, 11))
    return edges + [(6, 7), (6, 9), (19, 9), (20, 9), (20, 12), (16, 12),
                    (11, 12), (11, 10)]


# Only the two rims interact with other vertices in the connector.
RIM = (5, 6, 7, 8, 10, 11)
LINKS = [(10, 36), (11, 36), (11, 35), (11, 41)]
LINKS += [(0, v) for v in (6, 7, 8, 10, 36, 37)]
LINKS += [(1, v) for v in (6, 5, 11, 41, 40, 38)]
PATH = (11, 16, 17, 14, 15, 19, 9, 21, 25, 24, 23,
        36, 49, 48, 44, 43, 46, 42, 52, 51, 55, 54)


def assemble():
    inside = disk()
    connector = inside + [(a+30, b+30) for a, b in inside] + LINKS
    edges, witness = [], {0}
    for i in range(3):
        for j in range(2):
            start = 3 + 44*(2*i+j)
            labels = {0: i, 1: (i+1) % 3}
            labels.update({v: start+v-5 for v in range(5, 27)})
            labels.update({v: start+v-13 for v in range(35, 57)})
            edges.extend((labels[u], labels[v]) for u, v in connector)
            witness.update(labels[v] for v in PATH)
            # b_i to a_(i+1), a_i to a_(i+1), and one twin edge per pair.
            next_a = 3 + 44*(2*((i+1) % 3)+j) + 24
            edges.extend([(labels[38], next_a), (labels[37], next_a)])
            if j == 0:
                edges.append((labels[6], labels[6]+44))
    adjacency(edges)  # Reject repeated edges before sorting.
    return sorted((min(u, v), max(u, v)) for u, v in edges), sorted(witness)


def components(graph, vertices):
    left = set(vertices)
    while left:
        group = {left.pop()}
        stack = list(group)
        while stack:
            new = graph[stack.pop()] & left
            left -= new
            group.update(new)
            stack.extend(new)
        yield group


def sphere(graph):
    """Fill each triangle. Every vertex link must be one cycle.

    This makes a closed triangulated surface. Connectedness and Euler
    characteristic 2 identify the sphere by the classification of surfaces.
    """
    if len(list(components(graph, graph))) != 1:
        raise ValueError("Disconnected surface")
    for ring in graph.values():
        if (any(len(graph[v] & ring) != 2 for v in ring)
                or len(list(components(graph, ring))) != 1):
            raise ValueError("A vertex link is not one cycle")
    edges = sum(map(len, graph.values())) // 2
    faces = 2 * edges // 3
    if 3*faces != 2*edges or len(graph)-edges+faces != 2:
        raise ValueError("Wrong Euler characteristic")
    return faces


def connected_after_four(graph):
    """Five internally disjoint paths from each of five roots to each target.

    At least one root survives any four deletions. Each other surviving
    vertex retains a path to that root. Split every vertex into an in-node
    and an out-node connected by one unit-capacity arc. Start after the
    source split and stop before the destination split.
    """
    n = len(graph)
    network = [set() for _ in range(2*n)]
    for v in range(n):
        network[v].add(v+n)
        network[v+n].update(graph[v])
    for root in range(5):
        for target in range(n):
            if root == target:
                continue
            residual = [row.copy() for row in network]
            for _ in range(5):
                prev = {root+n: None}
                queue = deque(prev)
                while queue and target not in prev:
                    v = queue.popleft()
                    for w in residual[v]:
                        if w not in prev:
                            prev[w] = v
                            queue.append(w)
                if target not in prev:
                    return False
                w = target
                while prev[w] is not None:
                    v = prev[w]
                    residual[v].remove(w)
                    residual[w].add(v)
                    w = v
    return True


def large_forests(graph, minimum):
    """Grow induced forests, merging components at each selected vertex."""
    order = sorted(graph, key=lambda v: -len(graph[v]))

    def visit(i, needed, groups):
        if len(order)-i < needed:
            return
        if i == len(order):
            yield groups
            return
        v = order[i]
        yield from visit(i+1, needed, groups)
        merged, others = {v}, []
        for group in groups:
            contacts = graph[v] & group
            if len(contacts) > 1:
                return  # Choosing v would close a cycle.
            if contacts:
                merged.update(group)
            else:
                others.append(group)
        yield from visit(i+1, needed-1, others+[merged])

    yield from visit(0, minimum, [])


def rim_profiles():
    """Only retain which rim vertices meet, with multiplicities."""
    counts = Counter()
    for groups in large_forests(adjacency(disk()), 11):
        if sum(map(len, groups)) > 11:
            raise ValueError("Larger disk forest found")
        hits = [tuple(v for v in RIM if v in g) for g in groups]
        counts[tuple(sorted(h for h in hits if h))] += 1
    return counts


def connector_state(first, second):
    """After contracting the disk trees, return None on a cycle, else pole connectivity."""
    owner = {0: 0, 1: 1}
    for offset, profile in [(0, first), (30, second)]:
        for group in profile:
            for v in group:
                owner[v+offset] = group[0]+offset
    for a, b in LINKS:
        if a not in owner or b not in owner:
            continue
        x, y = owner[a], owner[b]
        if x == y:
            return None
        for v in owner:
            if owner[v] == x:
                owner[v] = y
    return owner[0] == owner[1]


def check(compare=None):
    edges, chosen = assemble()
    graph = adjacency(edges)
    if compare:
        external = [tuple(map(int, line.split()))
                    for line in (compare/"G267.edges").read_text().splitlines()]
        if external != edges or chosen != sorted(json.loads((compare/"forest133.json").read_text())):
            raise ValueError("Published graph or forest differs")
        print("Published edge list and 133-vertex witness match.")
    faces = sphere(graph)
    if set(graph) != set(range(267)) or not connected_after_four(graph):
        raise ValueError("Check graph labels and connectivity")
    print(len(graph), "vertices,", len(edges), "edges,", faces, "faces. Five roots passed.")
    profiles = rim_profiles()
    states = Counter()
    for a, ca in profiles.items():
        for b, cb in profiles.items():
            states[connector_state(a, b)] += ca*cb
    print(profiles.total(), "disk forests,", len(profiles), "rim profiles.")
    print(states.total(), "ordered pairs,", states[True], "join both poles,",
          states[False], "keep them apart. Other pairs have cycles.")
    if not profiles or states[False]:
        raise ValueError("Connector bound failed")
    # Two full connectors between selected poles would make a cycle.
    bounds = [6*22+t-comb(t, 2) for t in range(4)]
    sites = set(chosen)
    sizes = sorted(len(g) for g in components(graph, sites))
    induced = sum(a in sites and b in sites for a, b in edges)
    if induced != len(sites)-len(sizes) or len(sites) != max(bounds):
        raise ValueError("Forest does not attain the upper bound")
    print("Upper bounds by poles selected:", bounds)
    print("Witness:", len(sites), "vertices,", induced, "edges, tree sizes", sizes)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--compare", type=Path)
    check(parser.parse_args().compare)
