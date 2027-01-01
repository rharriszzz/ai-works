"""Check the January 1 snapshot. --evidence DIR reads the actual logs and manifests.
--download DIR fills a cache from MIT and pinned GitHub sources (no proof downloads).
This inspects records. It does not run any proof checker.
"""
from collections import Counter
from hashlib import sha256
import argparse
import json
from pathlib import Path
import re
import time
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / 'calendar/checks/index.html'
MARK = '<script type="application/json" id="records">\n'
REV = 'a2bbc6fd79ca59f967fa6599169d1e688ca75185'
MIT = 'https://math.mit.edu/~drew/'
BASES = {'atc': MIT + 'arithmetic-tensor-curve/', 'bridges': MIT + 'gln/bridges/',
         'pin': f'https://raw.githubusercontent.com/openai/math/{REV}/lean/ComparatorChallenges/'}
CURVE = ('HeckeRiemannHypothesis', 'UnramifiedFontaineMazur', 'GeneralizedRamanujan',
         'GrandRiemannHypothesis', 'StrongArtin', 'LanglandsFunctoriality',
         'GlobalLanglandsGroup', 'WeightMonodromy', 'GaloisReciprocity', 'HasseWeil', 'BlochKato')
BRIDGES = ('BridgesPCurvature', 'BridgesLanglands', 'BridgesFurther')
GROUPS = [
    ('atc', 'check-a', 'build-a', 'pin', CURVE),
    ('bridges', 'check-bridges', 'build-bridges/export2-31dec', 'bridges/record/challenge-24-statements', BRIDGES[:2]),
    ('bridges', 'check-bridges2', 'build-bridges/export3-31dec', 'bridges/record/challenge-28-statements', BRIDGES[2:]),
]
STEPS = ('challenge-export', 'comparator', 'con-leche-compare', 'con-ron-compare',
         'lean-paranoid', 'nanoda', 'con-leche-v4.37', 'con-ron-v4.37')
AXIOMS = {'propext', 'Classical.choice', 'Quot.sound'}
LINE = re.compile(r'(?m)^(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ) ([\w.-]+) exit=(\d+)$')


def check(ok, label):
    if not ok:
        raise ValueError(label)


class Evidence:
    """Only follow relative names in the three known archives."""
    def __init__(self, directory, download):
        self.directory = directory
        self.download = download
        self.hashes = {}

    def read(self, key):
        origin, path = key.split('/', 1)
        check(re.fullmatch(r'[\w./-]+', path) and all(p not in ('', '.', '..') for p in path.split('/')), key)
        dest = self.directory / key
        if self.download and not dest.exists():
            time.sleep(.15)
            req = Request(BASES[origin] + path, headers={'User-Agent': 'AI-Works verification reader'})
            with urlopen(req, timeout=45) as response:
                data = response.read(8 * 1024 * 1024)
            check(0 < len(data) < 8 * 1024 * 1024, key)
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(data)
        data = dest.read_bytes()
        self.hashes[key] = sha256(data).hexdigest()
        return data.decode('utf8')


def manifest(text):
    pairs = [line.split() for line in text.splitlines() if line.strip()]
    result = {name: h for h, name in pairs}
    check(len(result) == len(pairs) and all(re.fullmatch('[0-9a-f]{64}', h)
                                          for h in result.values()), 'SHA256 manifest')
    return result


def compare(log, names):
    found = re.findall(r'(?m)^con-(?:leche|ron): theorem (\S+) justified by the solution$', log)
    check(sorted(found) == sorted(names) and len(set(found)) == len(names), 'theorem names')
    hits = re.findall(r'accepted (\d+) declarations, (\d+) axioms justified by the solution .*?'
                      r'\((\d+) declarations accepted\) \(--verified\)', log)
    check(len(hits) == 1 and int(hits[0][1]) == len(names), 'comparison summary')
    return [int(hits[0][0]), int(hits[0][2])]


def read_runs(archive, path):
    results = {}
    for t, job, code in LINE.findall(archive.read(path + '/timeline.txt')):
        check(job not in results, 'duplicate ' + job)
        log = archive.read(f'{path}/{job}/log')
        check(log.rstrip().endswith(f'{t} {job} exit={code}'), 'timeline disagrees with ' + job)
        if code == '2':
            why = 'arena: expr constructor at capacity' if job.endswith(('compare', 'v4.37')) else 'in-process model'
            check('declined: ' + why in log, job)
        results[job] = (int(code), t, log)
    return results


