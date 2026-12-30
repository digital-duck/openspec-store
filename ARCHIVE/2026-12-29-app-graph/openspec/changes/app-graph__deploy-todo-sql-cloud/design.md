# Design

## Context

todo-sql's backend is FastAPI with raw `sqlite3`, numbered SQL migrations run at start (`PRAGMA user_version`), FTS5 search
and many triggers (activity history, search index). Its database is one file, `todos.db`, opened relative to the working
directory; CORS allows only `http://localhost:5173`; `APP_SECRET_KEY` already comes from the environment. The web
frontend takes its API address at build time (`VITE_API_BASE_URL`). The mobile app takes `EXPO_PUBLIC_API_URL` and a
release build refuses plain HTTP. See proposal.md for why now. All hosting options and how to switch between them are
in `docs/DEV/todo-sql-cloud-options.md`.

## Goals / Non-Goals

**Goals:**
- A deployed backend on a managed host with HTTPS, a persistent volume and a tested backup, using the user's domain.
- Local use unchanged: every new setting has today's value as its default.
- The deploy files stay portable (a Dockerfile and environment variables), so moving host is mostly configuration.

**Non-Goals:**
- Moving to Postgres, running more than one instance, autoscaling, or a CDN for the API.
- Offline mobile use, a release build of the mobile app, CI/CD pipelines (later, once this is running).
- Multi-tenant hosting or per-user databases.

## Decisions

- **Host: Fly.io (Railway is the drop-in alternative): one machine, one volume, one region.** It gives HTTPS and
  domain handling, a volume for SQLite and almost no operating-system upkeep. Alternative A (a small VM with Docker and
  Caddy) is cheaper and fully portable but means patching a server; it stays the planned fallback and uses the same image.
  C (Cloud Run, App Runner, Container Apps) is rejected: ephemeral disks do not fit a SQLite file. D (managed
  Postgres) is deferred: the app has FTS5 and about 40 triggers, so it needs a database-layer port, not configuration.
- **Settings by environment variable, defaults unchanged**: `DATABASE_PATH`, `CORS_ORIGINS`, `APP_ENV`,
  `APP_SECRET_KEY`. They are added to the backend blueprint (`config`/`server` nodes) and the backend is regenerated
  with `appgraph build`, as the project rules require; the container files are deployment files authored in
  `apps/todo-sql/deploy/`.
- **Fail closed in production**: `APP_ENV=production` makes a missing or short secret a start-up error, because a random
  key would sign everyone out on every restart and hide a misconfiguration.
- **`/health` is separate from auth and cheap**: it opens the database and returns a fixed body. Alternative: a TCP
  check only, rejected because it cannot see a database that failed to open.
- **One instance, enforced in configuration** (`min = max = 1`, no autoscale): two instances would write the same
  file from different machines.
- **Backup: Litestream replication to S3-compatible storage (Cloudflare R2 or Backblaze B2), plus the admin JSON
  export as the version-independent copy.** Alternative: a nightly `sqlite3 .backup` copy by a scheduled job, simpler
  but with up to a day of loss. The restore is tested once before the deployment counts as done.
- **Web frontend: static hosting** (Cloudflare Pages or Netlify), built with `VITE_API_BASE_URL` set to the API's
  address, and the API's `CORS_ORIGINS` set to the web app's address.
- **Domain: `api.<domain>` for the backend, `app.<domain>` for the web app** (names are a default; the user's domain
  is a runbook parameter).

## Risks / Trade-offs

- [One volume is a single point of failure] -> Litestream replication and a tested restore; accept a short outage.
- [Brief downtime on each deploy, since there is one instance] -> acceptable for this use; the host's rolling deploy is
  disabled for a volume-backed machine.
- [Prices and free tiers change] -> verify at sign-up; the options doc names the fallback (A) with the same image.
- [A secret in the wrong place] -> secrets only through the host's secret store; the image and the repo hold none.
- [Hosting lock-in] -> Dockerfile plus environment variables only; no host-specific code in the app.
- [SQLite limits if usage grows] -> the options doc lists the Postgres port as the next step and the JSON
  export/import as the data bridge.

## Findings from the build (2026-12-13)

- Backend: 270 of 270 tests (13 new in `test_deploy_config.py`, run in subprocesses so environment variables are read at import). The generator rewrote every backend node, migrations included, and the regenerated `transfer_crud.py` broke two import conversions. Migrations must never change and a regression is not acceptable, so only the three nodes whose contracts changed (`database.py`, `security.py`, `main.py`) were copied in; the rest stays as released. Lesson: a contract change to a low-tier node (`db_connection`) invalidates the cache of everything above it; copy in by node, not wholesale, and diff before copying.
- Image: built and run locally. `/health` 200, data survives a container restart on a volume, the server runs as uid 10001 (not root), refuses to start without `APP_SECRET_KEY` in production, and no secret is in the image history. Without `LITESTREAM_REPLICA_URL` it says it runs without a backup.
- Not yet verified (needs accounts or tools not installed): `fly config validate`, the Litestream restore (task 2.2), and everything in sections 3 and 4.
