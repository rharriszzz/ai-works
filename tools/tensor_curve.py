"""Check the 31 December 2026 OpenAI mathematics release and the reader's index.

The offline check needs only Python. For independent extraction, use --repo
with openai/math at PIN and --previous with the previous CONTENTS.md.
The source check requires pdfinfo. It never builds or runs upstream Lean.
"""

import argparse
import json
import os
from pathlib import Path
import re
import subprocess

PIN = 'a2bbc6fd79ca59f967fa6599169d1e688ca75185'
PREVIOUS = '0364b3e06d1c3b91010358658966a9ae79491f15'
CURVE = 'preprints/The-arithmetic-tensor-curve-December-30-2026'
PAGE = Path(__file__).resolve().parents[1] / 'calendar/tensor-curve/index.html'
MARK = '<script id="papers" type="application/json">\n'
EXTRA = {
    'preprints/The-chromatic-number-of-the-Euclidean-plane-is-seven-December-9-2026/paper.pdf',
    'preprints/Finite-tests-for-Euclidean-distance-colorings-December-9-2026/paper.pdf',
}


def check(ok, why):
    if not ok:
        raise ValueError(why)


def page_count(path):
    info = subprocess.check_output(['pdfinfo', str(path)],
                                   env={**os.environ, 'LC_ALL': 'C'}, text=True, errors='replace')
    return int(re.search(r'^Pages:\s+(\d+)', info, re.M)[1])


def index(repo):
    base = repo / CURVE
    guide = (base / 'guide/README.md').read_text(encoding='utf8')
    check(page_count(base / 'guide/guide.pdf') == 36, 'Guide length')
    papers = []
    for line in guide.splitlines():
        if not line.startswith('| ['):
            continue
        _, code, paper, count, _, _ = line.split('|')
        label = re.fullmatch(r' \[([IVX]+(?:\.[ABCD])?)\]\(\.\./\1/README.md\) ', code)[1]
        title = re.fullmatch(r' \[(.*?)\]\(\.\./' + re.escape(label) + r'/paper.pdf\) ', paper)[1]
        actual = page_count(base / label / 'paper.pdf')
        check(int(count.replace(',', '')) == actual, label)
        papers.append([label, re.sub(r'</?i>', '', title), actual])
    return papers


def embedded(html):
    return json.loads(html.split(MARK)[1].split('</script>')[0])


def check_papers(papers):
    labels = {row[0] for row in papers}
    check(len(papers) == len(labels) == 39, 'Paper count')
    check(len([t for t in labels if '.' in t]) == 10, 'Companions')
    check(sum(p[2] for p in papers) == 19125, 'Page count')
    check(all(n > 0 and title for _, title, n in papers), 'Bad row')


def release(repo, previous):
    def paths(text):
        return set(re.findall(r'\((preprints/[^)]+/paper\.pdf)\)', text))

    history = (repo / 'history.md').read_text(encoding='utf8')
    new = paths(history.split('## December 31, 2026')[1].split('## December 25, 2026')[0])
    check(len(new) == 55, 'Release notes')
    if previous:
        before = paths(previous.read_text(encoding='utf8'))
        after = paths((repo / 'CONTENTS.md').read_text(encoding='utf8'))
        check(after - before == new | EXTRA and not before - after, 'Catalogue difference')
        print('57 new paper paths in the map, including two additions to family 158.')
    print('Page counts excluding the guide')
    total = 0
    for family, prefix in [(388, 'Robust-blowup-'), (389, 'The-arithmetic-tensor-curve-'),
                           (390, 'Vacuum-gravitational-collapse-'), (391, '')]:
        group = {p for p in new if p.startswith('preprints/' + prefix)}
        new -= group
        pages = sum(page_count(repo / p) for p in group)
        print(f'{family}  {len(group):2} papers  {pages:6,} pages')
        total += pages
    check(total == 25241, 'December 31 page count')


def signature(text, identifier):
    # This extracts the visible theorem header. It does not unfold definitions,
    # elaborate Lean syntax or compare the meanings of imported names.
    pattern = r'\btheorem\s+' + re.escape(identifier) + r'\b([\s\S]+?)\s*:= by\b'
    parts = re.findall(pattern, text)
    check(len(parts) == 1, identifier)
    return ' '.join(parts[0].split())


def headers(repo):
    lean = repo / 'lean'
    docs = (lean / 'docs/389.md').read_text(encoding='utf8')
    manifest = (lean / 'formalization.yaml').read_text(encoding='utf8')
    links = re.findall(r'\.\./(ComparatorChallenges/\w+)\.lean#L(\d+)-L(\d+)', docs)
    check(len({p for p, _, _ in links}) == len(links) == 11, 'Comparator links')
    targets = []
    for path, start, end in links:
        config = json.loads((lean / (path + '.json')).read_bytes())
        check(config['challenge_module'] == path.replace('/', '.'), path)
        check(set(config['permitted_axioms']) == {'propext', 'Classical.choice', 'Quot.sound'}, path)
        full, = config['theorem_names']
        name = full.split('.')[-1]
        implementation = config['solution_module'].replace('.', '/') + '.lean'
        challenge = (lean / (path + '.lean')).read_text(encoding='utf8')
        solution = (lean / implementation).read_text(encoding='utf8')
        linked = challenge.splitlines()[int(start)-1:int(end)]
        check(any('theorem ' + name in line for line in linked), path + ' anchor')
        check('declaration: ' + full + '\n' in manifest, path + ' manifest')
        check(signature(challenge, name) == signature(solution, name), path + ' signature')
        targets.append(name)
    return targets


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path)
    parser.add_argument('--previous', type=Path)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    html = PAGE.read_text(encoding='utf8')
    if args.repo:
        release(args.repo, args.previous)
        targets = headers(args.repo)
        print(f'{len(targets)} matching theorem headers. No proofs replayed.')
        papers = index(args.repo)
    elif args.write or args.previous:
        parser.error('Supply --repo too')
    else:
        papers = embedded(html)
    check_papers(papers)
    if args.write:
        before, tail = html.split(MARK)
        rows = ',\n'.join(json.dumps(row, ensure_ascii=False) for row in papers)
        blob = '[\n' + rows.replace('<', r'\u003c') + '\n]\n'
        html = before + MARK + blob + '</script>' + tail.split('</script>', 1)[1]
        PAGE.write_text(html, encoding='utf8')
    check(embedded(html) == papers, 'Index differs from the guide')
    print('29 numbered papers and 10 lettered companions, 19,125 pages.')


if __name__ == '__main__':
    main()
