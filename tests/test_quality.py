import pytest
from data_quality.engine import run, load_transactions
import sqlite3

@pytest.fixture(params=['sqlite', pytest.param('duckdb', marks=pytest.mark.duckdb)])
def backend(request):
    return request.param

def test_valid(backend):
    results = run('target', backend)
    assert len(results) == 10
    assert all(r['passed'] for r in results)

@pytest.mark.parametrize('rule,expected', [('completeness',1),('uniqueness',1),('validity',1),('integrity',1),('freshness',1),('row_count',1),('missing_keys',2),('extra_keys',2),('field_mismatch',1),('aggregate',400)])
def test_invalid(backend, rule, expected):
    results = {r['rule']:r for r in run('invalid',backend)}
    assert results[rule]['observed'] == expected
    assert not results[rule]['passed']

def test_schema_rejected(tmp_path):
    path = tmp_path/'bad.csv'
    path.write_text('wrong,header\n1,2\n')
    with sqlite3.connect(':memory:') as conn, pytest.raises(ValueError, match='schema'):
        load_transactions(conn,'target',path)

def test_unknown_scenario():
    with pytest.raises(ValueError,match='scenario'):
        run('unknown','sqlite')
