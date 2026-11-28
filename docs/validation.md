# Validation evidence

Local reference execution: `python -m pytest -m 'not duckdb' -q --junitxml=reports/reference-junit.xml` — 13 passed, 11 deselected (0.08 s). SQLite reference CLI: valid scenario exit 0; invalid scenario exit 1. Evidence is included in reports/ in the distribution ZIP, but ignored by Git. DuckDB could not be installed because package network access was unavailable. Full DuckDB suite, Docker build and remote CI are unverified. Run the full suite before publishing.
