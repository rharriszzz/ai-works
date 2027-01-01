"""Independent finite check of the one-board Ramsey draw, Hexagon 2701.00949v1.

Use --download DIR or pass the path to the checked-out lean/SR directory.
Read the certificate as data. No Lean code is executed. This tests the finite
table in Appendices C–E. Soundness of the endgames and the infinite strategy
are separate arguments. Python 3.10+, standard library only.
"""
import argparse
from collections import Counter
from dataclasses import dataclass, replace
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import re
from urllib.request import urlopen

REV = '5beeb53ccbf154025339d63bf4d56b825668628d'
BASE = f'https://raw.githubusercontent.com/6/clank-lab/{REV}/results/strong-ramsey-draw/lean/SR/'
HASHES = {
    'Data0': '05fb9306d5f9d86e87ec07d319d11396f7426ed093fa22fb2e6420aa49ff1369',
    'Data1': '39c4637ba3f49b7ea68a3389e0c34d0816c7f11e89575eea1a0924e28a949d5e',
    'Data2': '93d53882aa1601e19ee2435b4c3e3f11b4701a5fbefbf12fe5aa3483aa971555',
    'Data3': 'b5475673597ec5ebb403c8b669bedc7c657a25655bcb2b67910ac61497264489',
    'Table': '1baa82522096e9ec9b0b909d7edb063f9f218f0dbbe74e0dd3c4e0a88e4dc890',
}
M = 8055
CASES = (111542, 63720, 8055, 7648, 1134, 2268)


def check(condition, reason):
    if not condition:
        raise ValueError(reason)


@dataclass(frozen=True)
class Record:
    k: int
    red: tuple
    blue: tuple
    i: int
    j: int
    hints: tuple
    moves: tuple


def graph(k, bits):
    """Change representation once. All subsequent graph operations use sets."""
    check(0 <= k <= 14 and bits < 1 << (16*k), 'row support')
    rows = tuple(frozenset(j for j in range(16) if bits >> (16*i+j) & 1) for i in range(k))
    check(all(j < k and j != i and i in rows[j] for i, row in enumerate(rows) for j in row), 'simple graph')
    return rows


def parse(line):
    fields = re.fullmatch(r'def d(\d+) : ND := ⟨(\d+),(\d+),(\d+),(\d+),(\d+),\[(.*?)\],\[(.*?)\]⟩', line)
    check(fields, 'record syntax')
    key, k, red, blue, i, j = map(int, fields.groups()[:6])
    hints = []
    for part in fields[7].split(',') if fields[7] else ():
        typ, *args = part.split()
        check(typ in ('.W', '.D', '.T') and all(a.isdigit() for a in args), 'hint syntax')
        hints.append((typ[1], tuple(map(int, args))))
    s = fields[8]
    check(not s or re.fullmatch(r'\(\d+,\d+,\d+\)(?:,\(\d+,\d+,\d+\))*', s), 'continuation syntax')
    moves = tuple(tuple(map(int, t)) for t in re.findall(r'\((\d+),(\d+),(\d+)\)', s))
    return key, Record(k, graph(k, red), graph(k, blue), i, j, tuple(hints), moves)


def indices(table):
    """Read the actual binary tree using the low-order bit at each branch."""
    parts = dict(re.findall(r'(?m)^def (s\d+|tab) : Tr := (.*)$', table))
    check(f'def M : Nat := {M}\n' in table, 'table size')
    leaves = {}

    def visit(name, r, h):
        tokens = iter(re.findall(r'\.n|\.l|s\d+|d\d+', parts[name]))

        def branch(residue, modulus):
            op = next(tokens)
            if op == '.n':
                branch(residue, modulus*2)
                branch(residue+modulus, modulus*2)
            elif op == '.l':
                leaf = next(tokens)
                # The complete depth-13 tree pads its final 137 slots with d8054.
                check(modulus == 8192 and leaf == 'd'+str(min(residue, M-1)), leaf)
                check(residue not in leaves, 'duplicate')
                leaves[residue] = leaf
            else:
                check(op.startswith('s') and name == 'tab', 'subtree')
                visit(op, residue, modulus)
        branch(r, h)
        check(next(tokens, None) is None, name)
    visit('tab', 0, 1)
    check(set(leaves) == set(range(8192)), 'leaf coverage')


def load(root, download=False):
    rows = {}
    for stem, digest in HASHES.items():
        p = root / (stem + '.lean')
        if not p.exists() and download:
            with urlopen(BASE + p.name, timeout=40) as f:
                raw = f.read(1_000_000)
            check(sha256(raw).hexdigest() == digest, p.name)
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(raw)
        raw = p.read_bytes()
        check(sha256(raw).hexdigest() == digest, p.name)
        if stem == 'Table':
            indices(raw.decode())
            continue
        for line in raw.decode().splitlines():
            if line.startswith('def d'):
                t, record = parse(line)
                check(t not in rows, 'duplicate record')
                rows[t] = record
    check(set(rows) == set(range(M)), 'missing record')
    return rows


def plus(g, a, b):
    r = list(g)
    r[a] = g[a] | {b}
    r[b] = g[b] | {a}
    return tuple(r)


def rich(red, a, b):
    return b in red[a] and len(red[a] & red[b]) >= 3


