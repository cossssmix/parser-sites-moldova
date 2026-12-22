# CODING STANDARDS

- Python 3.13+, type hints everywhere.
- Pydantic v2 models for data crossing boundaries.
- Async I/O; no blocking calls in async functions.
- Ruff for lint/format; mypy strict where feasible.
- Small functions, single responsibility.
- No secrets in code; use env vars.
- Docstrings for public modules/classes/functions.
- Tests in `tests/` mirroring `src/`.