# Design

## Context

See proposal.md. The archive buttons send `/openspec-archive-change <change> (store <repo>)` built by `actions.prompt`. The skill then asks the sync question with an agent question, which always waits. Accept All lives in `_Live.accept_all`, is copied into the queue (`_Queue.accept_all`) when a batch starts, and is copied back into each change's conversation as the queue moves on.

## Goals / Non-Goals

**Goals:** one toggle, so that archiving several changes needs no sync answer; behaviour that matches Accept All, so there is one thing to learn.

**Non-Goals:** answering agent questions in general, persistence of the toggle, any change to the archive skill.

## Decisions

1. **The answer goes into the request, not into the question.** With Sync Now on, `actions.prompt` adds one sentence to the archive request: sync the specs now when they need syncing, and do not ask. The skill treats that as the developer's answer. Alternative, the engine answering the question whose first option reads "Sync now", rejected: it depends on the skill's exact wording, and it would make questions answerable without the user, which the console otherwise never does.
2. **State follows Accept All.** `_Live.sync_now` and `_Queue.sync_now`, copied the same way as `accept_all` (into the queue when it starts, into each change's conversation before its turn, back after it). Reset where `accept_all` is reset. Alternative, a persisted Settings entry, rejected for now: the proposal keeps it to the conversation, like Accept All, and it can become a setting later.
3. **One endpoint, `POST /chat/sync-now`**, shaped like `/chat/accept-all` (`repo`, `on`, `change`), and `sync_now` in the chat view next to `accept_all`. The page only shows and sets it; no rule lives in Streamlit.
4. **The hint shows what is sent.** `listed()` builds the hint from `prompt()`, so passing the setting there is enough for the button's hint to show the sentence.
5. **Wording of the sentence** says what to do when it does not apply: if the specs cannot be synced, or are already synced, carry on as the skill says (ask when blocked, archive when synced). So a blocked change still waits for the user.
6. **State.** In memory only, like Accept All. Nothing in git or the database.

## Risks / Trade-offs

- [The agent may still ask] → the instruction is clear and in the same message as the command; if it asks anyway the question waits as before, so nothing is lost. A test can only check the request text, not the agent's reply.
- [An engine started before this change has no `sync_now` in the view] → the page shows the toggle disabled with the same "restart" note as Accept All.
- [The row of toggles is narrow] → the extras row gets a third column; the CSS for that row already shrinks labels.
