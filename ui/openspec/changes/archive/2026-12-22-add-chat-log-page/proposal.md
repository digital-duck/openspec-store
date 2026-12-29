# Proposal

## Why

The Console records every conversation (messages, actions, permission answers, time and tokens) but shows only the open one. Once "New conversation" is pressed, the earlier ones can be read only by querying the database. The developer wants to find and reread them.

## What Changes

- A second page, **Chat Log**, with page links at the top of the left sidebar.
- It lists past and open conversations, newest first, filtered by repo, change, date and a text search.
- A conversation is read turn by turn: what was sent, what the agent replied, with time and tokens; its actions and permission answers are collapsed and can be opened.
- The engine gets read-only routes for the log. The page never opens the database itself.

Out of scope: editing or deleting history, export, cost in money, charts, command output (it is not recorded), the older gated workflow's run traces, and Claude Code's own transcript files.

Checkpoints touched: none. The page only reads; it adds no approval step and changes none.

## Capabilities

### New Capabilities
- `chat-log`: finding and reading recorded conversations with the agent.

### Modified Capabilities

None.

## Impact

`openspec-ui`: a new engine module and two GET routes, two repository reads, the UI client, a new page, the app's page navigation, tests and README. No schema change, no new dependency.
