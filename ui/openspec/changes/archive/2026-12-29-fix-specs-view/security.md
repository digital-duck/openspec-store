# Security: fix-specs-view

## Assessed by

- Agent and model: Claude Code, Claude Sonnet 5.5
- Date: 2026-12-29

## What was considered

The change adds a selected spec (its name, state and the names of related changes) to the note the engine appends to each chat message. It touches input from outside (names read from files in the repo's store, sent from the page to the engine and on to the agent) and the text the agent receives. It adds no sign-in, no permission, no network access, no secret, no personal data, no command to run and no dependency. The engine stays a local single-user service.

## Risks

| Score | Risk | What is affected | What is done about it |
|---|---|---|---|
| Low | A spec or change name containing line breaks or instructions could be read by the agent as part of the developer's message (prompt injection through the note) | The agent's prompt for a turn | The engine keeps only the fields it expects, limits each name's length and the number of changes listed, and puts them on one line with line breaks removed. Task 1.3 and a test cover it. |
| Low | A caller of the local API sends a malformed `spec` | The engine's send call | The `spec` field is typed and validated by the API model; a bad one is refused with a 422 and nothing is sent to the agent. Task 1.1 covers it. |

## Not examined

- The agent's own permissions and the permission prompts, which this change does not alter.
- Hosted use of the console, which is outside this change.

## Reviewed by

- Name and role:
- Date:
- Comments:
