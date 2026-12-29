# Proposal

## Why

The Console keeps all its state in one SQLite file. Two browser tabs, or two Console instances on different ports, are two or more writers on that file. The engine opens it with SQLite's defaults: a 5-second lock wait and the rollback journal. A write that waits longer fails with `database is locked`, and a reader can be held up while a writer commits. A developer who works in several tabs or runs a second instance should not lose a chat event or see an error because another request was writing at the same moment.

## What Changes

- Every connection the Console opens to a SQLite database waits up to 30 seconds for a lock before failing.
- A SQLite database kept in a file is switched to write-ahead logging (WAL), so readers are not held up by a writer. The mode is stored in the file, so older and newer Console processes can share the same file.
- Other databases, and a SQLite database held in memory, are left alone. The repository layer and the migrations are unchanged.
- A new capability `database-access` records how the Console opens its database and how it behaves with several writers.
- Docs: the database section of `docs/DEV/console-design.md` and the README "Good to know" list say that two instances may share one database, what the extra `-wal` and `-shm` files are, and that the database folder must be on a local disk.
- The package version becomes 0.1.1 once the change is verified; publishing is a separate step.

**Not changed:** the schema (no migration), the repository layer, the engine routes, the pages, the database path and the settings file. Conversations stay keyed by repo id, so two instances on the same repo share one conversation.

**Out of scope:** isolating two instances from each other (separate databases, or conversations keyed by instance); an async SQLite driver; a server database; retrying a failed write in the application; changing the migration engines.

**Developer decision points:** none added, changed or removed. No question to the developer is involved.

## Capabilities

### New Capabilities
- `database-access`: how the Console opens its database and what several simultaneous users of one database can rely on.

### Modified Capabilities

None.

## Impact

- Code: `src/openspec_ui/db/session.py` (connection setup). Tests: a new `tests/test_database_access.py`.
- Files: a SQLite database in WAL mode has `<name>-wal` and `<name>-shm` beside it while it is open. Copying or backing up the database needs those files too, or a stopped Console.
- Requirement: the database folder must be on a local disk. WAL does not work on network filesystems; on one, SQLite keeps its old mode and the Console still works with the longer wait.
- Docs: `docs/DEV/console-design.md`, `README.md`.
