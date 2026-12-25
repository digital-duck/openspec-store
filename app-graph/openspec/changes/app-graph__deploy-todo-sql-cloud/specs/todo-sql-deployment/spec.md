# Spec Delta

## Purpose

Defines how the todo-sql backend is configured, checked, run and backed up when it is deployed to the cloud, without
changing how it behaves on a developer machine.

## ADDED Requirements

### Requirement: Configurable database location
The backend SHALL read the path of its SQLite database from the `DATABASE_PATH` environment variable and SHALL use
`todos.db` in the working directory when it is not set.

#### Scenario: Default
- **WHEN** the server starts without `DATABASE_PATH`
- **THEN** it opens and migrates `todos.db` in its working directory, as before

#### Scenario: Volume path
- **WHEN** `DATABASE_PATH` names a file on a mounted volume
- **THEN** the server opens, migrates and writes that file, and data survives a restart of the container

### Requirement: Configurable browser origins
The backend SHALL allow cross-origin browser requests from the origins listed in `CORS_ORIGINS` (comma separated) and
SHALL allow the local development origin when it is not set.

#### Scenario: Deployed web app
- **GIVEN** `CORS_ORIGINS` is `https://todo.example.com`
- **WHEN** the web app on that origin calls the API
- **THEN** the browser's preflight succeeds

#### Scenario: Other origin
- **WHEN** a page on an origin not in the list calls the API
- **THEN** the response carries no permission for that origin

### Requirement: Strong secret in a deployed server
When `APP_ENV` is `production`, the backend SHALL refuse to start unless `APP_SECRET_KEY` is set to at least 32 bytes.

#### Scenario: Missing secret
- **GIVEN** `APP_ENV=production` and no `APP_SECRET_KEY`
- **WHEN** the server starts
- **THEN** it exits with an error that names the variable, and serves nothing

#### Scenario: Development unchanged
- **GIVEN** `APP_ENV` is not `production` and no secret is set
- **WHEN** the server starts
- **THEN** it uses a random key and logs a warning, as before

### Requirement: Health check
The backend SHALL answer `GET /health` without a token with status 200 once its database is open and migrated, and
SHALL NOT reveal data or configuration in the answer.

#### Scenario: Healthy
- **WHEN** a client calls `GET /health` on a running server
- **THEN** it receives 200 and a small body that says the server is up

#### Scenario: Database unavailable
- **GIVEN** the database cannot be opened
- **WHEN** a client calls `GET /health`
- **THEN** it receives a 5xx status, so the host does not route traffic to it

### Requirement: Container runs the backend
The deployment SHALL provide a container image that starts the backend on a configurable port as a non-root user,
with the database on a mounted volume and with no secret baked into the image.

#### Scenario: Start with a volume
- **WHEN** the image runs with a volume at the database path and `APP_SECRET_KEY` and `CORS_ORIGINS` set
- **THEN** the backend serves requests and keeps its data on the volume

#### Scenario: Only one instance
- **WHEN** the deployment is configured
- **THEN** it runs exactly one instance, because the database is a single SQLite file

### Requirement: Backup and restore
The deployment SHALL back up the database on a schedule to storage outside the volume, and the restore from that
backup SHALL be documented and tested.

#### Scenario: Scheduled backup
- **WHEN** the schedule fires
- **THEN** a consistent copy of the database is stored off the volume with its date

#### Scenario: Restore
- **GIVEN** the volume is lost or empty
- **WHEN** the runbook's restore steps are followed with the latest backup
- **THEN** the server starts with that data and users can sign in with their accounts
