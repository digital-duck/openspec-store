# Design

- `input()` is defined in the kernel's user namespace by a startup cell (`NO_STDIN_CELL`), not patched into `builtins`: ipykernel installs its own `input` into the builtins for every cell, so a builtins patch does not last. `allow_stdin=False` on `kc.execute` is the backstop (it would give `StdinNotImplementedError`).
- EOFError, not a new error: the shipped recipes (`chat`) already catch `EOFError` and take their "no input" branch, which is what a closed stdin gives under `backend: subprocess`.
- Tests: a stub `ddgs` first on `PYTHONPATH` (an autouse fixture; kernels inherit the environment when they start). `heartbeat` gets `interval_seconds=0, max_cycles=2` for both runs, so the comparison still checks the same behaviour in the original and the v2 recipe.

## Result
Full offline suite: 1996 passed, 6 skipped, 0 failed in 7:23 (was 17:48). `test_cookbook_pocketflow_v2.py`: about 74 s (was about 10 min).
