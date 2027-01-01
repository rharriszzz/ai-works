"""Recalculate the CeMagGen shortlist, Table 6 and energy-cut sensitivity.

Pass the root of LaiWei36/CeMagGen at the revision below, or one folder
containing the three named CSV files. These are DFT results, not measurements.
"""
from argparse import ArgumentParser
import csv
from decimal import Decimal as D
from hashlib import sha256
from io import StringIO
import json
from pathlib import Path

REVISION = '0736a894597692236f8e900e1232c0301eb240d0'
TABLES = {
    '05_dft_set/results/compare_shortlist_dft_2026-10-29.csv':
        '7473079dfc69e6c124981957b4c256204073236b8b6b02775824668349124cca',
    '06_analysis/results/ranking_2026-10-21.csv':
        '3f4a56ca24701b0c3bc58e23b570b6c7d145059ec05b0039c3070c32b0f58dd3',
    '05_dft_set/results/dft_fullopt_results_2026-11-02.csv':
        'c85754306a61de94c8f090ae8d1834bc49a1db45345a9640f3928b75513cd141',
}
# Asterisks in Table 6 of arXiv:2612.48995v1.
SERIES = {'Ce2FeCo16', 'Ce2Fe2Co15', 'Ce2Fe3Co14', 'Ce2Fe5Co12', 'Ce2Fe14Co3'}


def table(root, path):
    src = root/path
    if not src.exists():
        src = root/Path(path).name
    data = src.read_bytes()
    if sha256(data).hexdigest() != TABLES[path]:
        raise ValueError('Check revision for '+path)
    return list(csv.DictReader(StringIO(data.decode())))


def read(root):
    outputs, ranked, relaxed = [table(root, path) for path in TABLES]
    assert (len(outputs), len(ranked), len(relaxed)) == (374, 441, 16)
    largest = {r['formula']:r['support_rep'] for r in ranked}
    full = {r['rep_file']:r for r in relaxed}
    short = sorted((r for r in outputs if r['in_shortlist']=='True'), key=lambda r:int(r['rank']))
    assert [int(r['rank']) for r in short] == list(range(1,372))
    by_formula = {}
    top = []
    for r in short:
        formula = r['formula']
        representative = r['material_id'] == largest[formula]
        if formula not in by_formula or representative:
            by_formula[formula] = r
        if representative and r['novel']=='True' and int(r['support']) >= 100:
            top.append(r)
    def moment(r):
        return D(r['mag_abs_per_atom'])
    threshold = moment(by_formula['CeFe2'])
    assert len(by_formula) == 179 and len(top) == 36
    assert sum(moment(r)>=threshold for r in short)==335
    assert sum(moment(r)>=threshold for r in by_formula.values())==161
    assert sum(moment(r)>=D('1.02') for r in short)==309
    assert all(moment(r)>=D('1.02') for r in short[:100])
    result = []
    for r in sorted(top, key=lambda r:D(r['dft_dE_labelhull'])):
        energy = 1000*D(r['dft_dE_labelhull'])
        f = r['formula']
        checked = full.get(r['rep_file'])
        candidate = energy <= 40 and moment(r) >= threshold
        assert candidate == (checked is not None)
        if checked:
            assert checked['formula']==f and D(checked['dft_full_dE'])<=D('0.04')
            assert abs(D(checked['dft_full_mag_muB_per_atom']))>=threshold
        result.append(dict(name=f, rank=int(r['rank']), support=int(r['support']),
                           e=float(energy), m=float(moment(r)), series=f in SERIES,
                           relaxed=float(1000*D(checked['dft_full_dE'])) if checked else None))
    assert {p['name'] for p in result if p['series']} == SERIES
    return {'threshold':float(threshold), 'points':result}


def passing(data, energy, moment):
    return [p['name'] for p in data['points'] if p['e']<=energy and p['m']>=moment]


if __name__ == '__main__':
    p = ArgumentParser(description=__doc__)
    p.add_argument('root',type=Path)
    p.add_argument('--json',action='store_true')
    args = p.parse_args()
    data = read(args.root)
    if args.json:
        print(json.dumps(data, separators=(',',':')))
    else:
        print('Reference moment',data['threshold'])
        for e in (10,20,30,40,50,60):
            print(e, *(len(passing(data,e,t)) for t in [data['threshold'],1.02,1.5]))
        print(*passing(data,40,data['threshold']))
