"""Summarize manually reviewed AI answers. No network requests."""
import csv
import sys
from collections import Counter

def summarize(rows):
    counts = Counter()
    for i, row in enumerate(rows, 2):
        for key in ('mentioned', 'domain_cited'):
            if row.get(key) not in ('0', '1'):
                raise ValueError(f'Row {i}: {key} must be 0 or 1')
            counts[key] += int(row[key])
        counts['answers'] += 1
    n = counts['answers']
    if not n:
        raise ValueError('No answers to evaluate')
    return {k: (counts[k], n, counts[k] / n) for k in ('mentioned', 'domain_cited')}

if __name__ == '__main__':
    with open(sys.argv[1], encoding='utf-8-sig', newline='') as f:
        for k, (hits, n, rate) in summarize(csv.DictReader(f)).items():
            print(f'{k}: {hits}/{n} ({rate:.1%})')