def counts(red, blue, a, b, tight):
    """Bounds for a potential book with spine ab, accounting for blocked pages."""
    if b in blue[a]:
        return True
    common = len(red[a] & red[b])
    if tight:
        if common == 0:
            return True
        if common >= 3:
            return False
        single = (red[a] ^ red[b]) - blue[a] - blue[b] - {a, b}
        base = int(b in red[a])
        return (common == 1 and (not base or len(single) < 3)) or (common == 2 and len(single)+base < 2)
    if common < 3:
        return True
    if common > 3:
        return False
    if b not in red[a]:
        return True
    if (red[a] ^ red[b]) - blue[a] - blue[b] - {a, b}:
        return False
    return all(not rich(red, x, y) for x, z in ((a, b), (b, a)) for y in red[x] if y != z)


def valid_hint(red, blue, kind, args, pending):
    check(all(0 <= x < len(red) for x in args), 'hint label')
    if kind == 'W':
        u, v, *args = args
        check(u != v and v not in red[u], 'winning edge')
        blue = plus(blue, u, v)
    a, b, *pages = args
    check(len(pages) == {'W': 4, 'D': 3, 'T': 2}[kind] and len(set(args)) == len(args), 'page labels')
    check(b in blue[a] and set(pages) <= blue[a] & blue[b], 'blue book')
    if kind == 'T':
        check(not pending and all(counts(red, blue, x, y, True)
                                  for x, y in combinations(range(len(red)), 2)), 'T initial test')


def answered(red, blue, u, v, kind, args):
    if kind == 'W':
        return {u, v} != set(args[:2])
    x = args[0]
    if kind == 'D':
        if any(rich(red, x, y) for y in red[x]):
            return False
    else:
        for y in range(len(red)):
            if x != y and y not in blue[x]:
                c = len(red[x] & red[y])
                if c >= 2 or (c == 1 and y in red[x]):
                    return False
    return all(counts(red, blue, a, b, kind == 'T')
               for a in (u, v) for b in range(len(red)) if a != b)


def continuation(table, item, red, blue):
    target, code, back = item
    if target not in table or table[target].k != len(red):
        return False
    v = range(len(red))
    perm = [(code >> (4*x)) % 16 for x in v]
    inverse = [(back >> (4*x)) % 16 for x in v]
    if sorted(perm) != list(v) or any(inverse[perm[x]] != x for x in v):
        return False
    row = table[target]
    return all({perm[y] for y in row.red[x]} == red[perm[x]]
               and {perm[y] for y in row.blue[x]} <= blue[perm[x]] for x in v)


def inspect(table, idx, row, stat, trace=None):
    k, i, j = row.k, row.i, row.j
    n = k + int(j == k)
    check(i < k and j <= k and i != j and j not in row.red[i] and n <= 14, 'illegal reply')
    check(all((r or b) and not r & b for r, b in zip(row.red, row.blue)), 'support or overlap')
    blank = (frozenset(),)
    red = row.red + blank*(n-k)
    blue = plus(row.blue + blank*(n-k), i, j)
    pairs = list(combinations(range(n), 2))
    check(all(counts(red, blue, u, v, False) for u, v in pairs), 'initial threat')
    pending = [(l, a) for a in range(n) for l in red[a] if rich(red, l, a)]
    for typ, args in row.hints:
        valid_hint(red, blue, typ, args, pending)

    def submit(case, r, b, u, v):
        stat[case] += 1
        after = plus(r, u, v)
        for typ, args in row.hints:
            if answered(after, b, u, v, typ, args):
                why = typ
                break
        else:
            for item in row.moves:
                if continuation(table, item, after, b):
                    why = item[0]
                    break
            else:
                raise ValueError(f'no reply d{idx}, case {case}, edge {u}{v}')
        if trace is not None:
            trace[u, v] = why

    for u, v in pairs:
        if v not in red[u] | blue[u]:
            submit(1, red, blue, u, v)
    for u in range(n):
        if any(a == u for _, a in pending):
            stat[0] += 1  # the paper handles this case by a separate fan argument
        else:
            submit(2, red + blank, blue + blank, u, n)
    submit(3, red + blank*2, blue + blank*2, n, n+1)
    for l, a in pending:
        r = plus(red + blank, a, n)
        b = plus(blue + blank, l, n)
        for u in range(n):
            if u not in (l, a):
                submit(4, r, b, u, n)
        submit(5, r + blank, b + blank, n, n+1)
        for ll, aa in pending:
            submit(6, plus(r + blank, aa, n+1), plus(b + blank, ll, n+1), n, n+1)


def controls(table):
    row = table[370]
    trace = {}
    inspect(table, 370, row, Counter(), trace)
    print('d370', ' '.join(f'{u}{v}→{result}' for (u, v), result in trace.items()))
    for change in [dict(i=0, j=1), dict(moves=()), dict(hints=()), dict(red=plus(row.red, 0, 3)),
                   dict(blue=graph(6, 0))]:
        try:
            inspect(table, 370, replace(row, **change), Counter())
        except ValueError:
            continue
        raise ValueError('accepted altered record ' + str(change))
    print('Rejected all five altered records.')


def audit(table):
    controls(table)
    stat = Counter()
    for idx, row in table.items():
        inspect(table, idx, row, stat)
    totals = tuple(stat[i] for i in range(1, 7))
    check(totals == CASES and stat[0] == 1134, 'move totals')
    check(max(r.k for r in table.values()) == 13, 'largest diagram')
    check(sum(len(r.moves) for r in table.values()) == 17496, 'continuations')
    print(f'{len(table):,} positions, {sum(totals):,} replies {totals}, {stat[0]:,} separate fan cases.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path, help='SR source directory or download cache')
    parser.add_argument('--download', action='store_true', help='fetch the five pinned files if missing')
    args = parser.parse_args()
    audit(load(args.directory, args.download))
