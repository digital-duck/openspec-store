# Proposal

## Why

`openspec-console` (the command and PyPI name of this project) is about to be published. Installed from PyPI it cannot start: the database schema is made only by `alembic upgrade head`, run from a clone of the repo, and `migrations/` and `alembic.ini` are outside the Python package, so a wheel does not contain them. `serve` does not create the tables either. The Streamlit pages sit behind an optional `ui` extra, and the package metadata has no readme, license or URLs.

## What Changes

- The migrations move into the package (`src/openspec_ui/migrations/`) and ship in the wheel. The root `alembic.ini` stays for development and points at the new place, so `alembic upgrade head` from a clone still works.
- A new command `openspec-console migrate` creates or updates the schema at `OPENSPEC_UI_DATABASE_URL`, using the packaged migrations.
- `openspec-console serve` checks the schema first and stops with a message naming `openspec-console migrate` when the database has no schema or an older one. It never migrates by itself.
- `streamlit` and `httpx` become ordinary dependencies, so `pip install openspec-console` runs the whole Console. The `ui` extra stays as an empty alias so `pip install 'openspec-console[ui]'` keeps working. `openspec-store` is a dependency from PyPI (`>=0.1.0`), replacing the GitHub direct reference.
- Package metadata: readme, license, authors, URLs and classifiers.
- README: the quick start uses `pip install openspec-console` and `openspec-console migrate`; the clone-based steps move to a development section.

**Not changed:** the Python package name `openspec_ui`, the database and settings paths, the schema itself (no new migration), the engine routes and the pages.

**Out of scope:** publishing to PyPI itself (a release step, not behaviour); automatic migration on start; a fixed upper bound on dependency versions.

**Checkpoints touched:** none are added, changed or removed.

## Capabilities

### New Capabilities
- `app-packaging`: how the Console is installed, how its database is created, and what a start checks.

### Modified Capabilities

None.

## Impact

- Code: `migrations/` moves to `src/openspec_ui/migrations/`, `alembic.ini`, `cli.py` (`migrate`, the start check), `db/session.py` (a schema check helper), `pyproject.toml`.
- Tests: the migration tests follow the new path; new cases for `migrate` on an empty, current and old database, the start check, and the packaged files (a built wheel holds the migrations).
- Docs: README (quick start, development), `docs/DEV/console-design.md` (the database section).
- No schema change.
