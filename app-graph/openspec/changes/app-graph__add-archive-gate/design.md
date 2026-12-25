# Design

## Context

Everything the gate needs exists or is built by the earlier changes: `validate_full`, the trace report, the plan and `--check`, and the drift functions that find touched nodes. Blueprint nodes name their files (`file:`), and for packages made by `extract --layout mirror` every module is a node. The code repo's change list comes from git. See proposal.md for motivation.

## Goals / Non-Goals

**Goals:**
- One command that gives a plain pass or fail before archive, with reasons.
- Catch the case that hurt: code changed, blueprint did not.

**Non-Goals:**
- Running the tests; the project's own suite does that, and a task in the change says to run it.
- Changing `openspec archive`, or blocking it by a hook; the gate is a command a task calls, and a hook can be added later.
- Judging whether a test really checks its scenario.

## Decisions

- **Gate = a list of independent checks**, each a function returning pass, fail and a message, all run even after a failure, so one run shows everything to fix. Alternative: stop at the first failure. Rejected: slow to fix one at a time.
- **The patch must have landed, not be merged by the gate.** The change's `blueprint/` files are copies of what the code commit puts into `apps/<app>/blueprint/`; the check compares them byte for byte. This settles where the patch goes at archive: the code commit carries it, and OpenSpec is untouched.
- **File ownership uses the node's `file:`** and a top-level `gate_ignore:` list of globs (lockfiles, generated files, docs) in the blueprint. Without a `file:` map for an app the check reports "no ownership data" as a warning, not a failure.
- **Test files are exempt** from the node check, since tests change with the node's tests, not its contract.
- **Base ref is an argument** (default the merge base with `main`), and git is called through the standard command line, read-only.
- **The gate's own task is exempt from "tasks complete".** The last task of a change runs `appgraph gate`, so it is still unticked while the gate runs; an unticked task whose text contains `appgraph gate` is ignored by that check.
- **"Touched" nodes come from the plan** (`blueprint/tasks.graph.yaml`) when there is one, since once the patch has landed a comparison with the app's blueprint finds nothing; without a plan the patch is compared with the app's blueprint.
- **The code check looks only under the app folder** (the blueprint's parent), at tracked changes since the base ref and untracked files, and only for source suffixes (`.py .ts .tsx .js .jsx .vue .sql .css .scss .html`).
- **Uncovered scenarios do not fail.** Only unknown ids do, as in `app-graph__add-scenario-trace`; `--strict-coverage` can raise it later.

## Risks / Trade-offs

- Apps without a `file:` per node cannot be checked for ownership → warning, and `extract --layout mirror` gives the field.
- A refactor touches many files with no contract change → the node still counts as touched when its file changes; a person updates the patch or adds the file to `gate_ignore:`.
- Strictness may slow small fixes → an explicit `--skip CHECK` option names a skipped check in the output and cannot be silent.
