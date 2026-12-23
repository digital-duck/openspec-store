# Coverage baseline

Command: `python -m pytest -q --cov=src/workgraph --cov-report=json:<file>` over the whole suite, UI tests included.
Result: 176 passed, 4 failed (the senior-watcher four, out of scope). Total 3205 of 3543 statements, 90.5%.

## Before

| Module | Statements | Covered | Missing lines |
|---|---|---|---|
| claude_code.py | 171 | 90.1% | 31,32,52,65,73,93,94,95,101,120,121,126,129,130,140,141,162 |
| claude_import.py | 172 | 86.0% | 47,48,64,65,84,85,104,107,108,111,112,138,154,156,169,170,184,185,187,204,205,206,207,209 |
| cli/build.py | 71 | 77.5% | 31,47,48,49,50,51,52,57,58,59,60,61,63,64,65,66 |
| cli/explore.py | 127 | 81.1% | 28,29,33,51,52,53,54,111,116,117,118,119,120,121,122,123,124,125,126,127,140,146,147,150 |
| processors.py | 377 | 86.2% | 34,35,43,64,65,122,123,146,147,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,212,216,217,265,266,267,268,269,270,348,349,350,360,361,398,405,456,457,462,463,464,466,467,479,518 |
| refs.py | 133 | 84.2% | 59,61,62,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,98,133 |
| schema.py | 81 | 87.7% | 61,72,74,81,83,89,90,105,111,112 |
| sources.py | 38 | 84.2% | 27,28,29,30,34,48 |
| syncing.py | 311 | 85.5% | 97,98,100,101,122,133,134,135,136,173,174,175,176,177,198,204,221,248,260,261,262,263,264,294,298,302,311,320,328,329,330,331,332,350,353,356,381,382,383,384,385,386,387,388,389 |
| viz.py | 42 | 90.5% | 89,90,95,96 |

## After

Same command. Result: 273 passed, 4 failed (the same senior-watcher four), 1 xfailed (strict, see "Found by a test"). Total 3423 of 3543 statements, 96.6%.
The baseline's "176 passed" counts the 4 UI tests, which tasks.md's earlier "172" left out.

| Module | Statements | Covered | Missing lines |
|---|---|---|---|
| claude_code.py | 171 | 100.0% |  |
| claude_import.py | 172 | 100.0% |  |
| cli/build.py | 71 | 100.0% |  |
| cli/explore.py | 127 | 100.0% |  |
| processors.py | 377 | 100.0% |  |
| refs.py | 133 | 100.0% |  |
| schema.py | 81 | 100.0% |  |
| sources.py | 38 | 100.0% |  |
| syncing.py | 311 | 99.7% | 298 |
| viz.py | 42 | 100.0% |  |

Targets (proposal.md): 95% each, 92% for processors.py and syncing.py. All ten are met.

## Left uncovered

- `syncing.py` 298: the second check in `_safe_extract` (a member that resolves outside the folder). Every way to reach it is already refused by the first loop (absolute path, `..`, links), so it is a second line of defence that cannot be triggered without a different archive reader.

## Found by a test

- `processors.py::p_arch`: a layer node that is not a mapping (`nodes: ["text", {id: ok}]`) makes GraphLang's `arch2mmd.validate` raise `AttributeError`, and `p_arch` does not catch it, so one malformed `*.arch.yaml` aborts the whole build instead of giving a warning. Recorded as `tests/test_processors.py::test_a_layer_node_that_is_not_a_mapping_is_a_warning_not_a_crash` (`xfail(strict=True)`). Fix in a follow-up change: wrap the validate call in `p_arch` and warn.

## Where the tests went

Design decision 3 said new files only where no home exists. Three were needed: `tests/test_sources.py`, `tests/test_cli_reports.py` and `tests/test_processors.py` (the processor branches that are not the model passes, which went into `tests/test_pipeline.py`). The rest are additions to the file that already tests the module.
