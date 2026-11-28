# Architecture

CSV fixtures are loaded into isolated in-memory databases with explicit column types and parameterized inserts. SQL files return a single nonnegative violation count (aggregate differences are cents). JSON configuration maps rule names to maximum allowed values. The CLI writes per-rule results and returns nonzero on a failed gate. SQLite is a reference backend, not evidence of DuckDB compatibility. No network or persistent database is used.
