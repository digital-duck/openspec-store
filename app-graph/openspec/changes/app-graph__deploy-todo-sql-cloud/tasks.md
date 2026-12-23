# Tasks

## 1. Backend configuration (blueprint first)

- [x] 1.1 Add `DATABASE_PATH`, `CORS_ORIGINS`, `APP_ENV` and the production secret check to the backend blueprint's config and server nodes, with contracts and tests for each scenario (defaults unchanged, volume path, allowed and refused origins, missing secret in production); verify `appgraph validate` passes
- [x] 1.2 Add the `/health` route node (no sign-in; 200 when the database is open, 5xx otherwise) with tests; verify `appgraph validate` passes
- [x] 1.3 `appgraph build` the backend into a redirect folder, then in place; verify the backend's tests pass and local start-up works with no new variables set

## 2. Container and deploy files

- [x] 2.1 Write `apps/todo-sql/deploy/Dockerfile` (non-root, port from environment, no secrets); verify `docker build` succeeds and a run with a volume keeps data across a container restart
- [ ] 2.2 Write `apps/todo-sql/deploy/fly.toml` (one machine, volume mount, health check, no autoscale) and the backup configuration (Litestream to object storage); verify with `fly config validate` and a dry restore into an empty folder

## 3. Deploy

- [ ] 3.1 Create the app, volume and secrets, deploy, and attach `api.<domain>` with HTTPS; verify `https://api.<domain>/health` returns 200 and `/docs` loads
- [ ] 3.2 Create the first admin on the deployed backend and move the existing data (copy of `todos.db` or the admin export and import); verify sign-in and the data is visible
- [ ] 3.3 Build the web frontend with `VITE_API_BASE_URL` set, host it at `app.<domain>`, and set `CORS_ORIGINS`; verify sign-in and a task round trip from the browser
- [ ] 3.4 Run the backup, delete a copy of the data in a scratch deployment or folder, and restore it; verify the restored server has the data and accounts

## 4. Mobile and docs

- [ ] 4.1 Point the mobile app at `https://api.<domain>` (`EXPO_PUBLIC_API_URL`) and run it on the phone; verify sign-in and tasks work over HTTPS
- [ ] 4.2 Write the runbook (`apps/todo-sql/deploy/README.md`: deploy, secrets, first admin, backup, restore, rollback, switch host) and update `docs/DEV/readme-todo-sql.md`; verify each documented command was run as written

## Workflow follow-up

- Archive the change after 4.1 passes. Offline mobile use and a release build are separate changes that follow.
