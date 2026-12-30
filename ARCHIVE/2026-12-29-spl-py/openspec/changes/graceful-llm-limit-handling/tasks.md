# Tasks

## 1. dd-llm limit classifier (repo: dd-llm; user-approved)

- [x] 1.1 Add `dd_llm/limits.py` and packaged `data/limit_markers.yaml` (signals, threshold, reset_time, providers); verify `pytest` unit tests for 5-hour, 4-hour, non-English, below-threshold and success-content cases pass
- [x] 1.2 Implement layered config loading with safe fallback on bad files/regex; verify tests for layer order, per-provider threshold and bad-regex warning pass
- [x] 1.3 Parse retry-after hints; verify test for "resets 8:50am (America/New_York)"
- [x] 1.4 Use the classifier in `claude_cli.py` (replace `_LIMIT_MARKERS`) and add `python -m dd_llm.limits` explain output; verify the real message from the failing run classifies as `ModelOverloaded` and the explain command prints per-signal hits

## 2. SPL.py bridge and CLI

- [x] 2.1 Add optional `score`/`retry_after` to `ModelOverloaded`/`ModelUnavailable` and map `error_type` in `DDLLMBridge.generate`; verify `tests/` bridge test with a fake failing adapter raises the typed exceptions and falls back to `RuntimeError`
- [x] 2.2 Catch the two types in `spl3/cli/run_cmd.py`: one-line stderr, exit 75, traceback only with `--verbose`; verify a CLI test with the echo/fake adapter checks exit code, message and `--verbose`
- [x] 2.3 Regenerate `tests/data/spl3_cli_surface.json` if the surface changed; verify `pytest tests/test_cli_surface.py` passes
- [x] 2.4 Verify `EXCEPTION WHEN ModelOverloaded` catches a bridged limit in a test workflow; run `pytest tests/`

## 3. Follow-up in cb_biology (separate repo; ask before editing)

- [ ] 3.1 Make `batch_generate.py` abort on exit 75 instead of scraping stdout, keeping the scrape as fallback; verify with a stubbed `spl3` returning 75
