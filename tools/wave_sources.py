#!/usr/bin/env python3
"""Recreate the local Lean module layout for the January 1 wave check.

Reads two source trees and prepares files only. See the report for pinned commits.
Adapt only GLₙ. Keep all nine wave files unchanged, including Defs. Build the
original challenge separately, using just Mathlib and the same Defs.
"""
from argparse import ArgumentParser
from graphlib import TopologicalSorter
from hashlib import sha256
from pathlib import Path
import re

FOLDER = 'GaussianModel/Foundations/'
RENAME = {
    'Categories/LimitCategory/FormalCokernelMaps': ('proj', 'freeIso', "freeIso'"),
    'Cube/Centre/LatticeBuilding': ('tendsto_aux',),
    'Ideles/Metric': ('gauge', 'gauge_le'),
    'Ideles/Volume': ('exists_haar',),
    'Limit/DirectLimitDegrees': ('exists_height', 'exists_volume', 'At.closed'),
    'Limit/DirectLimitSites': ('exists_move',),
    'Sheaves/MonoidAction': ('assoc',),
    'Ultralimits/Subquotient': ('proj', 'up', 'up_top', 'up_map', 'up_comap', 'up_induce'),
    'Ultralimits/SubquotientRank': ('drop',),
}
IMPORT = re.compile(r'^import ([\w.]+)$', re.M)
NAME = re.compile(r'^theorem (wave_\w+) (.*?) :=', re.M | re.S)


def require(value, message):
    if not value:
        raise ValueError(message)


def binders(s):
    """Keep default-argument tactics available when using public imports."""
    begin = s.index("variable (h : IsLat Y X) (k : IsLat Y' X') (a : Sheaf.Apart")
    end = s.index('\nend\n', begin)
    group, body = s[begin:end].split('include h k a b c d\n')
    args = group.removeprefix('variable ').strip().replace('\n  ', ' ')
    short = args.split(' (a : ')[0] + ' (b : ' + args.split(' (b : ')[1]
    body = body.replace('\nomit a\n', '\n')
    body, count = re.subn(r'^theorem (lat_\w+|IsLat\.\w+) :',
                          lambda m: 'theorem ' + m[1] + ' ' +
                          (args if m[1].startswith('lat_') else short) + ' :',
                          body, flags=re.M)
    require(count == 7, 'Unexpected section in Pairs')
    return s[:begin] + body + s[end:]


def adapt(path, source):
    if not path.startswith(FOLDER):
        return source
    imports = list(IMPORT.finditer(source))
    end = imports[-1].end()
    front = IMPORT.sub(r'public import \1', source[:end])
    s = 'module\n' + front + '\n@[expose] public section' + source[end:]
    name = path.removeprefix(FOLDER).removesuffix('.lean')
    for helper in RENAME.get(name, ()):
        s, n = re.subn(r'^private ((?:theorem|def) ' + re.escape(helper) + ' )',
                       r'\1', s, flags=re.M)
        require(n == 1, name + ' ' + helper)
    if name == 'Places/Lattice/Pairs':
        s = binders(s)
    if name == 'RiemannRoch/Resolutions':
        old = 'rk_le_res (i := 0) (Rep.bot.has'
        require(s.count(old) == 1, name)
        s = s.replace(old, 'rk_le_res (a := fun n => (Nat.card ι : ℝ) * (1 + stageTolerance n))'
                          ' (i := 0) (Rep.bot.has')
    return s


def check_file(waves):
    source = (waves / 'ZetaWaves.lean').read_text()
    challenge = (waves / 'ZetaWaves/Challenge.lean').read_text()
    def headers(text):
        return [(name, ' '.join(typ.split())) for name, typ in NAME.findall(text)]
    declarations = headers(challenge)
    require(len(declarations) == 6 and declarations == headers(source), 'Different wave targets')
    root = 'GaussianFoundations.Main.riemann'
    require('theorem ' + root + ' : RiemannHypothesis := sorry' in challenge, 'Wrong RH target')
    s = 'import ZetaWaves\nopen Filter Topology\nexample : RiemannHypothesis := ' + root
    s += '\n#print axioms ' + root + '\nnamespace ZetaWaves\n'
    inputs = ('hp hk', 'hx hq', 'hp hk hc', 'hx hq c', 'hp hk hs', 'hp hk hs')
    for (name, typ), args in zip(declarations, inputs):
        s += f'example {typ} := {name} {args}\n#print axioms {name}\n'
    return s + 'end ZetaWaves\n'


def collect(gln, waves):
    graph, sources = {}, {}
    todo = ['ZetaWaves']
    while todo:
        module = todo.pop()
        if module in graph:
            continue
        path = module.replace('.', '/') + '.lean'
        require(path.startswith((FOLDER, 'ZetaWaves')) and '..' not in path, path)
        root = gln if path.startswith(FOLDER) else waves
        source = (root / path).read_text()
        deps = [x for x in IMPORT.findall(source) if not x.startswith('Mathlib')]
        graph[module] = deps
        todo.extend(deps)
        sources[path] = source
    require(len(graph)==658 and sum(p.startswith(FOLDER) for p in sources)==649, 'Wrong file count')
    order = [k.replace('.', '/') + '.lean' for k in TopologicalSorter(graph).static_order()]
    return sources, order


def digest(sources):
    h = sha256()
    for name in sorted(sources):
        h.update(name.encode() + b'\0' + sha256(sources[name].encode()).digest())
    return h.hexdigest()


def main():
    cli = ArgumentParser(description=__doc__)
    cli.add_argument('gln', type=Path)
    cli.add_argument('waves', type=Path)
    cli.add_argument('--output', type=Path, help='new directory for the module build')
    args = cli.parse_args()
    sources, order = collect(args.gln, args.waves)
    changed = {p: adapt(p, s) for p, s in sources.items()}
    check = check_file(args.waves)
    print('Original', digest(sources))
    print('Local   ', digest(changed))
    print('Checks  ', sha256(check.encode()).hexdigest())
    print(len(order), 'source files,', sum(map(len, RENAME.values())), 'helpers made public')
    if args.output:
        args.output.mkdir()
        for name, text in changed.items():
            dest = args.output / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(text)
        (args.output / 'Check.lean').write_text(check)
        (args.output / 'order.txt').write_text('\n'.join(order) + '\n')


if __name__ == '__main__':
    main()
