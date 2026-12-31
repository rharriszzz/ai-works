"""Offline index, study guide, and private listening notes. Python 3.10+."""
import argparse
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
NOTES = DATA / 'reactions.jsonl'
CATEGORIES = {'mathematics': 'Mathematics', 'science': 'Science',
              'physics': 'Physics', 'condensed-matter': 'Condensed matter',
              'electronics': 'Electronics', 'semiconductors': 'Semiconductors',
              'ai-research': 'AI research and releases', 'ai-society': 'AI and society',
              'ai-music': 'AI for music', 'arts': 'Creative works about AI'}


def categories(w):
    # The original arts records predate the multi-subject digest.
    return w.get('categories', ['arts'])


def require(ok, message):
    if not ok:
        raise ValueError(message)


def load():
    rows = json.loads((DATA / 'works.json').read_text())
    by_id = {}
    for w in rows:
        key = w['youtube_id']
        require(re.fullmatch(r'[A-Za-z0-9_-]{11}', key) and key not in by_id, key)
        require(w['url'] == 'https://www.youtube.com/watch?v=' + key, key)
        require(w['feedback_key'] == key and w['url'] in w['sources'], key)
        require(w['duration_seconds'] > 0 and w['themes'] and w['analyzed'], key)
        require(w['tier'] in {'study','lead','reference'}, key)
        tags = categories(w)
        require(isinstance(tags, list) and tags and set(tags) <= CATEGORIES.keys(), key)
        datetime.fromisoformat(w['published_utc'])
        require(w['engagement'], key)
        dates = [m['as_of_utc'] for m in w['engagement']]
        require(dates == sorted(dates), key)
        for m in w['engagement']:
            datetime.fromisoformat(m['as_of_utc'])
            for k in ('likes', 'views', 'comments'):
                require(m[k] is None or (type(m[k]) is int and m[k] >= 0), key)
        require(all(urlsplit(s).scheme == 'https' and urlsplit(s).hostname for s in w['sources']), key)
        if w['tier'] != 'lead':
            require(w['analysis'] and w['analysis']['audience'], key)
        by_id[key] = w
    for name, author in [('poems', 'poet'), ('drama', 'creator')]:
        urls = set()
        for item in json.loads((DATA / (name + '.json')).read_text()):
            url = item['url']
            require(url not in urls and urlsplit(url).scheme == 'https' and urlsplit(url).hostname, url)
            urls.add(url)
            datetime.fromisoformat(item['published'])
            for field in ['title', author, 'publication', 'themes', 'ai_participation', 'evidence', 'why_read']:
                require(item[field], f'{url} missing {field}')
            if name == 'poems':
                require(item['scansion'], url)
    trails = json.loads((DATA / 'trails.json').read_text())['session_2']
    added = trails['added_video_ids']
    require(len(set(added)) == len(added) and set(added) <= by_id.keys(), 'Bad session 2 IDs')
    require(set(trails['handoff_crosswalk'].values()) <= set(added), 'Unknown handoff addition')
    notes = []
    if NOTES.exists():
        for line in NOTES.read_text().splitlines():
            if line.strip():
                note = json.loads(line)
                require(note['youtube_id'] in by_id and note['comment'].strip(), 'Invalid reaction')
                datetime.fromisoformat(note['recorded_utc'])
                notes.append(note)
    return by_id, notes


def label(w):
    m, s = divmod(w['duration_seconds'], 60)
    runtime = f"{m // 60}:{m % 60:02d}:{s:02d}" if m >= 60 else f"{m}:{s:02d}"
    return f"[{w['short_title']}]({w['url']}) · [{w['creator']}]({w['channel_url']}) · {runtime}"


