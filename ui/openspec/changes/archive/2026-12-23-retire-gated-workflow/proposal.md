# Proposal

## Why

The Console replaced the gated workflow, whose page is already gone. Its engine, routes, commands and tests are still there, unused and described in the README. Split out of `add-console-actions` so it can be done on its own.

## What Changes

- **BREAKING** Runs, the five gates, per-run worktrees, engine-run tests, their HTTP routes and CLI commands are removed.
- The README and the `ui` store's context describe only what is left.

**Out of scope:** `decisions.yaml` and approvals in the Console (`add-console-actions`); deleting old database tables, rows or committed decision files; changing the chat, the Chat Log or the roadmap.

**Checkpoints touched:** all five mandatory gates are removed. Nothing replaces them in this change; permission prompts and the agent's questions still wait for the user.

## Capabilities

### New Capabilities

### Modified Capabilities
- `agent-runner`: the run and stage requirements go.
- `audit-trail`: the run, gate and decision-commit requirements go.
- `checkpoint-gates`: retired.
- `review-api`: retired.
- `review-console`: retired.

## Impact

Engine, API, CLI, client, settings, tests, README and the `ui` store's `openspec/config.yaml`. Follows `add-agent-console`, which must be archived first.
