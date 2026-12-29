# change-board Specification

## Purpose

Shows the open changes of every registered repo on one board, by how far each has come, so the developer can see what needs attention and open it in the Console.

## Requirements

### Requirement: Changes are shown by stage
The board SHALL show each open change of every registered repo in one of four columns, by its tasks: Planning (no tasks), Ready to apply (none ticked), In progress (some ticked) and Complete (all ticked). Each column SHALL show its number of changes.

#### Scenario: No tasks yet [change-board.1]
- **WHEN** a change has no `tasks.md`, or one without a task
- **THEN** it is in Planning
- **TEST** `tests/test_board.py: test_stage`
- **TEST** `tests/test_board.py: test_a_change_with_no_task_is_in_planning`
- **TEST** `tests/test_ui_board.py: test_each_stage_has_its_column_and_count`

#### Scenario: Nothing ticked [change-board.2]
- **WHEN** a change has 6 tasks and none is ticked
- **THEN** it is in Ready to apply
- **TEST** `tests/test_board.py: test_stage`
- **TEST** `tests/test_ui_board.py: test_each_stage_has_its_column_and_count`

#### Scenario: Some ticked [change-board.3]
- **WHEN** 4 of a change's 11 tasks are ticked
- **THEN** it is in In progress
- **TEST** `tests/test_board.py: test_stage`
- **TEST** `tests/test_ui_board.py: test_each_stage_has_its_column_and_count`

#### Scenario: All ticked [change-board.4]
- **WHEN** all of a change's tasks are ticked and it is not archived
- **THEN** it is in Complete
- **TEST** `tests/test_board.py: test_stage`
- **TEST** `tests/test_ui_board.py: test_each_stage_has_its_column_and_count`

#### Scenario: Planned only [change-board.5]
- **WHEN** a change is named in `milestones.yaml` but has not been created
- **THEN** it is not on the board
- **TEST** `tests/test_board.py: test_a_planned_change_is_not_on_the_board`

### Requirement: A card sums up its change
A card SHALL show the repo, the change name, the start of the proposal's "Why" as plain text when there is one, and the ticked and total tasks when there are tasks.

#### Scenario: Change with a proposal and tasks [change-board.6]
- **WHEN** a change has a proposal with a "Why" section and 5 of 8 tasks ticked
- **THEN** its card shows the start of that text and 5/8 tasks
- **TEST** `tests/test_ui_board.py: test_a_card_shows_repo_summary_and_progress_or_artifacts`
- **TEST** `tests/test_board.py: test_summary`

#### Scenario: No proposal [change-board.7]
- **WHEN** a change has no proposal
- **THEN** its card shows no summary and no error
- **TEST** `tests/test_board.py: test_a_change_without_a_proposal_has_no_summary`

#### Scenario: Markup in a proposal [change-board.8]
- **WHEN** the "Why" text holds HTML or markdown
- **THEN** the card shows it as text and nothing in it takes effect
- **TEST** `tests/test_board.py: test_summary`
- **TEST** `tests/test_ui_board.py: test_text_of_a_proposal_is_never_markup`

### Requirement: A change in Planning shows what to write next
A card in Planning SHALL show the artifacts of the change's workflow as written, skipped, next or waiting, as the `openspec` command reports them.

#### Scenario: New change [change-board.9]
- **WHEN** a change of the default workflow has no artifact yet
- **THEN** its card shows Proposal as next and Specs, Design and Tasks as waiting
- **TEST** `tests/test_board.py: test_artifacts_say_what_is_next`
- **TEST** `tests/test_ui_board.py: test_a_card_shows_repo_summary_and_progress_or_artifacts`

#### Scenario: The command cannot say [change-board.10]
- **WHEN** the `openspec` command is missing or fails for a change
- **THEN** the card is shown without the artifacts, and the rest of the board is unaffected
- **TEST** `tests/test_board.py: test_without_an_answer_the_card_is_shown_without_artifacts`

### Requirement: Cards show where the agent is
A card SHALL be marked while a turn of this engine runs for its change, and SHALL be marked differently while that turn waits for the developer's answer. A turn with no change selected SHALL be shown above the columns with its repo.

#### Scenario: Running [change-board.11]
- **WHEN** the agent works on a change
- **THEN** its card says the agent is running
- **TEST** `tests/test_board.py: test_a_working_turn_marks_its_card_as_running`
- **TEST** `tests/test_ui_board.py: test_a_card_says_that_the_agent_waits_or_runs`

