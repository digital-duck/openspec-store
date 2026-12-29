# Test evidence: add-dashboard-page

Repo `ui`, 2026-12-29, code at commit efbac30, with uncommitted changes.

Links only: no test was run, and a citation does not prove that a test checks its scenario. Sample them.

37 scenarios: 34 covered, 0 manual, 3 gaps.

| ID | Scenario | Result | Evidence and problems |
|---|---|---|---|
| change-board.1 | change-board / No tasks yet | covered | `tests/test_board.py: test_stage`; `tests/test_board.py: test_a_change_with_no_task_is_in_planning`; `tests/test_ui_board.py: test_each_stage_has_its_column_and_count` |
| change-board.2 | change-board / Nothing ticked | covered | `tests/test_board.py: test_stage`; `tests/test_ui_board.py: test_each_stage_has_its_column_and_count` |
| change-board.3 | change-board / Some ticked | covered | `tests/test_board.py: test_stage`; `tests/test_ui_board.py: test_each_stage_has_its_column_and_count` |
| change-board.4 | change-board / All ticked | covered | `tests/test_board.py: test_stage`; `tests/test_ui_board.py: test_each_stage_has_its_column_and_count` |
| change-board.5 | change-board / Planned only | covered | `tests/test_board.py: test_a_planned_change_is_not_on_the_board` |
| change-board.6 | change-board / Change with a proposal and tasks | covered | `tests/test_ui_board.py: test_a_card_shows_repo_summary_and_progress_or_artifacts`; `tests/test_board.py: test_summary` |
| change-board.7 | change-board / No proposal | covered | `tests/test_board.py: test_a_change_without_a_proposal_has_no_summary` |
| change-board.8 | change-board / Markup in a proposal | covered | `tests/test_board.py: test_summary`; `tests/test_ui_board.py: test_text_of_a_proposal_is_never_markup` |
| change-board.9 | change-board / New change | covered | `tests/test_board.py: test_artifacts_say_what_is_next`; `tests/test_ui_board.py: test_a_card_shows_repo_summary_and_progress_or_artifacts` |
| change-board.10 | change-board / The command cannot say | covered | `tests/test_board.py: test_without_an_answer_the_card_is_shown_without_artifacts` |
| change-board.11 | change-board / Running | covered | `tests/test_board.py: test_a_working_turn_marks_its_card_as_running`; `tests/test_ui_board.py: test_a_card_says_that_the_agent_waits_or_runs` |
| change-board.12 | change-board / Waiting | covered | `tests/test_board.py: test_a_waiting_turn_marks_its_card_until_it_ends`; `tests/test_board.py: test_a_question_marks_its_card_as_waiting`; `tests/test_ui_board.py: test_a_card_says_that_the_agent_waits_or_runs` |
| change-board.13 | change-board / Turn ended | covered | `tests/test_board.py: test_a_waiting_turn_marks_its_card_until_it_ends`; `tests/test_ui_board.py: test_a_card_says_that_the_agent_waits_or_runs` |
| change-board.14 | change-board / No change selected | covered | `tests/test_board.py: test_a_turn_without_a_change_is_listed_apart`; `tests/test_ui_board.py: test_a_turn_without_a_change_is_a_line_above_the_columns` |
| change-board.15 | change-board / Out of date | covered | `tests/test_board.py: test_each_kind_of_edit_causes_one_refresh` |
| change-board.16 | change-board / Up to date | covered | `tests/test_board.py: test_a_missing_roadmap_is_generated_and_then_left_alone`; `tests/test_board.py: test_after_a_restart_only_an_out_of_date_roadmap_is_refreshed` |
| change-board.17 | change-board / Change archived | covered | `tests/test_board.py: test_each_kind_of_edit_causes_one_refresh` |
| change-board.18 | change-board / Console agrees | covered | `tests/test_ui_board.py: test_a_card_opens_its_change_when_the_console_showed_another_repo` |
| change-board.19 | change-board / Agent ticks a task | covered | `tests/test_ui_board.py: test_a_check_shows_new_progress_and_keeps_the_choices`; `tests/test_ui_board.py: test_the_board_checks_by_itself_often_enough` |
| change-board.20 | change-board / Invalid plan file | covered | `tests/test_board.py: test_one_repos_trouble_does_not_hide_the_others`; `tests/test_board.py: test_a_failed_refresh_is_not_repeated_until_a_file_changes`; `tests/test_ui_board.py: test_a_repo_in_trouble_is_named_and_the_rest_is_shown` |
| change-board.21 | change-board / Not tried again without a change | covered | `tests/test_board.py: test_a_failed_refresh_is_not_repeated_until_a_file_changes` |
| change-board.22 | change-board / Engine unreachable | covered | `tests/test_ui_board.py: test_an_unreachable_engine_is_an_error_not_a_crash` |
| change-board.23 | change-board / Store choice at first | covered | `tests/test_ui_board.py: test_the_store_choice_opens_on_openspec_store`; `tests/test_ui_board.py: test_without_openspec_store_the_choice_opens_on_all` |
| change-board.24 | change-board / Another store or All | covered | `tests/test_ui_board.py: test_picking_another_store_or_all` |
| change-board.25 | change-board / One store only | covered | `tests/test_ui_board.py: test_one_store_has_no_store_choice` |
| change-board.26 | change-board / Clear | covered | `tests/test_ui_board.py: test_clear_empties_the_search_and_puts_store_and_sort_back` |
| change-board.27 | change-board / One repo | covered | `tests/test_ui_board.py: test_picking_a_repo` |
| change-board.28 | change-board / Search | covered | `tests/test_ui_board.py: test_search_covers_name_repo_and_summary` |
| change-board.29 | change-board / Nothing matches | covered | `tests/test_ui_board.py: test_nothing_matches` |
| change-board.30 | change-board / Switched on | covered | `tests/test_ui_board.py: test_archived_changes_are_listed_on_request_newest_first` |
| change-board.31 | change-board / Another repo was open | covered | `tests/test_ui_board.py: test_a_card_opens_its_change_when_the_console_showed_another_repo` |
| change-board.32 | change-board / Plain address | covered | `tests/test_ui_board.py: test_the_board_opens_first` |
| change-board.33 | change-board / Old Console bookmark | covered | `tests/test_ui_board.py: test_an_old_console_bookmark_opens_the_console` |
| change-board.34 | change-board / Back to the board | covered | `tests/test_ui_board.py: test_the_menu_goes_back_to_the_board_from_a_repo` |
| - | roadmap-page / Change newer than the roadmap | gap | no ID |
| - | roadmap-page / After Refresh | gap | no ID |
| - | roadmap-page / Another repo picked | gap | no ID |
