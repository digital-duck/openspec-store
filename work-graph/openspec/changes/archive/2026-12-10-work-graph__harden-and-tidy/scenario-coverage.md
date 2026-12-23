# Scenario coverage (task 3.1)

Each scenario in the three delta specs, with the test that covers it. "new" means written in this change.

## build-pipeline

| Scenario | Test |
|---|---|
| Every knowledge node is owned | `tests/test_pipeline.py::test_every_node_is_owned_including_the_stubs_graphify_adds_for_unresolved_imports` (new) |
| Process nodes do not skew clusters | `tests/test_pipeline.py::test_stage_and_project_nodes_are_left_out_of_the_communities` (new) |
| Unknown stage tag | `tests/test_pipeline.py::test_an_unknown_stage_tag_is_dropped_and_reported` (new) |
| Reference to a missing document | `tests/test_pipeline.py::test_multi_area_workspace_gaps` (the `REQ-099` warning) |
| GraphLang error catalogue unreadable | `tests/test_graflang_processor.py::test_an_unreadable_error_catalogue_is_a_warning_and_the_build_completes` (new) |
| YAML and JSON cannot be compared | `tests/test_domains.py::test_a_yaml_file_that_cannot_be_compared_says_why` (new) |

## gap-analysis

| Scenario | Test |
|---|---|
| Requirement with no test | `tests/test_pipeline.py::test_multi_area_workspace_gaps` ("spec has no test", REQ-003) |
| Domain nodes outside any pack | `tests/test_pipeline.py::test_nodes_of_an_area_outside_the_workspace_never_yield_gaps` (new) |
| LLM-extracted item | `tests/test_pipeline.py::test_llm_items_area_prompt_cache_and_gap_exemption` |

The requirement "Expectations can be narrowed" (`exclude`, `min_symbols`) is covered by
`tests/test_pipeline.py::test_gap_filters_skip_trivial_files`.

## area-packs

| Scenario | Test |
|---|---|
| User pack overrides a built-in | `tests/test_areas.py::test_a_pack_in_the_custom_folder_wins_over_the_built_in_one` (new) |
| Unknown area | `tests/test_areas.py::test_an_unknown_area_name_lists_the_available_ones` (new) |
| Old name | `tests/test_areas.py::test_a_legacy_area_name_warns_once_however_often_it_is_used` (new); loading of each old name: `test_the_old_pack_names_load_develop` |
| Unknown stage in an expectation | `Area.load`: `tests/test_areas.py::test_loading_a_pack_with_an_unknown_stage_in_an_expectation_raises_naming_pack_and_stage` (new); `validate_pack`: `test_validate_pack_reports_every_problem` |
| Default stage | `tests/test_areas.py::test_classify_multi_tag_and_default` |

## Finding

The first draft of "Every node is owned" said every node has a `project` and an `area`. The `stage:*` and `process:*`
nodes have no project, by design. The spec was corrected to say "knowledge node" and to name the exceptions; the code
was right.