#### Scenario: Waiting [change-board.12]
- **WHEN** the agent asked for a permission or put a question in that turn
- **THEN** the card says it waits for the developer's answer
- **TEST** `tests/test_board.py: test_a_waiting_turn_marks_its_card_until_it_ends`
- **TEST** `tests/test_board.py: test_a_question_marks_its_card_as_waiting`
- **TEST** `tests/test_ui_board.py: test_a_card_says_that_the_agent_waits_or_runs`

#### Scenario: Turn ended [change-board.13]
- **WHEN** the turn ends
- **THEN** the mark is gone at the board's next check
- **TEST** `tests/test_board.py: test_a_waiting_turn_marks_its_card_until_it_ends`
- **TEST** `tests/test_ui_board.py: test_a_card_says_that_the_agent_waits_or_runs`

#### Scenario: No change selected [change-board.14]
- **WHEN** a turn runs for a repo with no change selected
- **THEN** a line above the columns names the repo and links to it in the Console
- **TEST** `tests/test_board.py: test_a_turn_without_a_change_is_listed_apart`
- **TEST** `tests/test_ui_board.py: test_a_turn_without_a_change_is_a_line_above_the_columns`

### Requirement: The board shows the roadmap files, kept fresh
The board SHALL show what the repos' roadmap files say. Before showing them the engine SHALL refresh the roadmap file of each repo that has none or whose specs, changes or milestones changed since it was written, and SHALL leave the others untouched.

#### Scenario: Out of date [change-board.15]
- **WHEN** a task was ticked by hand after the roadmap file was written and the board is opened
- **THEN** the roadmap file is refreshed and the card shows the new count
- **TEST** `tests/test_board.py: test_each_kind_of_edit_causes_one_refresh`

#### Scenario: Up to date [change-board.16]
- **WHEN** nothing changed in a repo since its roadmap file was written
- **THEN** its file is not rewritten
- **TEST** `tests/test_board.py: test_a_missing_roadmap_is_generated_and_then_left_alone`
- **TEST** `tests/test_board.py: test_after_a_restart_only_an_out_of_date_roadmap_is_refreshed`

#### Scenario: Change archived [change-board.17]
- **WHEN** a change was moved to the archive outside the Console
- **THEN** it is gone from the four columns after the board's next check
- **TEST** `tests/test_board.py: test_each_kind_of_edit_causes_one_refresh`

#### Scenario: Console agrees [change-board.18]
- **WHEN** a card is opened in the Console
- **THEN** the change is listed there with the same task count
- **TEST** `tests/test_ui_board.py: test_a_card_opens_its_change_when_the_console_showed_another_repo`

### Requirement: An open board follows the work
While the board is open it SHALL check for changes at least every 15 seconds without a click, keeping the repo, search, sort and Archived choices.

#### Scenario: Agent ticks a task [change-board.19]
- **WHEN** a task is ticked while the board is open
- **THEN** the card shows the new count, or moves to its new column, within 15 seconds and the choices made on the page stay
- **TEST** `tests/test_ui_board.py: test_a_check_shows_new_progress_and_keeps_the_choices`
- **TEST** `tests/test_ui_board.py: test_the_board_checks_by_itself_often_enough`

### Requirement: One repo's trouble does not hide the others
When a repo cannot be read or its roadmap cannot be refreshed, the board SHALL name the repo and the reason, SHALL show that repo's last roadmap when there is one, and SHALL show all other repos as usual.

#### Scenario: Invalid plan file [change-board.20]
- **WHEN** a repo's `milestones.yaml` is invalid
- **THEN** the board names the repo with the reason, shows its cards from the last roadmap file, and shows every other repo
- **TEST** `tests/test_board.py: test_one_repos_trouble_does_not_hide_the_others`
- **TEST** `tests/test_board.py: test_a_failed_refresh_is_not_repeated_until_a_file_changes`
- **TEST** `tests/test_ui_board.py: test_a_repo_in_trouble_is_named_and_the_rest_is_shown`

#### Scenario: Not tried again without a change [change-board.21]
- **WHEN** a refresh failed and none of that repo's files changed
- **THEN** the next check does not run it again and still shows the reason
- **TEST** `tests/test_board.py: test_a_failed_refresh_is_not_repeated_until_a_file_changes`

