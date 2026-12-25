# Tasks

## 1. Framework: tech profile and modular blueprint

- [x] 1.1 Update the `react_native_expo` profile in `src/appgraph/build/tech_profiles.py` for Expo Router and feature modules (drop "one screen, no router"; allow `@react-native-community/datetimepicker`); verify the repo's tests pass (`pytest`) and the profile text names `src/app/` routes
- [x] 1.2 Split `apps/todo-sql/blueprint/mobile/app.graph.yaml` into an entry graph with `parts:` `shell`, `auth` and `tasks`, with `api.ts` split into `http.ts`, `authApi.ts`, `tasksApi.ts`; behavior unchanged; verify `appgraph validate apps/todo-sql/blueprint/main.graph.yaml` passes and `appgraph order` lists every node

## 2. Regenerate slice 1 from the blueprint

- [x] 2.1 `appgraph build` the mobile component into a redirect folder with the existing 35 tests as the suite; verify tests and type check pass there, copy it over `apps/todo-sql/mobile/`, and verify `npm test` and `npm run build` pass in place (record any framework fix this needed)

## 3. New behavior: blueprint and tests first

- [x] 3.1 Add to `tasks.graph.yaml`: the labels module, `updateTask` and the list `q`/`status` parameters, the `task/[id]` edit screen, and the list screen's search, filter, priority and overdue display, each with a contract and the `PATCH /tasks/{id}` and `GET /tasks` call contracts; verify `appgraph validate` passes
- [x] 3.2 Write the tests for every scenario in the spec delta (API client, labels, edit screen, list search and filter, overdue with a fixed date) and update the slice-1 list tests for "done hidden by default"; verify they fail against the slice-1 code for the right reasons

## 4. Generate and check

- [x] 4.1 `appgraph build` again; verify all tests and the type check pass in the redirect folder, then in place after copying
- [x] 4.2 Confirm the date picker loads in Expo Go SDK 58 (verified on the phone in 5.2); if it does not, change the due-date node's contract to a validated `YYYY-MM-DD` field and rebuild

## 5. Docs and phone check

- [x] 5.1 Update `apps/todo-sql/mobile/README.md` (new steps in the test table; how the app is generated from the blueprint) and the roadmap in `docs/DEV/readme-todo-sql.md` §2.8; verify the documented commands run as written
- [x] 5.2 Run the backend and the app on the Samsung phone: edit each field, clear a due date, search, filter, show done, edit a task deleted on the web; verify each behaves as the spec says

## Workflow follow-up

- Archive the change after the phone check passes.
