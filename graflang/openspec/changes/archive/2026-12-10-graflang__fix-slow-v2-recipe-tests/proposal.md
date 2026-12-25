# Proposal

## Why

Four tests in `tests/test_cookbook_pocketflow_v2.py` took about 2 minutes each (`heartbeat`, `chat`, `cli_hitl`, `lead_generation`), and `deep_research` and `supervisor` about 50 s, making the offline suite 17:48 long:

- `chat` and `cli_hitl`: `input()` in a kernel node waits for stdin nobody can answer, until the node timeout (60 s). A real run hangs the same way.
- `heartbeat`: sleeps `interval_seconds` (60 s) between cycles, in the original and in the v2 recipe.
- `lead_generation`, `deep_research`, `supervisor`: `web_search` made live DuckDuckGo calls inside an offline test (slow, and the answer varies per run).

## What Changes

- A kernel node's `input()` raises `EOFError` at once, like the closed stdin of a `subprocess` node; the kernel client no longer allows stdin.
- The v2 comparison test gives `heartbeat` short inputs, and puts a stub `ddgs` (`tests/stubs/ddgs.py`) on the kernel's path.

## Capabilities

### New Capabilities
- `graflang/kernel-stdin`: how a kernel node behaves when its code reads from the terminal.

### Modified Capabilities
- `graflang/repo-integrity`: the offline suite makes no live network calls.

## Out of scope

Giving kernel nodes a way to receive interactive input (the `DECISION` node is the person-in-the-loop node).

## Impact

`graphlang/grafr/kernel.py`, `tests/test_cookbook_pocketflow_v2.py`, `tests/test_solve_backends.py`, new `tests/stubs/ddgs.py`.
