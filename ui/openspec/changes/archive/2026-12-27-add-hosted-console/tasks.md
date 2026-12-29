# Tasks

Tasks marked **(owner)** need your accounts, devices or money. The agent cannot do them.

## 1. The engine stays on loopback

- [x] 1.1 Make `openspec-console serve` exit 1 before it listens when `OPENSPEC_UI_BIND_HOST` is not loopback, naming the variable and the private-network alternative; verify with tests for `0.0.0.0`, `::`, a LAN address, `localhost`, `127.0.0.1` and `::1` that also check `uvicorn.run` is not called on refusal
- [x] 1.2 Update the bind variables in `README.md` and section 14 of `docs/DEV/console-design.md`, noting the breaking change; verify both say loopback only

## 2. A missing Claude session

- [x] 2.1 Recognise "No conversation found with session ID" in one function in `agent/base.py` and mark the error event in both runners; verify in `tests/test_agent_runners.py` with the recorded CLI output, the SDK's result and exception forms, and an unrelated error that is not marked
- [x] 2.2 In `ChatService`, run the turn once more without a session id on that mark, log the notice in place of the error and keep the new id; verify in `tests/test_chat.py`, by extending `agent_fakes.py`, that the message is answered, the next message resumes the new id, one turn is recorded, any other failure is not retried, and Stop between the attempts ends the turn
- [x] 2.3 Show the notice in the chat and the Chat Log; verify with `tests/test_ui_console.py` and `tests/test_ui_chatlog.py`
- [x] 2.4 Add an opt-in `integration` test that resumes an unknown id with the real CLI, and describe the behaviour in section 14 of `console-design.md`; verify the test is skipped by default and passes with `OPENSPEC_UI_INTEGRATION=1`

## 3. Server files and runbook

- [x] 3.1 Write `deploy/server/backup.py` (online copy, mode 600, integrity check, atomic rename, keep 14); verify with `tests/test_server_backup.py`: a copy taken during an open write, pruning that leaves other files alone, a missing database, and a failed copy that prunes nothing
- [x] 3.2 Write `deploy/server/pull_backups.py` and its user service and timer (`Persistent=true`): download new copies over SSH, check the newest, keep 30, fail when it is more than 2 days old; verify with `tests/test_server_backup.py`, using a fake `rsync`: new files arrive, local copies stay when the server's folder is empty, and an unreachable server, a damaged copy and an old copy each fail and remove nothing
- [x] 3.3 Write the engine and pages services, the backup service and timer, and the example environment file in `deploy/server/`; verify with a test that they use a non-root user, `NoNewPrivileges`, restart and start-limit settings and only existing `openspec-console` commands, and with `systemd-analyze verify` where it is installed
- [x] 3.4 Write the setup part of `docs/DEV/hosted-server.md`: DigitalOcean Droplet and cloud firewall, Recovery Console check, `console` user, package, `claude` and `openspec`, Claude sign-in, GitHub token and `insteadOf`, cloning and registering stores and repos, services, `tailscale serve`; check the Tailscale, `gh` and Claude Code commands against their current documentation and verify each has a "you should see" line
- [x] 3.5 Write the operating part: move from the desktop, daily download of backups, upgrade, logs, restore, rollback, lost device, expired token; verify the backup and restore steps by running them on a temporary database and opening the result with `openspec-console serve --demo`
- [x] 3.6 Link the runbook from `README.md`, change its "local only" status line, and change the scope lines in the `ui` store's `openspec/config.yaml` to include the owner's own server; verify no text still says the Console can only run on the developer's machine
- [x] 3.7 Run the whole test suite; verify it passes
- [x] 3.8 Make the mini-PC the main path of the setup part and keep the cloud server as the alternative; verify that both lead to a working `ssh root@openspec` before step 3, and that the later steps hold for both

## 4. Cutover

Moved to the change `verify-hosted-console`: the six steps that need the owner's devices.
