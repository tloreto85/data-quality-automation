# Data Quality Automation

[![CI](https://github.com/tloreto85/data-quality-automation/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/tloreto85/data-quality-automation/actions/workflows/ci.yml) ![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-blue) ![DuckDB](https://img.shields.io/badge/Database-DuckDB-yellow) ![License MIT](https://img.shields.io/badge/License-MIT-green)

Python and SQL quality gates for synthetic financial transactions. DuckDB is the primary engine; SQLite is an explicitly selected portable SQL reference backend. No cloud credentials or real financial data are needed.

## Quick start

Python 3.11+ from the repository root:

```bash
python -m pip install -e '.[test]'
python -m pytest -v --junitxml=reports/junit.xml
python -m data_quality --output reports/quality.json
python -m data_quality --scenario invalid --output reports/invalid.json
```

The last command intentionally exits 1 because the invalid dataset violates quality gates. Monetary amounts use integer cents, not floating point. The freshness window is fixed to the fixture date for repeatability.

## Architecture

```mermaid
flowchart TD
 A[Source and target CSV] --> B[Schema-aware loader]
 B --> C[DuckDB or explicit SQLite reference]
 C --> D[SQL quality rules]
 D --> E[JSON report and exit gate]
 D --> F[Pytest assertions and JUnit]
```

## Coverage

Ten SQL rules cover completeness, uniqueness, allowed values, account references, fixture-relative freshness, row counts, missing/extra keys, field-level reconciliation and aggregate reconciliation. Invalid fixtures exercise every rule. Schema and scenario rejection are tested separately.

## Docker

```bash
docker build -t data-quality .
docker run --rm data-quality
```

Windows CMD: `docker run --rm -v "%cd%\reports:/app/reports" data-quality`.

## CI

Windows and Ubuntu runners install DuckDB and execute the full suite. Reports are uploaded separately. Both Windows and Ubuntu jobs passed in [the verified CI run](https://github.com/tloreto85/data-quality-automation/actions/runs/46094547276).

## Validation status

See [local validation](docs/validation.md). The maintainer reported 24/24 passing tests in Docker (3.56 s), including both database engines. Windows and Linux CI jobs were verified. See the validation evidence for scope and limitations.

## Roadmap

BigQuery/GoogleSQL adapter, actual ETL transformation pipelines, per-currency aggregation, larger fixtures and historical metrics. The current MVP compares prebuilt source/target snapshots; it does not claim cloud or ETL execution.

[Architecture](docs/architecture.md) · [Test strategy](docs/test-strategy.md) · [Contributing](CONTRIBUTING.md) · [MIT license](LICENSE)
