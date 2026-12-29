# Proposal

## Why

The Roadmap page shows the work but cannot act on it. A chat with Claude Code beside it lets the developer explore and plan in any order, as in the terminal, with the documents in view.

## What Changes

- The Roadmap page becomes **Console**, with an agent chat in the sidebar.
- The chat knows the selected change and whether it is in explore, design, build or archive.
- The agent runs through `claude -p` (default) or the Claude Agent SDK, on the user's subscription.
- Permission requests and agent questions are answered in the chat.
- The log records messages, actions and each turn's duration and tokens, in `~/openspec/openspec-ui.sqlite3` by default.
- No git controls: the Console handles no git credentials. The user may ask the agent to commit, under their own permission settings.
- **BREAKING** The picker lists only repos registered with `graph-store`; entering a local path is gone.

**Out of scope:** action buttons, decisions and removing the review console (change `add-console-actions`); git buttons; reports, export and analytics (later change); agents other than Claude Code; multi-user and remote access.

**Checkpoints touched:** none. The review console and its gates keep working until the next change.

## Capabilities

### New Capabilities
- `agent-console`: working with the agent from the page.

### Modified Capabilities
- `agent-runner`: adds working in the repo itself, multi-turn, on the subscription.
- `audit-trail`: adds the passive log.
- `roadmap-page`: the page is the Console and takes registered repos only.
- `roadmap-api`: listed repos carry their code location; others are refused.

## Impact

- Engine, API, database (new tables), Streamlit app, README; optional dependency `claude-agent-sdk`.
- Needs change `add-repo-location` in the `graph-store` store.
