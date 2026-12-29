"""Recount Barton's published dependency data for liuxiv:2612.0205v2.

Read the two data representations without executing anything in the archive.
This checks their agreement, not the extraction from Liu's paper or its proofs.
"""
from argparse import ArgumentParser
from graphlib import TopologicalSorter
from io import BytesIO
import json
import re
from urllib.request import Request, urlopen
from zipfile import ZipFile

SOURCE = 'https://hexagonmath.org/src/2612.10710v2'


def lean_rows(source):
    # The companion file encodes each index as three octal digits d0 ... d7.
    body = source.split('def v2DagRev204 :', 1)[1].split(':= [', 1)[1]
    raw = re.split(r'\n[ \t]*\]', body, maxsplit=1)[0]
    digits = re.sub(r'\(d([0-7]),d([0-7]),d([0-7])\)',
                    lambda m: str(int(''.join(m.groups()), 8)), raw)
    pairs = json.loads('[' + digits.replace('(', '[').replace(')', ']') + ']')
    if len(dict(pairs)) != len(pairs):
        raise ValueError('Duplicate node in Lean data')
    return dict(pairs)


def check(nodes, other):
    graph = {row['idx']: row['deps'] for row in nodes}
    labels = {row['idx']: row['label'] for row in nodes}
    if len(graph) != len(nodes) or len(set(labels.values())) != len(nodes):
        raise ValueError('Repeated index or label')
    if graph != other:
        raise ValueError('JSON and Lean adjacency lists differ')
    for deps in graph.values():
        if len(deps) != len(set(deps)) or set(deps) - graph.keys():
            raise ValueError('Repeated or unknown dependency')
    order = list(TopologicalSorter(graph).static_order())  # Raises CycleError on a cycle.
    closure = {}
    for idx in order:
        closure[idx] = {idx}.union(*(closure[d] for d in graph[idx]))
    root, = (idx for idx in graph if labels[idx] == '1.2')
    outside = [labels[i] for i in sorted(graph.keys() - closure[root])]
    return len(nodes), sum(map(len, graph.values())), len(closure[root]), outside


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('archive', nargs='?', help='optional local copy of the v2 source ZIP')
    path = parser.parse_args().archive
    if not path:
        request = Request(SOURCE, headers={'User-Agent': 'AI-Works digest reader/1.0'})
        with urlopen(request, timeout=30) as response:
            path = BytesIO(response.read())
    with ZipFile(path) as bundle:
        nodes = json.loads(bundle.read('anc/liuxiv_2612_0205v2_dag.json'))['nodes']
        lean = bundle.read('anc/V2MonographDAGAndDispatch2506.lean').decode()
    count, edges, reached, outside = check(nodes, lean_rows(lean))
    print(f'JSON and Lean data agree. {count} entries, {edges} links, no cycles.')
    print(f'Reachable from 1.2 including itself: {reached}. Outside: {outside}')


if __name__ == '__main__':
    main()