def score(name, jobs, names):
    """Choose the published columns, including the two allocator changes and nine retries."""
    runs = {k[len(name)+1:]: v for k, v in jobs.items() if k.startswith(name + '-')}
    selected = list(STEPS)
    large = name in BRIDGES[1:]
    if large:
        selected[1] = 'comparator-collect'
    for i in (4, 5):
        if selected[i] + '-2' in runs:
            check(runs[selected[i]][0] == 143, name + ' retry')
            selected[i] += '-2'
    for task in selected:
        want = 2 if large and task.startswith('con-ron') else 0
        check(runs[task][0] == want, name + ' ' + task)
    counts = compare(runs['con-leche-compare'][2], names)
    if not large:
        check(compare(runs['con-ron-compare'][2], names) == counts, name + ' counts')
    return dict(id=name, names=names, declarations=counts, steps=selected,
                codes=[runs[s][0] for s in selected],
                extra={k: v[0] for k, v in sorted(runs.items()) if k not in selected},
                end=max(runs[s][1] for s in selected))


def without_comments(source):
    # These files have non-nested documentation blocks. Refuse ambiguous delimiters.
    blocks = re.findall(r'/-(.*?)-/', source, flags=re.S)
    check(all('/-' not in b for b in blocks), 'nested block')
    return re.sub(r'/-.*?-/', '', source, flags=re.S)


def audit(archive):
    rows, changed = [], []
    for origin, record, build, files, targets in GROUPS:
        path = f'{origin}/record/{record}'
        jobs = read_runs(archive, path)
        check(all(k.partition('-')[0] in targets for k in jobs), 'unknown job')
        inputs = manifest(archive.read(path + '/challenge-files.sha256'))
        for f, h in inputs.items():
            key = files + '/' + f
            source = archive.read(key)
            check(archive.hashes[key] == h, key)
            if origin == 'bridges' and f.endswith('.lean'):
                current = archive.read('bridges/lean/' + f)
                if source != current:
                    check(without_comments(source) == without_comments(current), 'substantive change ' + f)
                    changed.append(key)
        challenge = manifest(archive.read(path + '/challenge-exports.sha256'))
        solution = manifest(archive.read(f'{origin}/record/{build}/exports.sha256'))
        for name in targets:
            check(all(name + suffix in inputs for suffix in ('.lean', '.json')), name)
            config = json.loads(archive.read(f'{files}/{name}.json'))
            check(set(config['permitted_axioms']) == AXIOMS, name + ' axioms')
            check(config['challenge_module'].split('.')[-1] == name, name + ' module')
            row = score(name, jobs, config['theorem_names'])
            row['digests'] = [challenge[name + '-challenge.ndjson'], solution[name + '-solution.ndjson']]
            rows.append(row)
    hashes = ''.join(f'{k} {v}\n' for k, v in sorted(archive.hashes.items()))
    return dict(files=len(archive.hashes), fingerprint=sha256(hashes.encode()).hexdigest(),
                commentChanges=changed, rows=rows)


def validate(snapshot):
    rows = snapshot['rows']
    check([r['id'] for r in rows] == list(CURVE + BRIDGES), 'order')
    check([len(r['names']) for r in rows] == [1]*11 + [2, 22, 28], 'statements')
    for r in rows:
        check([s.removesuffix('-2').removesuffix('-collect') for s in r['steps']] == list(STEPS), r['id'])
        check(len(r['digests']) == 2 and all(re.fullmatch('[a-f0-9]{64}', h) for h in r['digests']), r['id'])
        expected = [0, 0, 0, 2, 0, 0, 0, 2] if r['id'] in BRIDGES[1:] else [0]*8
        check(r['codes'] == expected, 'exit ' + r['id'])
    extra = Counter(v for r in rows[:11] for v in r['extra'].values())
    check(extra == {143: 20, 2: 22}, 'early attempts')
    check(sum(s.endswith('-2') for r in rows for s in r['steps']) == 9, 'retries')
    check(len(snapshot['commentChanges']) == 10, 'comment changes')
    check(max(r['end'] for r in rows[:11]) == '2027-01-01T06:26:04Z', 'last result')
    print('Curve: 11 × 8 = 88 passes, 42 other attempts. GLn: 2 + 22 + 28 statements, 8/8, 6/8, 6/8.')


def snapshot():
    return json.loads(PAGE.read_text(encoding='utf8').split(MARK)[1].split('</script>')[0])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    choice = parser.add_mutually_exclusive_group()
    choice.add_argument('--download', type=Path)
    choice.add_argument('--evidence', type=Path)
    args = parser.parse_args()
    recorded = snapshot()
    validate(recorded)
    if args.download or args.evidence:
        actual = audit(Evidence(args.download or args.evidence, bool(args.download)))
        check(actual == recorded, 'source records differ from January 1 snapshot')
        print('Matched all 161 logs, timelines, manifests and source records.', actual['files'], 'files.')
