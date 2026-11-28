import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
COLUMNS = ['id','account_id','amount_cents','currency','status','event_date']

def load_transactions(conn, table, path):
    if table not in ('source', 'target'):
        raise ValueError('Unsupported table')
    conn.execute(f'CREATE TABLE {table} (id BIGINT, account_id BIGINT, amount_cents BIGINT, currency VARCHAR, status VARCHAR, event_date VARCHAR)')
    with path.open(newline='', encoding='utf-8') as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != COLUMNS:
            raise ValueError('Unexpected CSV schema')
        rows = []
        from datetime import date
        for row in reader:
            if None in row or any(v is None for v in row.values()):
                raise ValueError('Unexpected CSV row width')
            day = row['event_date'] or None
            if day and date.fromisoformat(day).isoformat() != day:
                raise ValueError('Expected ISO date')
            rows.append(tuple(int(row[k]) if row[k] else None for k in COLUMNS[:3]) + (row['currency'] or None, row['status'] or None, day))
    if rows:
        conn.executemany(f'INSERT INTO {table} VALUES (?,?,?,?,?,?)', rows)

def evaluate(conn, scenario='target', root=ROOT):
    if scenario not in ('target','invalid'):
        raise ValueError('Unknown scenario')
    load_transactions(conn, 'source', root/'datasets/source/transactions.csv')
    load_transactions(conn, 'target', root/f'datasets/{scenario}/transactions.csv')
    conn.execute('CREATE TABLE accounts (id BIGINT PRIMARY KEY)')
    with (root/'datasets/source/accounts.csv').open(newline='', encoding='utf-8') as stream:
        conn.executemany('INSERT INTO accounts VALUES (?)', [(int(r['id']),) for r in csv.DictReader(stream)])
    rules = json.loads((root/'configs/quality_rules.json').read_text())
    results = []
    for name, threshold in rules.items():
        value = conn.execute((root/f'sql/{name}.sql').read_text()).fetchone()[0]
        results.append({'rule':name,'observed':value,'threshold':threshold,'passed':value <= threshold})
    return results

def run(scenario='target', backend='duckdb'):
    if backend == 'duckdb':
        import duckdb
        conn = duckdb.connect(':memory:')
    elif backend == 'sqlite':
        import sqlite3
        conn = sqlite3.connect(':memory:')
    else:
        raise ValueError('Unknown backend')
    try:
        return evaluate(conn, scenario)
    finally:
        conn.close()
