# Design

## Context

See proposal.md. Alembic is configured by `alembic.ini` (`script_location = migrations`) at the repo root, and `migrations/env.py` takes the database URL from `openspec_ui.config`. Tests and the README call `alembic upgrade head` from the repo folder. The Console's state lives in the database and the files of the repos; nothing here changes either.

## Goals / Non-Goals

**Goals:** a pip-installed Console that creates its own database with one command and does not start on a database it cannot use; development from a clone keeps working.

**Non-Goals:** automatic migration, a new migration, any change to the engine or the pages.

## Decisions

1. **Migrations live in the package.** `src/openspec_ui/migrations/` (`env.py`, `script.py.mako`, `versions/`) is included by setuptools as package data. Alternative, a second copy for the wheel, rejected: two copies drift. The root `alembic.ini` keeps `alembic upgrade head` working from a clone by pointing `script_location` at the new folder.
2. **`migrate` drives Alembic through its Python API**, with a `Config` built in code (script location from the package, URL from settings), not through an ini file, so it needs no file outside the package. `alembic.command.upgrade(cfg, "head")`.
3. **The start check compares the database's revision with the head.** `serve` reads `alembic_version` and the script directory's head; equal means go. A missing table or a different revision stops the start with one message. Alternative, creating tables with `create_all` on start, rejected: it would skip the migration history that `Run` and chat tables rely on, and hide an old schema.
4. **Never migrate on start.** A schema change is the developer's decision; the message says what to run. This also keeps a second engine from migrating under a running one.
5. **Dependencies.** `streamlit` and `httpx` move into `dependencies` (the Console is the product; the pages are not optional). The `ui` extra stays as `[]` so old install lines work. `openspec-store>=0.1.0` replaces the direct reference. No upper bounds: the project is v1 and single-user.
6. **State.** Nothing new is stored; the schema version is the existing `alembic_version` table.

## Risks / Trade-offs

- [A moved folder breaks a path that tests or docs use] -> A search for `migrations` and `alembic.ini` before the move; the tests that run Alembic follow the new location.
- [The wheel misses the migration files] -> A test builds the wheel and lists it, and the clean-environment install in the release step runs `migrate`.
- [`serve` now refuses an old database where it used to start] -> The message is one line with the command to run; the README upgrade note says so.

## Migration Plan

1. Move the folder, update `alembic.ini` and the tests, add `migrate` and the check.
2. Update `pyproject.toml` and the README.
3. Build, check the wheel, install it into an empty environment, run `migrate` and `serve`.

Rollback: revert; no data changes.
