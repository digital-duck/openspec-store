# Design

## Context

The engine runs the ticked names in the order the page sends them. Changes state their prerequisites only as prose, by convention one line in `tasks.md`: "Start after `a` and `b` are done." The roadmap payload already gives each change's state and task counts and is refreshed after every turn.

## Goals / Non-Goals

**Goals:**
- Run a batch in an order its stated prerequisites allow, and do not start a change that cannot proceed.

**Non-Goals:**
- A general dependency system, or any rule for single Apply.

## Decisions

1. **Read the existing line.** The prerequisites of a change are the names in backticks on the first line of its `tasks.md` that begins with "Start after". No line means none. Alternative, a new field in the change's metadata, was rejected: it would repeat what the line says and leave existing changes without it. Parsing it in `graph-store`/zinet was rejected for now, as it spreads one convention over three repos; move it there if something else needs it.
2. **Done means archived or every task ticked.** A change with an open manual check is not done, so what follows it is skipped. Alternative, counting a finished turn as enough, was rejected: a turn also ends when the agent pauses or declines.
3. **Order at the start, check before each turn.** The engine sorts the ticked changes so ticked prerequisites come first, keeping list order otherwise, and reads the prerequisite's state again just before starting a change, after the roadmap refresh. A prerequisite finished by an earlier turn of the same queue therefore counts.
4. **Skip, do not stop.** A skipped change does not affect unrelated ones. A failed or stopped turn still ends the queue. Changes in a cycle, and names that are neither an active nor an archived change, count as not done.
5. **State.** Prerequisites stay in `openspec/` files. Order and skip reasons live in the engine's in-memory queue, like the rest of its progress. No database change.
6. **The page only renders.** Order, skipping and reasons come from the engine, so another frontend gets them unchanged.

## Risks / Trade-offs

- The line is prose: a differently worded dependency is not seen, and the change runs in list order as today.
- A change that is often one manual check short will hold back its followers; the user can apply them one at a time.
