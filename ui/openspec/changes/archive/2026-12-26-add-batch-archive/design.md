# Design

## Context

Batch Apply is one mechanism: the page sends the ticked change names to `POST /chat/batch`, and `ChatService.apply_many` builds an in-memory `_Queue` that `_run_queue` walks, one turn per change, each in a new conversation (see `proposal.md` for why Archive should reuse it). Three details of it are Apply-specific: the prompt is always the apply skill, each change is checked against its "Start after" prerequisites before it starts, and the queue only accepts in-progress changes. Archive turns also write the repo's main specs, which `send` already guards with `live.archiving`.

## Goals / Non-Goals

**Goals:**
- One queue mechanism for both actions, so stop, Accept All, progress and "stop on first trouble" behave identically.
- The page stays thin: it sends every ticked name and the action; the engine decides which match and which are skipped.

**Non-Goals:**
- A "Start after" check for Archive, a hand-picked order, or resuming after a restart.
- Any change to the database, the log format, or single Apply / single Archive.

## Decisions

- **The queue carries an action** (`apply` | `archive`, default `apply`). `_run_queue` sends `actions.prompt(queue.action, ...)`, and runs the prerequisite check only for `apply`. Alternative: a second queue class for Archive. Rejected: it would duplicate stop, Accept All, folder holding and progress.
- **One endpoint, one new field.** `POST /chat/batch` gets `action` (default `apply`, so older pages keep working). `ChatService.apply_many` stays as a thin wrapper over a new `batch(repo, action, changes, change)`. Alternative: `/chat/archive-batch`. Rejected: same body, same results.
- **The engine filters, not the page.** It reads the roadmap states: `active` matches Apply, `complete` matches Archive. A ticked change of another state becomes a queue item that is already `skipped`, with a reason such as "ready to archive, not in progress", marked `excluded`. A name that is not a change of the repo, or no match at all, refuses the request and names them (no queue, nothing logged). Alternative: the page filters. Rejected: business rule in Streamlit, and it would block a React swap.
- **Excluded items do not count in "N of M".** `queue_view` computes `position` and `total` over the items that are not excluded, so "Archiving 1 of 2" is right with a third, skipped change in the list. Skipped-by-prerequisite items still count, as today.
- **Order:** matching names go through the existing `ordered(...)` with each change's "Start after" names, so prerequisites archive first; excluded items follow at the end. Archive does not check that prerequisites are done, since archived order is all the line means there.
- **Main specs guard:** the queue start passes the OpenSpec root as `archiving` to `_check_room`, so an archive already running elsewhere refuses the queue; each queued turn goes through `send`, which sets `live.archiving` as for any archive. Turns of one queue run one at a time, so two of its archives never overlap.
- **State:** the queue stays in memory only (a restart drops it, as for Apply); nothing is added to the database or to git/openspec files.
- **The page:** ticked names are read as `{name: state}` in list order; the checkbox label says Apply or Archive by state. With two or more ticked, Apply and Archive are enabled only when at least one ticked change matches, and clicking sends all ticked names with the action. The hover text names what will run and what will be skipped.

## Risks / Trade-offs

- A mixed tick list could surprise someone who expects every ticked change to run → skipped changes are named with their reason in the hover text and in the queue line.
- Archive moves files and writes specs, so a bad queue is costlier than a bad apply → it stops at the first failed or stopped turn, and permission prompts still wait unless Accept All is on.
- An engine older than the page ignores `action` and would apply → the page already warns when the engine is older ("Restart `openspec-console serve`"); the queue line shows the action the engine reports, so a wrong one is visible.
