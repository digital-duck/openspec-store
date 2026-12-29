# Security: add-move-repo-section

## Assessed by

- Agent and model: Claude Code, Claude Sonnet 5.5
- Date: 2026-12-29

## What was considered

The change lets the page start `openspec-store move`, which copies a store's files to another checkout, archives the source folder and makes one commit in each checkout. It touches input from outside (store paths and a repo id sent from the page to the engine), running a command, and moving data towards a checkout that may be public. It adds no sign-in, secret, personal data or network access of its own (the command asks `gh` for visibility, as it does on the command line), and no dependency except a newer `openspec-store`. The engine stays a local single-user service.

## Risks

| Score | Risk | What is affected | What is done about it |
|---|---|---|---|
| Medium | A store is moved (or forced)  into a public checkout and something private goes with it | The target checkout, once pushed | The command's own checks (code repo public, audit of the store's files) run for a public or unknown target and stop the move. `--force` is a toggle that is off by default, is reset after each move, and applies only to the values previewed with it, so the user sees the findings that would be let through before moving; the move is also recorded as forced in both commit messages by the command. Nothing is pushed: the page only names the checkouts to push. Tasks 2.1 and 3.2 and a test cover it. |
| Low | A value sent to the engine is read as an option of the command or names a path outside the stores in use | The command line the engine builds | Store paths must be among the user's own checkouts (the engine's existing rule, examples excluded), the repo id must match the id pattern and be registered in the source, and values follow `--` or `=` so none is an option. Task 2.1 covers it. |
| Low | A move starts while an agent works in the repo's folder | The agent's working copy | The engine refuses while a turn is running in that repo, as for registration. Task 2.2 covers it. |

## Not examined

- The agent's own permissions, which this change does not alter.
- Hosted use of the console, outside this change.

## Reviewed by

- Name and role:
- Date:
- Comments:
