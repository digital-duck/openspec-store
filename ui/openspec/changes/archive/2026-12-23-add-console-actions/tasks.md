# Tasks

Start after `add-agent-console` is archived.

## 1. Actions

- [x] 1.1 Add the action prompts and buttons, in one row with the fitting one highlighted, and Save exploration; tests cover each action's text

## 2. Decisions

- [x] 2.1 Read and write `decisions.yaml` with fingerprints; tests cover missing and invalid files, append, filling a pending entry, edited after approval and no database
- [x] 2.2 Record the agent's questions as pending and resolve them, also after a restart; tests check permission prompts add no entry
- [x] 2.3 Add Request change and Approve links above each document; `AppTest` covers a proposal, a spec delta, changed since approval and that no bulk approval exists
- [x] 2.4 Add the Decisions view with the pending count; `AppTest` covers pending first, answering and an entry written by hand

## 3. Check

- [x] 3.1 In a real browser on a registered repo, run propose, apply, answer one agent question, approve two documents and archive; confirm `decisions.yaml` and the log
