# Validation evidence

## Initial reference execution

13 passed, 11 deselected (0.08 s) using SQLite reference tests; valid CLI exit 0 and invalid CLI exit 1. DuckDB was unavailable in the initial authoring environment.

## Docker validation (maintainer-provided console output)

- Linux, Python 3.11.18, pytest 9.2.0, pluggy 1.7.0.
- 24 passed in 3.56 seconds; no failures or skips reported.
- SQLite: 11 passed; DuckDB: 11 passed; schema and scenario rejection: 2 passed.
- JUnit generated at /app/reports/junit.xml. Host persistence and raw XML contents were not independently inspected.

## GitHub Actions (verified job metadata)

[Run 46094547276](https://github.com/tloreto85/data-quality-automation/actions/runs/46094547276), commit `ba5a0e99f4dddef9fce557b256bdc1fc6290d871`: Windows and Ubuntu jobs both succeeded, including dependency installation, pytest, valid CLI quality gate and artifact upload. Individual CI test counts were not inspected. The invalid CLI exit code was verified in the earlier SQLite reference run, not separately in this CI workflow.

