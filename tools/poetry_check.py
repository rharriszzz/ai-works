"""Recompute Beyond Meter table 3 from published ratings, without retaining data."""
import csv
from io import StringIO
from statistics import correlation, mean
from urllib.request import urlopen

REV = '68cdefc2e8f826ec15573db707bf90e7fa25e04b'
BASE = f'https://raw.githubusercontent.com/MelikaNobakhtian/persian-poetry-llm/{REV}/data/'
DIMENSIONS = ('overall', 'novelty', 'emotion', 'cohesion', 'naturalness', 'music')


def ratings(path):
    with urlopen(BASE + path + '.csv', timeout=20) as response:
        rows = list(csv.DictReader(StringIO(response.read().decode('utf-8-sig'))))
    scores = {(row['example_id'], row['global_idx']):
              {k: float(row[k]) for k in DIMENSIONS} for row in rows}
    if len(rows) != 32 or len(scores) != len(rows):
        raise ValueError(f'Expected 32 distinct rated poems in {path}')
    return scores


def main():
    humans = [ratings(f'human_ratings/annotator_{i}') for i in range(1, 5)]
    runs = [ratings(f'llm_judge/judge_run_{i}') for i in range(1, 4)]
    keys = sorted(humans[0])
    if any(sorted(table) != keys for table in humans + runs):
        raise ValueError('Raters did not evaluate the same poems')
    print('Dimension      Pearson r   leave-one-poem-out range')
    for dim in DIMENSIONS:
        x, y = ([mean(person[k][dim] for person in group) for k in keys]
                for group in (humans, runs))
        sensitivity = [correlation(x[:i]+x[i+1:], y[:i]+y[i+1:]) for i in range(len(keys))]
        print(f'{dim:14} {correlation(x, y):.3f}       {min(sensitivity):.3f} to {max(sensitivity):.3f}')


if __name__ == '__main__':
    main()
