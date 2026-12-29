## Context

See proposal.md. `chat_session` and `chat_event` hold everything to be shown. A turn starts at a `user` event (text, change, phase) and ends at a `finished` event (status, duration, usage). The log is small (a few hundred events) and includes repos that may no longer be registered.

## Goals / Non-Goals

**Goals:** find and reread conversations; no migration; portable queries. **Non-Goals:** full-text indexing, analytics, recording anything new.

## Decisions

- **State.** Everything shown is in the database; nothing is read from or written to git or `openspec/`. The log is history, not a place where a decision lives.
- **A `chatlog` module in the engine**, apart from `ChatService`, which holds live turns. It never calls `graph-store`, so unregistered repos still show.
- **Routes:** `GET /log/sessions?repo&change&since&q` (summaries with up to a few matching lines, plus the repos and changes to filter by) and `GET /log/sessions/{id}` (turns, already grouped, so a later React page needs no logic).
- **Turns come from events**, not `chat_turn`: events carry everything, also for a turn that never finished, and there is no matching of two tables by time.
- **Search in the engine over decoded values.** A SQL `LIKE` on the JSON column would miss text stored escaped (non-ASCII, quotes, newlines). Full-text search is engine-specific. Reading the filtered events is cheap at this size.
- **Page links at the top of the sidebar**, with a line below them. On the Chat Log the filters and the list are in the sidebar too, so the conversation gets the whole main panel. The chosen conversation is in the address (`?session=`).
- **Logged text is data.** Messages render as Markdown with HTML off; commands and file contents render as code.

## Risks / Trade-offs

- [Search slows as the log grows] -> filters narrow what is read; add an indexed text column if it is ever noticeable.
- [A secret typed into a message or command is displayed] -> loopback only, same data the Console already shows.
- [A permission request waits unseen while on this page] -> the agent waits; nothing runs without an answer unless Accept All is on.
