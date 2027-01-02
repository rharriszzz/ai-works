"""How much canonical byte credit is shared between a proof and its library?

Use the contest scorer at 333b89e6c0503c0d084d0e0b09295d7d2e425558.
The normal score adds the proof first. This also adds the library first, using
a fresh Scorer on the same reachable declarations. This is a size calculation.
It does not check a proof in a kernel. See reports/night-2027-01-01.md.
"""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys

FILES = {
    'fltscore.py': '8b53b599d583aa0f404b909ddb3ee7daed21ec7f30beaedd35e45559535c8ce9',
    'cfg.py': 'b0d85e99dfab01fc516e0a152e175a8f07c62da343cc1221486a094d4316a96c',
    'config.json': '131124e4aa95493ec6d487a97f54e3ff2445208c66310d2c5a16b14c29366c81',
}


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def measure(scorer, cfg, table_path, export):
    limits = dict(scorer.DEFAULT_LIMITS, **cfg['limits']['scorer'])
    scorer.install_guards(cfg['limits']['score_seconds'] * 2, limits['max_memory_mb'])
    table, metadata, digest = scorer.read_table(table_path)
    require(digest == cfg['base_table']['sha256'], 'Wrong base table')
    ex = scorer.Export(limits, cfg['forbidden_constants'], cfg['export']['format']).load(export)
    require(ex.meta == metadata == scorer.expected_meta(cfg), 'Unexpected export version')
    report = scorer.judge(ex, table, cfg)
    require(not report['problems'], report['problems'])
    proof, total = report['result'], report['total']

    # Include the library declarations required by the theorem, excluding the
    # seven free primitives. The export can also contain unused recursors.
    billable = {c.name: c for c in ex.order if c.kind not in ('axiom', 'quot')}
    root, = (n for n in billable if ex.names[n] == cfg['theorem'])
    reverse = scorer.Scorer(ex)
    order = reverse.closure(root, billable)
    base = [c for c in order if ex.names[c.name] in table]
    rest = [c for c in order if ex.names[c.name] not in table]
    require(len(rest) == proof['closure'], 'Proof closure mismatch')
    reverse.add(base)
    library = reverse.fields(len(base))
    reverse.add(rest)
    require(reverse.fields(len(order)) == total, 'Reordering changed the total')
    shared = {key: proof[key] + library[key] - total[key] for key in proof}
    require(shared['closure'] == shared['declBytes'] == 0, 'Declarations overlap')
    require(all(x >= 0 for x in shared.values()), 'Negative overlap')
    items = sorted((ex.names[c.name], c.kind, c.hash.hex()) for c in base)
    encoded = json.dumps(items, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
    return {'export': ex.sha256, 'table': digest, 'librarySha256': sha256(encoded).hexdigest(),
            'proof': proof, 'library': library, 'shared': shared, 'total': total}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('judge', type=Path, help='Trusted checkout of the contest judge directory')
    ap.add_argument('table', type=Path, help='Uncompressed base.table from base-v1')
    ap.add_argument('export', type=Path, help='Uncompressed export.ndjson from a main record')
    args = ap.parse_args()
    directory = args.judge.resolve()
    for name, expected in FILES.items():
        require(sha256((directory / name).read_bytes()).hexdigest() == expected, name)
    sys.path.insert(0, str(directory))
    import fltscore
    cfg = fltscore.load_config(directory / 'config.json', 'main')
    print(json.dumps(measure(fltscore, cfg, args.table, args.export), indent=2))


if __name__ == '__main__':
    main()
