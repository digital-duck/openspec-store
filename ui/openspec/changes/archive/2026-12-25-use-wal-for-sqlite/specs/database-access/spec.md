# database-access Specification

## Purpose

How the Console opens its database and what several simultaneous users of one database can rely on: two browser tabs, or two Console instances that share one file.

## ADDED Requirements

### Requirement: A busy database is waited for
When the database is SQLite, every connection the Console opens SHALL wait up to 30 seconds for a lock held by another connection or process before it fails. A write that has to wait SHALL complete when the lock is released, and SHALL NOT fail with a locked-database error within that time.

#### Scenario: Second writer waits
- **WHEN** one connection holds a write lock and a second connection, in the same or another process, starts a write
- **THEN** the second write waits and completes after the first one commits, with no error

#### Scenario: Lock held too long
- **WHEN** a write lock is still held after 30 seconds
- **THEN** the waiting write fails with the database's locked error and the Console reports it as a failed request, not as a successful one

### Requirement: Readers are not held up by a writer
A SQLite database kept in a file SHALL be opened in write-ahead logging mode, so a read SHALL complete and see the last committed data while another connection is writing.

#### Scenario: Read during a write
- **WHEN** one connection is in the middle of a write transaction and another connection reads
- **THEN** the read returns at once with the data as of the last commit

#### Scenario: Existing database
- **WHEN** the Console starts on a database file that was created without this mode
- **THEN** the file is switched to the mode, its rows are unchanged, and a Console process of an older version that opens the file afterwards still works

### Requirement: Other databases are left alone
The settings above SHALL apply only to a SQLite database. A SQLite database held in memory, a SQLite file on a filesystem that cannot use write-ahead logging, and any other database SHALL start and work without an error from these settings.

#### Scenario: In-memory database
- **WHEN** the database URL is an in-memory SQLite database
- **THEN** the Console starts and works, and no write-ahead file is created

#### Scenario: Filesystem without the mode
- **WHEN** SQLite keeps its previous mode because the filesystem cannot use write-ahead logging
- **THEN** the Console starts and works, still with the 30-second wait

#### Scenario: Another database
- **WHEN** the database URL names a database other than SQLite
- **THEN** no SQLite-specific statement is sent to it

### Requirement: Two instances may share one database
Two Console instances MAY use the same database file at the same time, each with its own ports. Their data SHALL be one set of records: a conversation, the Chat Log and the decisions of a repo are the same in both.

#### Scenario: Two instances
- **WHEN** a conversation turn is recorded through one instance
- **THEN** the other instance shows it the next time it reads the log, and neither instance reports an error for the other's write
