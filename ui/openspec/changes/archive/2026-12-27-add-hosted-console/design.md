# Design

## Context

See `proposal.md` for the motivation and `explore.md` for the options. What shapes the approach:

- The agent has a shell. Whoever reaches the pages can run commands as the server account, so reaching the pages is the security boundary.
- The engine answers 403 to a Host or Origin that is not loopback (`api.py`, `local_only`), but `OPENSPEC_UI_BIND_HOST` may be any address. A client can send `Host: localhost`, so the header check alone does not protect an open port.
- `openspec-console ui` always binds Streamlit to `127.0.0.1`. The pages call the engine from the server side, never from the browser, so the engine needs no change to be used remotely.
- Streamlit's websocket accepts an Origin that equals the Host header (read in the installed 1.66.0). A proxy that keeps the Host header therefore works without Streamlit options.
- Claude Code keeps its sessions in the home folder of the machine. `claude -p --resume <unknown id>` ends with `is_error` and `No conversation found with session ID: ...`, tried with the installed CLI. The Console then keeps the same id, so every later message fails the same way.

```
 device at location 1 --+                          server (no Console port open to the internet)
                        +-- private network --> HTTPS proxy --> pages 127.0.0.1:8501 --> engine 127.0.0.1:8001 --> claude
 device at location 2 --+                                                                    |                      |
                                                                                          SQLite            checkouts + stores <--> GitHub
```

## Goals / Non-Goals

**Goals:**
- The same package runs on the desktop and on the server; only configuration differs.
- A server can be rebuilt from the runbook, GitHub and the last backup.

**Non-Goals:**
- Provisioning scripts for a provider, zero-downtime upgrades, monitoring.
- Protecting the server from its own agent. It is one trusted user's machine; the measures below limit what is within the agent's reach.

## Decisions

**1. Tailscale, with `tailscale serve`, publishes the pages.** It gives an HTTPS address that only the owner's devices can open and forwards to loopback. Alternatives: a public reverse proxy with a login puts the way to a shell on the internet; an SSH tunnel must be opened each time and needs a public SSH port. Nothing in the code depends on Tailscale, so another private network with a proxy that keeps the Host header would do. The runbook says never to use `tailscale funnel`, which publishes to the internet, and that enabling HTTPS puts the machine's name in public certificate logs, so the name should say nothing private.

**2. Nothing reaches the server except over the private network.** On the mini-PC the router forwards no port, and the server's own firewall (`ufw`) refuses everything that does not come in over the private network, so other devices on the home network are kept out too. On a cloud server the provider's firewall has no inbound rules. SSH goes over the private network in both cases. The way back in if the private network fails is a screen and keyboard on the mini-PC, or the provider's own console, which the runbook checks before SSH is closed. At DigitalOcean this must be the Recovery Console: the ordinary Droplet Console itself connects over SSH.

**3. The engine refuses a non-loopback bind address.** `serve` checks before it listens, beside the schema check, and exits 1. Loopback means `localhost` or an address for which `ipaddress` says `is_loopback`. `LOCAL_HOSTS` stays as it is for request headers. Alternative: a warning only. Rejected: a warning in a service log is not read, and there is no use for the setting now that the pages are what is published.

**4. A missing Claude session is handled in the chat service, not by editing the database.** The runners mark the error event of this one case (`session_missing`), recognised by the CLI's text in one shared function in `agent/base.py`; the SDK runner maps the same text whether it arrives as a result or as an exception. In `ChatService._drive`, if the request had a session id, that mark arrived and the agent had done nothing yet, the turn is run once more with no session id. The missing-session error is replaced by a logged notice. The new id is stored by the code that stores it now. The retry is part of the same turn, so limits, Accept All, Stop and the cost record do not change, and a Stop between the two attempts ends the turn. Alternatives: closing all open conversations during the move needs a command used once, and does not help when Claude Code has cleaned up an old session on any machine; copying `~/.claude` would bring credentials, and session folders are named after paths that differ on the server.

**5. Two systemd system services run as a dedicated user, `console`.** `openspec-console-engine.service` and `openspec-console-ui.service` (which wants the engine), `Restart=on-failure`, `NoNewPrivileges=yes`, and an environment file `/etc/openspec-console.env` that sets `PATH` (a service does not read the shell profile, and `claude`, `openspec` and `openspec-store` must be found) and `OPENSPEC_UI_STORE_DIR`. The user is not in `sudo` or `docker`. A start limit keeps an engine with an old schema from restarting for ever; it stays failed with the reason in the journal. Alternatives: a container adds an image and volumes for one server; user services need lingering to survive sign-out.

**6. The backup is a Python script using only the standard library, `deploy/server/backup.py`, not a Console command.** It uses SQLite's online backup, which is specific to SQLite, and the application code must stay portable. It reads the path from an argument or `OPENSPEC_UI_DATABASE_URL`, writes to a temporary file in the target folder with mode 600, checks the copy with an integrity check, renames it to `openspec-ui-<UTC time>.sqlite3`, then prunes its own files to 14. It prunes only after the new copy is in place. A systemd timer runs it nightly. The same script makes the copy for the move from the desktop.

