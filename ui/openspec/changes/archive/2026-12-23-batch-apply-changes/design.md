# Design

## Context

Apply is one chat action: `chat_action("apply", change)` builds `/openspec-apply-change <change> (store <repo>)` and the engine starts one turn. The engine allows one turn per repo and holds the live conversation in memory. The page only renders engine payloads and submits answers, and the Changes list is one `page_link` per change.

## Goals / Non-Goals

**Goals:**
- Tick several in-progress changes and apply them in order without clicking between turns.
- Keep the queue out of the page, so a closed tab or rerun does not lose or duplicate it.

**Non-Goals:**
- Batch Archive, Design or Explore; parallel runs; reordering; resuming after a restart.
- Changing permission handling, or turning Accept All on for the user.

## Decisions

1. **The engine owns the queue.** A new call starts a batch for a repo with an ordered list of change names; the engine runs the turns through the existing single-turn path, so the one-turn rule, logging and phase derivation stay as they are. The page only sends the list and shows progress. Alternative, a page-driven loop on turn end, was rejected: it dies with the tab, can double-send on a rerun, and puts a rule in the page, which would block a React replacement.
2. **Fresh conversation per change.** Before each queued turn the engine starts a new agent session for the repo, as New conversation does, so one change's context does not grow into the next and the log stays per change. Alternative, continuing one conversation, was rejected for cost and cross-change drift.
3. **List order, stop on trouble.** The order is the Changes list order at the time of the click. A failed, stopped or errored turn ends the batch; later changes are reported as not run. Stop sets a cancelled flag the queue checks before each start, in addition to stopping the running turn.
4. **Where state lives.** The queue and its progress live in engine memory only and are lost on restart; that is stated in the spec. What happened stays in the existing chat log and turn records, which already carry change and phase. No new table. Git and `openspec/` remain the authority for task completion.
5. **Accept All is only advised, and survives the queue's new conversations.** Starting a conversation normally turns Accept All off; the queue's own starts do not, because otherwise only the first change would run unattended. "Allow for this session" grants still end with each conversation. The page shows a warning when two or more are ticked and Accept All is off, using the setting the engine reports. Nothing changes the setting.
6. **Ticks are page state.** Checkbox ticks are session state in the page and are sent with the click. Only in-progress changes (state `active` in the roadmap payload) get a box; the page decides this from the payload, not from files.

## Risks / Trade-offs

- A queue without Accept All stalls on the first prompt. It is warned about, not blocked, so the user can run it attended.
- A fresh conversation drops anything said earlier in the chat. Accepted; the apply skill reads the change's files.
- Changes that touch the same files run one after the other, so they do not collide, but a later one may need to cope with an earlier one's edits.
- Progress lost on restart: the user must start the rest again.
