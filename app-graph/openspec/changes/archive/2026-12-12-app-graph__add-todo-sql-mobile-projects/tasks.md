# Tasks

## 1. Framework check

- [x] 1.1 Confirm `@react-navigation/bottom-tabs` is installed with Expo Router in `apps/todo-sql/mobile` and a throwaway test renders a `Tabs` layout with `tabBarAccessibilityLabel` under `renderRouter`; verify the tab labels are found by `getByLabelText` and delete the spike afterwards

## 2. Blueprint and tests first

- [x] 2.1 Blueprint, shell part: change `app_layout`'s exact routes (`(tabs)`, `task/[id]`, `project/[id]`, `project/new`, `sign-in`), add `tabs_layout` (`src/app/(tabs)/_layout.tsx`, tabs Tasks and Projects) and `screen_header` (heading and Sign out); move `tasks_screen` to `src/app/(tabs)/index.tsx` and use the header; verify `appgraph validate apps/todo-sql/blueprint/main.graph.yaml` passes
- [x] 2.2 Blueprint, new `projects` part (entry `parts:` updated): `projects_api`, `progress_bar`, `project_form`, `projects_screen`, `project_detail_screen`, `project_new_screen` with contracts that state every visible text, role, label and route, and the call contracts for `/projects` and `/reports/projects`; verify `appgraph validate` passes and `appgraph order` lists the new nodes after `labels`
- [x] 2.3 Write the tests for every scenario of `mobile-navigation` and `mobile-projects` (tabs, back, sign out per tab; list, progress, filters, view, create, edit by role, delete) and update the tasks tests for the header and tab; verify the new ones fail against the current code for the right reasons

## 3. Generate and check

- [x] 3.1 `appgraph build` into a scratch folder with the scaffold copied in; verify all tests and the type check pass there, copy over `apps/todo-sql/mobile/src`, then verify `npm test` and `npm run build` pass in place; record any framework fix this needed in design.md

## 4. Docs and phone check

- [x] 4.1 Update `apps/todo-sql/mobile/README.md` (phone test steps for tabs and projects, layout table) and the roadmap in `docs/DEV/readme-todo-sql.md` section 2.8; verify the documented commands run as written
- [x] 4.2 Run the backend and the app on the Samsung phone: switch tabs, back from a detail, sign out from each tab, list, search and filter projects, create, edit and delete a project as owner, check a viewer or member sees no Edit or Delete; verify each behaves as the specs say

## Workflow follow-up

- Archive the change after the phone check passes. Next slices: project tasks, then members and milestones, notes, contacts.