#### Scenario: Engine unreachable [change-board.22]
- **WHEN** the engine cannot be reached
- **THEN** the page shows a clear error and does not crash
- **TEST** `tests/test_ui_board.py: test_an_unreachable_engine_is_an_error_not_a_crash`

### Requirement: The board can be narrowed and ordered
The board SHALL offer one choice per repo that has changes on it, with its number, beside All; a search over change name, repo and summary; and sorting by name or by progress, either way. With several stores it SHALL also offer a store choice, whose repos are shown. The column numbers SHALL count the cards shown.

#### Scenario: Store choice at first [change-board.23]
- **WHEN** the board opens and there are several stores
- **THEN** the store choice lists each store and All, with `openspec-store` first and picked when it is a store, otherwise All is picked; the repo choices and cards are those of the picked store
- **TEST** `tests/test_ui_board.py: test_the_store_choice_opens_on_openspec_store`
- **TEST** `tests/test_ui_board.py: test_without_openspec_store_the_choice_opens_on_all`

#### Scenario: Another store or All [change-board.24]
- **WHEN** the user picks another store, or All
- **THEN** the repo choices, their numbers and the cards are those of that store, or of every store
- **TEST** `tests/test_ui_board.py: test_picking_another_store_or_all`

#### Scenario: One store only [change-board.25]
- **WHEN** there is only one store
- **THEN** no store choice is shown
- **TEST** `tests/test_ui_board.py: test_one_store_has_no_store_choice`

#### Scenario: Clear [change-board.26]
- **WHEN** the user presses Clear
- **THEN** the search is empty, the sort is the first one and the store is the one the board opens on; the repo choice and the Archived switch stay as they were
- **TEST** `tests/test_ui_board.py: test_clear_empties_the_search_and_puts_store_and_sort_back`

#### Scenario: One repo [change-board.27]
- **WHEN** the user picks a repo
- **THEN** only its cards are shown and the column numbers follow
- **TEST** `tests/test_ui_board.py: test_picking_a_repo`

#### Scenario: Search [change-board.28]
- **WHEN** the user searches for a word in a change's name, repo or summary, in any case
- **THEN** only matching cards are shown
- **TEST** `tests/test_ui_board.py: test_search_covers_name_repo_and_summary`

#### Scenario: Nothing matches [change-board.29]
- **WHEN** no change matches
- **THEN** the board says so instead of showing four empty columns
- **TEST** `tests/test_ui_board.py: test_nothing_matches`

### Requirement: Archived changes are shown on request
The board SHALL offer an Archived switch, off at first, that lists the archived changes with their archive date, newest first and at most 30, and says how many there are in all.

#### Scenario: Switched on [change-board.30]
- **WHEN** 110 changes are archived and the user turns Archived on
- **THEN** the 30 newest are listed and the page says 30 of 110 are shown
- **TEST** `tests/test_ui_board.py: test_archived_changes_are_listed_on_request_newest_first`

### Requirement: A card opens its change in the Console
A card's name SHALL open that change in the Console's Changes view, whichever repo the Console showed before.

#### Scenario: Another repo was open [change-board.31]
- **WHEN** the Console last showed repo A and the user opens a card of repo B
- **THEN** the Console shows repo B with that change selected
- **TEST** `tests/test_ui_board.py: test_a_card_opens_its_change_when_the_console_showed_another_repo`

### Requirement: The board is the first page
The page menu SHALL list OpenSpec, Console, Chat Log and Settings in that order at one level, and the board SHALL open first. An address without a page that names a repo SHALL open the Console with everything the address names.

#### Scenario: Plain address [change-board.32]
- **WHEN** the user opens the app without a page or repo in the address
- **THEN** the board is shown
- **TEST** `tests/test_ui_board.py: test_the_board_opens_first`

#### Scenario: Old Console bookmark [change-board.33]
- **WHEN** the user opens `/?repo=ui&view=changes&item=add-x`
- **THEN** the Console shows change `add-x` of `ui`
- **TEST** `tests/test_ui_board.py: test_an_old_console_bookmark_opens_the_console`

#### Scenario: Back to the board [change-board.34]
- **WHEN** the user picks OpenSpec in the menu while the Console shows a repo
- **THEN** the board is shown
- **TEST** `tests/test_ui_board.py: test_the_menu_goes_back_to_the_board_from_a_repo`
