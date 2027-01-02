"""Audit the two published summaries in OtherMindset/aklt-sector-certificates
at 741ca22c6bd9f9ca4f340f617ac2b673602434a2, su2-split/lean-blocks/.
This checks the records of the tests, without rebuilding any Lean modules.
"""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def audit(summary, constants):
    require(not summary['problems'] and not constants['problems'], 'Reported problems')
    blocks, rows, sectors = summary['blocks'], constants['rows'], summary['sectors']
    names = {r['block']: r for r in rows}
    require(len(names) == len(rows) == len(blocks) == constants['blocks'] == 266, 'Block count')
    require({r['block'] for r in blocks} == names.keys(), 'Missing or repeated blocks')
    require(len(sectors) == constants['sectors'] == 22, 'Sector count')
    require({r['sector'] for r in blocks} == sectors.keys(), 'Sector names')
    require(Counter(r['kind'] for r in rows) == {'pair': 33, 'triple': 233}, 'Block types')
    require(sum(r['k'] == 0 for r in rows) == constants['k0_blocks_rho_from_sector'] == 44, 'Nullity')
    for b in blocks:
        r = names[b['block']]
        require(r['ok'] and 0 <= b['k'] <= b['n'] and (r['n'],r['k']) == (b['n'],b['k']), b['block'])
    for name, row in sectors.items():
        parts = [b for b in blocks if b['sector'] == name]
        require(len(parts) == len({r['J'] for r in parts}) == row['blocks'], name)
        # This is the weight-zero component. Each spin copy contributes once.
        for k in ['n', 'k']:
            require(row[k] == row['sum_'+k] == sum(r[k] for r in parts), (name,k))
        require(row['all_blocks_checked'], name)
    require(sum(b['modules'] for b in blocks) == summary['modules'] == 39910, 'Module count')
    require(round(sum(b['build_s'] for b in blocks)/3600, 2) == summary['build_hours'], 'Time')
    return (max(r['n'] for r in sectors.values()), max(b['n'] for b in blocks),
            sum(b['n'] for b in blocks), sum(b['k'] for b in blocks))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    folder = parser.parse_args().folder
    inputs = []
    for filename, checksum in [
        ('VERIFY.json', '944f9c45d2e99462494f4e9e2f58e03dbbc4167b8678f36499f42b00f2793f6d'),
        ('CONSTANTS.json', '573c9aa57ce6f9cd7001fb984afa408986a40be72b16cc1ff26f252ef18ecd9e'),
    ]:
        data = (folder / filename).read_bytes()
        require(sha256(data).hexdigest() == checksum, filename)
        inputs.append(json.loads(data))
    print(audit(*inputs))
