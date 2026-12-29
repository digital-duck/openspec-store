# Tasks

Needs `add-repo-location` (graph-store store) for code folders.

## 1. Spike (stop and report if any of these fails)

- [x] 1.1 With `claude -p` and no API key, run one turn in a throwaway repo on the subscription sign-in; record how billing was confirmed in `design.md`
- [x] 1.2 Verify that `/openspec-explore` runs, and an added directory is writable; record results in `design.md`
- [x] 1.3 Verify with `--permission-prompt-tool` that a permission request and an agent question reach the tool and a denial stops the call; record results for `add-console-actions`
- [x] 1.4 Repeat 1.1 to 1.3 with the Agent SDK; record any difference

## 2. Engine

- [x] 2.1 Extend the runner interface for multi-turn and stop; fake runner first, then `claude -p`; tests cover order, resume, stop, and stripped API key
- [x] 2.2 Add the SDK runner as an optional extra and the runner setting; the same tests pass for both, plus the missing-package message
- [x] 2.3 Add session, event and turn-usage tables with a migration; default the database to `~/openspec/openspec-ui.sqlite3`, rename it in README and `docs/DEV/demo-script.md` and ignore `*.sqlite3`; each turn keeping its change, phase, duration and separate token counts; tests cover ownership, order, missing usage, a failing log write and the start folder not mattering
- [x] 2.4 List only registered stores with their code folders and refuse other repo values; tests use a stub `graph-store`
- [x] 2.5 Derive the phase of a change; tests cover each scenario
- [x] 2.6 Add chat, event and stop routes with one turn per repo and a loopback host check; API tests cover each

- [x] 2.7 Hand permission requests and agent questions to the engine from both runners and add the answer route; tests cover allow, allow for the session, deny, a question, stop and restart while waiting, and that nothing runs unanswered

## 3. Console

- [x] 3.1 Rename the page to Console and drop the local path entry; `AppTest` covers the picker and an unregistered link
- [x] 3.2 Add the sidebar chat with change, phase, Stop, New conversation, permission requests and questions; refresh the view after a turn; `AppTest` covers send, streaming events, each kind of answer, disabled chat and repo switching
- [x] 3.3 Document the chat and settings in README; run the steps as written
- [x] 3.4 In a real browser on a registered repo, explore, allow one command and deny one, answer a question, restart the engine and continue; confirm the log
