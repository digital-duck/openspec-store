# Proposal

## Why

The owner develops from two locations and wants one Console, with one history, reachable from both. `explore.md` lays out the options; the owner chose one server for one user, on SQLite, with the stores on GitHub. The server is the owner's mini-PC, left running at one location; a small cloud server is the documented alternative.

## What Changes

- **A documented, repeatable server setup:** service files that start the engine and the pages at boot, and a runbook from an empty Linux server to a working Console, including the Claude sign-in, GitHub access and re-registering the repos.
- **Reached through a private network only** (the owner's choice): the pages are published to the owner's own devices over HTTPS. No Console port is open to the internet, and the Console gets no login of its own.
- **BREAKING: the engine refuses to start on an address other than loopback.** Today `OPENSPEC_UI_BIND_HOST` accepts any address, and the only check left is a request header that a caller can fake. On a server that would hand a shell to anyone who finds the port.
- **A conversation whose Claude session is missing goes on in a new one.** Today every message in it fails until New conversation is pressed. After the move to the server this would affect every open conversation.
- **Backups:** a script and a nightly timer that copy the database while it is in use, and keep a limited number of copies, and a second script with which the owner's computer downloads them every day; restoring is documented.
- **A one-time move:** the current database and settings are copied to the server, which then holds the only history in use (the owner's choice).

**Points where the developer must answer:** none added, changed or removed. Permission requests and the agent's questions wait as they do now.

**Out of scope:**
- Team mode: several users, logins, per-user isolation, quotas. If the owner's workplace adopts OpenSpec, that is designed there.
- A public address or a login page.
- PostgreSQL, container images, and hosting the stores anywhere but GitHub.
- Keeping two Consoles' histories in step.
- Installing Ubuntu on the mini-PC, or creating and paying for a cloud server: the runbook describes both, the owner does them.

## Capabilities

### New Capabilities

- `hosted-console`: running the Console on a server for one user: how it is reached, how it starts, how its history is backed up, restored and moved.

### Modified Capabilities

- `agent-runner`: "Only local use" also covers the address the engine listens on; "A conversation continues" also covers a missing Claude session.

## Impact

- **Code:** `cli.py` or `config.py` (loopback check), `chat.py` and `agent/` (missing session). The pages, the API routes and the database schema do not change; there is no migration.
- **New files:** `deploy/server/` (service files, backup and download scripts) and `docs/DEV/hosted-server.md` (runbook).
- **Docs:** `README.md`, section 14 of `docs/DEV/console-design.md`, and the scope lines in the `ui` store's `config.yaml`, which say the Console runs only on the developer's machine.
- **Outside the repo:** the owner's mini-PC running Ubuntu (or a cloud server with a monthly cost), a private-network account, a Claude sign-in and a GitHub token on that server.
- **Existing users:** anyone who sets `OPENSPEC_UI_BIND_HOST` to a non-loopback address must remove it.
