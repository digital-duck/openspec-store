# Tasks

## 0. Gate

- [x] 0.1 `app-graph__add-tasks-graph` is done: `appgraph tasks` writes `blueprint/tasks.graph.yaml` and all its tasks are ticked in the store

## 1. Render

- [x] 1.1 Write the renderer in `src/appgraph/tasks.py`: groups to `## N.`, tasks to `- [ ] N.M title; verify ... <!-- id: ... -->`, in plan order; `tests/test_tasks_render.py::TestRender` checks numbering, the verification text and the id comment, and passes
- [x] 1.2 Check that the render is accepted by OpenSpec: in a throwaway change, run `openspec validate` and `openspec status` on a rendered file and check the task count; the same run with a `tasks-*.md` file and a `blueprint/` folder beside it passes, and so does `openspec archive` on that change

## 2. Archive and carry over

- [x] 2.1 Archive an existing `tasks.md` to `tasks-<timestamp>.md` when the new content differs, never overwrite an earlier copy, skip when equal; `TestArchive` covers the changed, equal, same-second and stub cases
- [x] 2.2 Carry over ticks by id, list dropped ticked tasks, add the pointer line; `TestCarryOver` covers a kept tick, a dropped task, a reworded title and a file with no ids
- [x] 2.3 Add `--render` and `--check` to `appgraph tasks` with the exit statuses in the spec; click tests show that `--check` writes nothing and that `--render` writes only the allowed files

## 3. Docs and a real use

- [x] 3.1 Take the plan from `app-graph__add-tasks-graph`'s sample, render it, tick two tasks, change the patch, render again; the two ticks survive, one archived copy exists and `--check` exits 0
- [x] 3.2 Document the flow (propose, patch, plan, render, apply, re-render) and the archive rule in `docs/DEV/BUILD/open-app-spec.md`; the commands in the text run as written
- [x] 3.3 Run the whole `pytest` suite and `openspec validate app-graph__add-tasks-md-render --strict`; both pass (346 passed; the two parked failures remain)
