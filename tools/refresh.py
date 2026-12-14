"""Append a dated public engagement snapshot for explicit IDs. No media or comments."""
import argparse
from datetime import datetime, timezone
import json
import os
import subprocess
import tempfile
import time

from catalog import DATA, load


def snapshot(executable, row):
    fields = ['id', 'view_count', 'like_count', 'comment_count']
    template = '\t'.join('%(' + key + ')s' for key in fields)
    result = subprocess.run(
        [executable, '--ignore-config', '--skip-download', '--no-playlist',
         '--print', template, row['url']], capture_output=True, text=True, timeout=60)
    if result.returncode:
        raise RuntimeError('Public metadata unavailable. Stop and check access for ' + row['youtube_id'])
    key, *counts = result.stdout.strip().split('\t')
    if key != row['youtube_id'] or len(counts) != 3:
        raise ValueError('Unexpected metadata result for ' + row['youtube_id'])
    values = [None if val == 'NA' else int(val) for val in counts]
    if any(v is not None and v < 0 for v in values) or all(v is None for v in values):
        raise ValueError('Unusable counts for ' + key)
    return dict(as_of_utc=datetime.now(timezone.utc).date().isoformat(),
                views=values[0], likes=values[1], comments=values[2])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('ids', nargs='+')
    parser.add_argument('--yt-dlp', default='yt-dlp')
    args = parser.parse_args()
    records, _ = load()
    for key in args.ids:
        if key not in records:
            parser.error('Unknown video ID ' + key)
    path = DATA / 'works.json'
    initial = path.read_bytes()
    changed = False
    for key in dict.fromkeys(args.ids):
        row = records[key]
        today = datetime.now(timezone.utc).date().isoformat()
        if row['engagement'][-1]['as_of_utc'] >= today:
            print(key, 'already covered')
            continue
        if changed:
            time.sleep(3)
        row['engagement'].append(snapshot(args.yt_dlp, row))
        changed = True
    if changed:
        if path.read_bytes() != initial:
            raise RuntimeError('Catalogue changed during refresh. No file written.')
        with tempfile.NamedTemporaryFile('w', dir=DATA, encoding='utf-8', delete=False) as f:
            json.dump(list(records.values()), f, ensure_ascii=False, indent=2)
            f.write('\n')
        os.replace(f.name, path)
        print('Updated. Run catalog.py check and render.')


if __name__ == '__main__':
    main()
