# Tasks

## 1. Connection setup
- [x] 1.1 In `db/session.py`, make `make_engine` register a connection-open listener for SQLite only: `busy_timeout` of 30000 ms for every SQLite connection, and WAL for a file database. Keep the single place that creates engines. Allow `PRAGMA` in `db/session.py` only, in the guard of `tests/test_portability.py`. Verify: `pytest tests/test_database_access.py` and `tests/test_portability.py` pass, and the guard still fails for a `PRAGMA` in any other file.
- [x] 1.2 Tests in `tests/test_database_access.py`: the settings are applied to a file database; a second writer waits and completes while the first holds the lock (threads, a margin of seconds); a reader returns at once during a write and sees the last commit; an existing rollback-mode file is switched with rows kept; an in-memory URL starts with no `-wal` file; a non-SQLite URL gets no pragma (a fake dialect or a mocked engine). Verify: the new tests pass and fail when the listener is removed.
- [x] 1.3 Two processes on one file: start two engines in separate processes and write from both. Verify: a test with `multiprocessing` finishes with every row present and no locked error.

## 2. Docs and version
- [x] 2.1 Document two instances, the `-wal`/`-shm` files, the local-disk requirement and how to back up in the database section of `docs/DEV/console-design.md`; add a line to "Good to know" in `README.md`. Verify: read against the code.
- [x] 2.2 Set the version to 0.1.1 in `pyproject.toml` and `src/openspec_ui/__init__.py`. Verify: `tests/test_packaging.py` passes.

## 3. Check
- [x] 3.1 Run the whole suite in the background once. Verify: no new failures.
- [x] 3.2 Developer check on a real database: restart `serve`, open two tabs and a second instance on other ports against the same file, use both. Verify: the developer reports no lock errors; `PRAGMA journal_mode` on the database file answers `wal`.

## Workflow follow-up
- Archive the change with `openspec archive use-wal-for-sqlite --store ui -y` after 3.2.
- Build, tag `v0.1.1` and upload to PyPI only on the developer's go-ahead.
