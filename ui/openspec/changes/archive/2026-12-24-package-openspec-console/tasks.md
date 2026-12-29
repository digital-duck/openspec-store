# Tasks

## 1. Migrations in the package
- [x] 1.1 Move `migrations/` to `src/openspec_ui/migrations/`, point `alembic.ini` at it, include it as package data. Verify: the tests that run Alembic pass, and a built wheel lists `openspec_ui/migrations/env.py` and every file under `versions/`.

## 2. Commands
- [x] 2.1 Add `openspec-console migrate` (Alembic Python API, URL from settings, creates the folder). Verify: tests for a new, an old and a current database, rows kept, and a second run changing nothing.
- [x] 2.2 Make `serve` check the schema revision and stop naming `openspec-console migrate` when it is missing or old; never migrate. Verify: tests for no schema, an older schema and a current one.

## 3. Metadata and docs
- [x] 3.1 Update `pyproject.toml`: `streamlit` and `httpx` as dependencies, `ui` extra kept empty, `openspec-store>=0.1.0` from the index, readme, license, authors, URLs, classifiers. Verify: a test reads the metadata; `python -m build` and `twine check` pass.
- [x] 3.2 README: quick start with `pip install openspec-console` and `openspec-console migrate`, a development section for clones; the database section of `docs/DEV/console-design.md`. Verify: read against the code.

## 4. Check
- [x] 4.1 Run the whole suite, build the wheel, install it into an empty environment and run `migrate` then `serve`. Verify: all pass and the engine answers.
