## 1. Shared blocks
- [x] 1.1 Add `task_blocks.graph.yaml` (`task_row`, `task_core_fields`, `task_filters`); move the personal `tasks_screen` and `task_edit_screen` onto them, and give `task_edit_screen` the Move to project control and `tasks_api` `moveTaskToProject`; validate and order
- [x] 1.2 Tests first for the blocks; the 72 personal-task tests must stay green unchanged
- [x] 1.3 Build, copy in, run Jest and `tsc`; phone steps 1-16 still pass
## 2. Project tasks blueprint
- [x] 2.1 Add `project_tasks.graph.yaml` (`project_tasks_api`, `project_tasks_screen`, `project_task_screen`) and the `function.calls`; add the three routes to `app_layout` and the Tasks button to `project_detail_screen`; validate and order
- [x] 2.2 Write the tests first for the API module, the list screen, the edit screen and the new button and routes
## 3. Build
- [x] 3.1 Build from the blueprint in a scratch folder, copy in, run Jest and `tsc`
## 4. Docs and check
- [x] 4.1 README phone steps 32-3x, roadmap, findings in design.md
- [x] 4.2 Phone check
