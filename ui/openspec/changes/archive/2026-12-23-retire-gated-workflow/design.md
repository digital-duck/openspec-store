## Context

See proposal.md. The chat shares some code with the gated workflow: the repository, the runner event types and the app setup in `api.py`, `wiring.py`, `demo.py` and `cli.py`, which are built around the `Engine` class.

## Goals / Non-Goals

**Goals:** remove what only the gated workflow uses. **Non-Goals:** a data migration, or restructuring the chat.

## Decisions

- **Remove by use, not by folder.** A module stays if the chat, Chat Log or roadmap imports it (`runner/events.py`, for one). The app is then built from the repository and settings instead of `Engine`.
- **Old data stays.** The tables, their migrations and committed decision files are history; no drop migration.
- **State.** Nothing new is stored in git or the database.

## Risks / Trade-offs

- [Shared code removed by mistake] -> run the whole test suite, then a real chat turn in a browser.
- [No required approval remains] -> accepted; `add-console-actions` may add optional ones.

## Migration Plan

Rollback is reverting the commits.
