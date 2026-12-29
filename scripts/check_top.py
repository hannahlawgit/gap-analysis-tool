"""Offline membership check. Does not verify queries, DOIs, or article contents."""
import argparse
import csv
import json
import re
import sys
import unicodedata
from pathlib import Path

REFERENCES = Path(__file__).resolve().parents[1] / 'data' / 'catalog'
TABLES = ('A-zh', 'A-foreign', 'B-zh', 'B-foreign')
FIELDS = ('candidate_id', 'table', 'page', 'row', 'grade', 'journal',
          'catalog_id', 'article_title', 'article_source', 'journal_source')


def title_key(value):
    # Preserve significant symbols (+, &, digits, etc.) and word boundaries.
    return re.sub(r'\s+', ' ', unicodedata.normalize('NFKC', value).casefold()
                  .translate(str.maketrans('–—‘’“”', '--\'\'""'))).strip()


def id_key(value):
    return re.sub(r'[\s\-–—]', '', unicodedata.normalize('NFKC', value).upper())


def load_rows(table, catalog_dir=REFERENCES):
    with (catalog_dir / f'{table}.tsv').open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream, delimiter='\t'))


def check(records, tables=TABLES, catalog_dir=REFERENCES):
    rows = {table: load_rows(table, catalog_dir) for table in tables}
    if not isinstance(records, list):
        raise ValueError('expected a JSON array of hit records')
    results = []
    for number, record in enumerate(records, 1):
        result = {'record': number, 'candidate_id': None, 'ok': False}
        results.append(result)
        if not isinstance(record, dict) or any(not isinstance(record.get(k), str) or
                                                not record[k].strip() for k in FIELDS):
            result['reason'] = 'required fields must be non-empty strings'
            continue
        result['candidate_id'] = record['candidate_id']
        table = record['table']
        if table not in rows:
            result['reason'] = 'table outside the selected scope'
            continue
        matches = [row for row in rows[table]
                   if (row['page'], row['row']) == (record['page'], record['row'])]
        if len(matches) != 1:
            result['reason'] = 'unknown or ambiguous catalog coordinate'
            continue
        row, = matches
        if row['kind'] != 'journal':
            result['reason'] = 'family rules are not supported by this checker'
        elif row['grade'] != record['grade']:
            result['reason'] = 'catalog grade mismatch'
        elif title_key(row['title']) != title_key(record['journal']):
            result['reason'] = 'journal title mismatch'
        elif id_key(row['catalog_id']) != id_key(record['catalog_id']):
            result['reason'] = 'catalog ID mismatch'
        else:
            result.update(ok=True, reason='catalog row matches; verify external evidence separately')
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('hits', type=Path)
    parser.add_argument('--table', choices=TABLES, action='append', help='repeat to select tables')
    parser.add_argument('--catalog-dir', type=Path, default=REFERENCES)
    args = parser.parse_args()
    try:
        results = check(json.loads(args.hits.read_text(encoding='utf-8-sig')), args.table or TABLES, args.catalog_dir)
    except (OSError, ValueError) as exc:
        parser.exit(2, f'{exc}\n')
    print(json.dumps({'record_count': len(results), 'results': results}, ensure_ascii=True, indent=2))
    return int(not all(record['ok'] for record in results))


if __name__ == '__main__':
    sys.exit(main())
