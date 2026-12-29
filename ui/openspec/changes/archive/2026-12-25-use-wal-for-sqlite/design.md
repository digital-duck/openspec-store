# Design

## Context

See proposal.md. `db/session.py` is the only place that creates the Console's engine (a test keeps it so), with `create_engine(url)` and no options. The migration code makes its own engines for DDL. State: the database holds the chat log, turn costs and history; git and the `openspec/` files stay canonical and are not touched by this change.

## Goals / Non-Goals

**Goals:** several tabs or instances can share one SQLite file without lock errors in normal use; readers do not wait for writers.

**Non-Goals:** isolating instances, a different driver, application-level retries, any change to the repository layer or the schema.

## Decisions

1. **Settings live in the engine's connection setup, not in the repository.** `make_engine` registers a connection-open listener that runs only when the engine's dialect is SQLite. The repository and the models stay free of engine-specific statements, as the project rule requires; the SQLite-only part is one small function at the boundary that already knows the URL. Alternative, per-query pragmas in the repository, rejected: it would put engine-specific code in the layer that must stay portable. The portability guard test (`tests/test_portability.py`) forbids `PRAGMA` in the source; it gets one narrow exception for `db/session.py`, the file that already holds the engine, so the rule keeps holding everywhere else.
2. **30-second wait set with `PRAGMA busy_timeout=30000`** on each new connection. The driver's own `timeout` argument gives the same wait but covers only the driver's locking; the pragma covers every wait inside SQLite, and the two do not conflict. Alternative, retry loops in the repository, rejected: SQLite already waits efficiently.
3. **WAL set with `PRAGMA journal_mode=WAL`** on each new connection, only for a file database. The mode is stored in the file, so after the first connection it is a no-op; repeating it costs one statement and covers a file that was replaced or copied. The returned mode is read, not required: if SQLite answers anything other than `wal` (an in-memory database, a filesystem without shared memory), the Console carries on in that mode and logs nothing fatal. Alternative, failing on a different answer, rejected: it would stop the Console where it worked before.
4. **Existing databases switch on their own.** The switch needs no other connection to hold a lock; an idle pooled connection of another process does not. A spike confirmed that a connection with an idle peer switches, the peer keeps working, and a connection opened the old way sees `wal`. So an older Console process can run beside a newer one.
5. **Migrations are not changed.** WAL persists in the file, so the first Console connection after a migration sets it. `serve` never migrates, so a migration does not run under a live engine.
6. **State.** Nothing new is stored. Two files appear beside the database while it is open (`-wal`, `-shm`). They are SQLite's own and are documented, not managed.

## Risks / Trade-offs

- [Extra files beside the database] → documented in the README and design doc; a clean close removes them.
- [Copying only the main file loses recent writes] → documented: stop the Console, or copy all three files.
- [A network or synced folder cannot use the mode] → SQLite keeps its old mode, the Console works, and the docs say the database belongs on a local disk.
- [A writer can still wait the full 30 seconds if another holds the lock that long] → the request fails with the locked error, which the spec requires to be visible, not hidden.
- [Two instances share conversations by repo id] → documented; isolation is out of scope.
