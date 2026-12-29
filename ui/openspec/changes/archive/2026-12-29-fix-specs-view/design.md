## Context

See proposal.md - Why. The Changes view returns the selected change to `content()`, which passes it to the chat in the sidebar. `show_specs` returns nothing, so the chat gets no selection. The engine already adds a note to each message, `[Console: the selected change is ...; phase ...]`, so context reaches the agent through that note.

## Goals / Non-Goals

**Goals:**
- A selected spec reaches the chat header and the note sent to the agent.
- The Specs view uses the same name box and status placement as the Changes view.

**Non-Goals:**
- A conversation or worktree per spec. A spec has no folder of its own.
- A phase for specs.
- Routing the chat to a change when a spec is selected.

## Decisions

- **Context, not routing.** The selected spec is carried as an optional `spec` beside `change` on the send call, and the page draws the chat header from it itself, so the engine's chat view is unchanged. The conversation key is not changed, so it stays the repo's. Alternative: open the conversation of the one change that modifies the spec. Rejected: a spec can have several changes or none, and the developer would lose the repo conversation.
- **Spec details are looked up by the page, not the engine.** The page already holds the roadmap's `state`, `changes` and `modified_by` for the spec; it sends them with the spec name. This keeps the engine from reading the roadmap file on each message. Alternative: the engine reads the roadmap. Rejected: a second reader of a file that may be newer or older than what the developer sees.
- **The note names the changes and tells the agent to ask.** The note reads like the existing one, for example `[Console: the selected spec is change-board (published; changes: a, b); no change is selected; if the request needs a change and more than one is listed, ask which]`. The agent decides, so a read-only question is answered at once.
- **Ordering in the page, by state.** `show_specs` sorts the entries by a rank of draft, being modified, published, then natural name, before they reach `pick()`. The state already exists in the roadmap data.
- **Reuse the box.** The Changes view's name box and status column become one helper used by both views, so they stay alike.

## Risks / Trade-offs

- [The agent may ask which change when the question needs none] → the note says to ask only when the request needs a change.
- [A stale roadmap shows an old state] → the page already says when the roadmap is older than the files; the note carries what the page shows.
- [An older engine ignores `spec`] → the header still names the spec, and the page already warns when the engine is older than the page.

## Open Questions

- None that change the specs or the task breakdown.