**7. GitHub access by a fine-grained token limited to the repos in use**, stored through `gh auth login` and used by git over HTTPS, with a git `insteadOf` rule because the stores' remotes are written as `git@github.com:`. Alternative: an SSH key on the account reaches every repo of the account. The agent can read the token, so its narrow scope and expiry date are the protection.

**8. Repos are cloned and registered on the server, not copied.** Recorded code locations are per machine. Cloning first and registering the folder gives the same behaviour as on the desktop (one checkout); registering a URL gives a worktree per change, for repos where that is wanted.

**9. The server is the owner's mini-PC** (KAMRUI Hyper H2: Core 5 220H, 24 GB of memory, 512 GB disk) with Ubuntu Server LTS, left running at one location. It costs only electricity, has several times the memory of a small cloud server, and holds none of the owner's personal files, unlike the gaming PC. The Mac mini was not chosen because the service files are for systemd. The mini-PC is not carried daily: unplugging it ends running turns. It may go along on longer trips, since its private address does not change with the place.

The disk is not encrypted by default, because an encrypted one normally asks for a password at every start and could not come back by itself after a power cut. An owner who carries the machine should choose encryption and accept that.

The alternative is a cloud server, set up by the same runbook from step 3 on. In December 2026: DigitalOcean in New York, 2 vCPU and 4 GB, $24 a month; OVHcloud VPS-1, 4 vCPU and 8 GB, $15 a month as seen by the owner, if a location in Virginia is offered and its console and firewall meet decision 2.

**10. The owner's computer downloads the backups; the server does not send them.** `deploy/server/pull_backups.py` (standard library, calls `rsync` over SSH on the private network) copies new files from the server's backup folder, never deletes locally because a file is gone on the server, checks the newest copy's integrity, keeps the newest 30, and fails with a message when the newest is more than 2 days old. A user timer with `Persistent=true` runs it daily, or at the next start if the computer was off. The server keeps 14 nightly copies, so the computer may be off for up to two weeks without a gap. Alternative: the server sends to an object store. That needs a storage account and a credential within the agent's reach, which could then also delete the backups.

### Where state lives

| State | Place on the server | Recovered from |
|---|---|---|
| Specs, changes, decisions, code | git checkouts | GitHub (only what was pushed) |
| Chat Log, turn costs | SQLite file | the downloaded backup, or the server's own copies |
| Settings page choices | `~/openspec/openspec-ui.settings.yaml` | copied once; easy to set again |
| Claude sign-in and sessions | `~/.claude` | sign in again; sessions are not kept |
| GitHub token, service environment | `gh` configuration, `/etc/openspec-console.env` | a new token; the runbook |

Streamlit gets no new logic and no route changes, so a React front end could replace it behind the same proxy, provided it too reaches the engine from the server side.

## Risks / Trade-offs

- [Whoever holds a device on the private network reaches the pages, and through them a shell] → The network has only the owner's devices; use two-factor sign-in on its account and remove a lost device at once.
- [The agent can read the GitHub token and the Claude sign-in] → A token for chosen repos with an expiry date, no other secrets on the server, no administrator rights. The destructive check guards against slips and is not a sandbox.
- [One location may not allow the private-network client] → Check this first (task 4.1). If it is refused, stop and choose another way in, which changes decision 1.
- [Power or internet fails at the server's location, and the owner is at the other one] → The mini-PC powers on by itself when power returns and the services start at boot; anything else waits until someone is there. Work is on GitHub and the history in the downloaded backups, so the desktop Console can be used meanwhile (see Rollback).
- [The mini-PC is stolen or its disk fails] → The runbook lists what to revoke. Download the backups to a computer at the other location if possible, so one event does not take both.
- [Work not pushed on the desktop is missing on the server] → The cutover starts by listing unpushed and uncommitted work in every checkout.
- [An upgrade restarts the engine, which ends running turns and turns Accept All off] → The runbook upgrades only when nothing runs.
- [The computer is off for more than two weeks, or downloads fail unnoticed] → The download fails visibly when the newest copy is old; on a cloud server the provider's weekly backups are a second line.
- [The text Claude Code uses for a missing session may change] → The turn then fails as it does today and New conversation still works; an opt-in integration test notices.
- [A backup holds private conversations] → Mode 600, and the download folder is readable by the owner only; the runbook recommends an encrypted disk on that computer.
- [The proxy or Streamlit handles the origin differently from what was read in the code] → Tried on the real server before the history is moved (task 4.3).

## Migration Plan

1. Release the code changes. They are useful on the desktop as well and need no migration.
2. Set up the server from the runbook with an empty database, and check it from both locations.
3. Push all work, stop the desktop Console, back up its database, put the copy and the settings file on the server, run `openspec-console migrate`, start the services.
4. Leave the desktop Console stopped. Its database is not touched.

**Rollback:** stop the server's services, make a backup there, put it in place on the desktop and start the desktop Console. Pull the repos first.
