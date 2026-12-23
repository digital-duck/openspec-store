# Tasks

## 0. Gate

- [x] 0.1 `app-graph__add-scenario-trace` is done, so verification entries can carry `covers:`; its tasks are all ticked in the store

## 1. Plan format and diff

- [x] 1.1 Define the task node fields (`kind: task`, `group`, `node`, `files`, `tests`, `covers`, `generated`, `manual`) and check that a hand-written sample loads, validates and orders with `load_domain`, `validate_full` and `build_order`; `tests/test_tasks_graph.py::TestPlanFormat` passes
- [x] 1.2 Write `src/appgraph/tasks.py` to compare patch files with the base folder and list added, changed and removed nodes; `TestTouchedNodes` covers changed spec, interface, verification and edges, a new file, a removed node and an untouched node

## 2. Generating the plan

- [x] 2.1 Build generated tasks with dependencies among touched nodes (skipping untouched ones), tests, files and `covers`; `TestOrder` checks dependency order and a no-test warning
- [x] 2.2 Merge with an existing `tasks.graph.yaml`: replace `generated: true` tasks, keep manual ones, fail on a broken manual dependency without writing; `TestRegenerate` covers keep, replace and the broken dependency
- [x] 2.3 Add `appgraph tasks --change DIR --base DIR [--out FILE]` that writes only `blueprint/tasks.graph.yaml`; a click test on a temporary change folder checks the output and that no other file changed

## 3. Docs and a real use

- [x] 3.1 Make a small blueprint patch for `apps/todo-sql/blueprint/mobile/notes.graph.yaml` in a scratch change folder, run `appgraph tasks`, and check that the plan lists the touched nodes in `appgraph order` sequence and `appgraph validate` passes on it
- [x] 3.2 Document the patch layout, the plan fields and the command in `docs/DEV/BUILD/open-app-spec.md` and the command table of `CLAUDE.md`; the commands in the text run as written
- [x] 3.3 Run the whole `pytest` suite and `openspec validate app-graph__add-tasks-graph --strict`; both pass (322 passed; the two parked failures of the earlier change remain)