def generate(rows):
    studies = ['# Sixteen closer looks', '[Start with the three references](research.md) · [Full catalogue](catalog.md)',
               'These are session 1 readings with spoilers. [Session 2](session-2-2026-12-14.md) adds listening and comparison evidence. I inspected 12 preview frames for each work. Sound observations here come from source notes and phrasing on the page. I heard excerpts only for the three references. Links marked “reply” include top-level comments.']
    index = ['# Video catalogue', '[Current research digest](../HANDOFF.md) · [Session 3](session-3-2026-12-14.md) · [Viewing guide](viewing-2026-12-14.md) · [Session 2](session-2-2026-12-14.md) · [Session 1](research.md) · [Closer looks](studies.md) · [Evidence and method](../METHOD.md)',
             'Each title opens the upload. Dates are UTC. Views, likes and comments are snapshots and can be rounded. A dash means unavailable. The order groups viewing ideas and carries no rating.']
    sections = [(key, title) for key, title in CATEGORIES.items() if key != 'arts']
    sections.extend([('reference','References'), ('study','Closer looks'), ('lead','Other leads')])
    for group, heading in sections:
        items = [w for w in rows if (w['tier'] if categories(w)[0] == 'arts'
                                     else categories(w)[0]) == group]
        if not items:
            continue
        index.extend(['## ' + heading, '| Video and channel | Date | Views | Likes | Comments | As of | Why try it |\n|---|---|---:|---:|---:|---|---|'])
        for w in items:
            ident = w['youtube_id']
            m = w['engagement'][-1]
            nums = [f'{m[k]:,}' if m[k] is not None else '—' for k in ('views','likes','comments')]
            message = (w.get('warning') or '').strip()
            if message and message[-1] not in '.!?':
                message += '.'
            warning = f'**{message}** ' if message else ''
            cols = [label(w), w['published_utc'], *nums, m['as_of_utc'], warning+w['synopsis']+' '+w['why_watch']]
            index[-1] += '\n| ' + ' | '.join(c.replace('|','&#124;') for c in cols) + ' |'
            if group != 'study':
                continue
            a = w['analysis']
            links = []
            for i, url in enumerate(w['sources'][1:], 1):
                title = 'reply' if '&lc=' in url else urlsplit(url).hostname.removeprefix('www.')
                links.append(f'[{title} {i}]({url})')
            studies.extend([f'## {label(w)}', warning+w['synopsis'], '**Why watch**  '+w['why_watch'],
                            '**Idea and emotional stakes**  '+a['idea_and_emotion'],
                            '**Writing and structure**  '+a['writing_and_narrative'],
                            '**Image and timing**  '+a['visual_storytelling_and_integration'],
                            '**Music or performance**  '+a['composition_and_performance'],
                            '**Production**  '+w['ai_participation'],
                            '**Reception**  '+a['audience'],
                            '*Evidence includes '+', '.join(w['analyzed'])+'.* '+' · '.join(links)])
    for name, content in [('studies', studies), ('catalog', index)]:
        (ROOT / 'reports' / (name+'.md')).write_text('\n\n'.join(content).rstrip()+'\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    cli = parser.add_subparsers(dest='action', required=True)
    for cmd in ['check', 'render', 'notes']:
        cli.add_parser(cmd)
    cli.add_parser('find').add_argument('term')
    react = cli.add_parser('react')
    react.add_argument('id_or_title')
    react.add_argument('comment', nargs='+')
    args = parser.parse_args()
    records, notes = load()
    if args.action == 'render':
        generate(records.values())
    elif args.action == 'find':
        for key, w in records.items():
            if args.term.casefold() in ' '.join([key,w['creator'],w['title'],w['short_title'],*categories(w),*w['themes']]).casefold():
                print(key, w['short_title'], '—', w['creator'])
    elif args.action == 'react':
        q = args.id_or_title
        hits = [key for key,w in records.items() if key == q or q.casefold() in (w['title'].casefold(),w['short_title'].casefold())]
        if len(hits) != 1:
            parser.error('Use find for the exact short title or video ID.')
        comment = ' '.join(args.comment).strip()
        if not comment:
            parser.error('Please include a comment.')
        entry = dict(youtube_id=hits[0],recorded_utc=datetime.now(timezone.utc).isoformat(),comment=comment)
        with NOTES.open('a',encoding='utf-8') as f:
            f.write(json.dumps(entry,ensure_ascii=False)+'\n')
        print('Saved locally for', records[hits[0]]['short_title'])
    elif args.action == 'notes':
        for note in notes:
            print(note['recorded_utc'][:10], records[note['youtube_id']]['short_title'], '—',note['comment'])
    else:
        print(len(records),'unique videos,',len(notes),'personal notes')


if __name__ == '__main__':
    main()
