# Tasks

## 1. Kernel
- [x] 1.1 `input()` in a kernel node raises `EOFError` at once; verify `chat` takes its exit branch and `cli_hitl` returns in under a second
- [x] 1.2 Regression test in `tests/test_solve_backends.py`; verify it passes in under 30 s

## 2. Tests
- [x] 2.1 Stub `ddgs` and short `heartbeat` inputs in `tests/test_cookbook_pocketflow_v2.py`; verify all 42 comparisons pass, none over 9 s
- [x] 2.2 Run the full offline suite; verify 0 failures and a clean `git status`
