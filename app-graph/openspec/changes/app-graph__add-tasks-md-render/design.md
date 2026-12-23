# Design

## Context

OpenSpec parses checkbox lines (`- [ ]` or `- [x]`) in `tasks.md` and counts them; lines without a checkbox are not tracked, and the artifact is found at the exact path `tasks.md`. Task ids are the blueprint node ids (see `app-graph__add-tasks-graph`), so they are stable across regenerations. See proposal.md for motivation.

## Goals / Non-Goals

**Goals:**
- Never lose a tick.
- Leave a record that a person or agent can use to settle a disagreement.

**Non-Goals:**
- Merging free-text edits made to `tasks.md` by hand; they stay in the archived copy.
- Ticking tasks from test results (done by `apply`, not here).

## Decisions

- **Archive instead of merge.** The old file is copied to `tasks-<timestamp>.md`, so there is nothing to merge: the live file is the new render with ticks carried over, and the copy holds every hand edit. Alternative: three-way merge. Rejected: more code, and a wrong merge silently loses work.
- **Ids ride in an HTML comment** at the end of each checkbox line (`<!-- id: notes_screen -->`). It is invisible in rendered Markdown and ignored by OpenSpec's checkbox parser, and it lets carry-over and `--check` match by id and not by wording. A hand-edited line that loses its comment is reported by `--check`.
- **Carry over ticks by id only.** A reworded or renumbered task keeps its tick; a removed one is listed and dropped. Numbers (`1.2`) are positions and are never used for matching.
- **Timestamp is local, `YYYYMMDD-HHMMSS`**, so names sort by time. If two renders fall in the same second a suffix `-2` is added; an existing archive is never overwritten.
- **Skip when equal.** A re-render with identical output does nothing, so running it twice leaves one archive and not two.
- **`tasks-*.md` name.** OpenSpec locates the tasks artifact by the exact path `tasks.md`, so the extra files are not mistaken for it; this is confirmed in the tasks below on a throwaway change, with `validate` and `archive`.
- **`propose`'s own `tasks.md`.** The stub it writes is archived and replaced like any other; the flow is propose, write the patch, render. `propose` itself is not changed.

## Risks / Trade-offs

- Many archived copies pile up in a change folder → they go into the archive with the change; a person can delete them before archive, and the command never does.
- A rendered title that differs from the old one is not a different task, so a ticked task whose meaning changed stays ticked → the pointer line and `--check` make the change visible; a reviewer decides.
- OpenSpec's validator might one day object to the comment or the extra files → the throwaway-change check in the tasks runs against the installed version, and the comment can move to a separate index file if needed.
