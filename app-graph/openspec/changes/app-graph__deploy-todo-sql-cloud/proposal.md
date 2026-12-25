# Proposal

## Why

todo-sql runs only on a developer machine: the backend allows one hardcoded browser origin, keeps its database in a
file whose path is fixed, and has no container, health check or backup routine. The mobile app's release builds need
an `https://` server, and offline use is waiting for a deployed backend. Deploying to the cloud unblocks both.
The hosting choice is Fly.io (or Railway) with one machine and a persistent volume; the other options considered
(small VM, serverless containers, managed Postgres) are recorded in `docs/DEV/todo-sql-cloud-options.md` so a later
move is a known path.

## What Changes

- The backend reads its database path and its allowed browser origins from environment variables, defaulting to
  today's values so local use does not change.
- A deployed backend (marked by an environment variable) refuses to start without a strong `APP_SECRET_KEY`.
- A `/health` route answers without sign-in, for the host's health check.
- A container image runs the backend, with the database on a mounted volume, as a non-root user.
- Deploy files and a runbook: Fly.io config, volume, secrets, domain and HTTPS, first admin, scheduled backup and a
  tested restore.
- The web frontend is built against the deployed API address and hosted as static files.
- The mobile app is pointed at the same `https://` address for release builds.

## Capabilities

### New Capabilities
- `app-graph/todo-sql-deployment`: how the backend is configured, health-checked, run in a container and backed up
  when deployed.

### Modified Capabilities

## Impact

- Code: `apps/todo-sql/blueprint/backend/` (config, server and health nodes; the backend is regenerated with
  `appgraph build`), a new `apps/todo-sql/deploy/` folder (Dockerfile, `fly.toml`, runbook, backup script), and a build
  setting for the web frontend's API address.
- Docs: `docs/DEV/todo-sql-cloud-options.md` (all options and how to switch), `docs/DEV/readme-todo-sql.md`.
- Costs and accounts: a Fly.io account, a domain (the user has one), a static host for the web app, object storage
  for backups. Prices change; check them when signing up.
- Data: no schema change. Existing data moves by copying `todos.db` or by the admin export and import.
