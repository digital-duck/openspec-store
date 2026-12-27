# Proposal

## Why

A Claude CLI "5-hour limit" message was not recognised as a usage limit: the classifier is a hardcoded keyword list, the SPL bridge discards the structured error type, and `spl3 run` prints a 60-line traceback. A batch driver then scraped stdout for exact phrases, missed them, and kept launching jobs that failed identically.

## What Changes

- dd-llm gains a data-driven limit classifier: weighted signal families (multilingual regexes, HTTP status, error types) in a YAML file, scored against a configurable consensus threshold, layered default -> user -> env -> per-provider.
- The classifier also extracts a retry-after hint (e.g. "resets 8:50am (America/New_York)").
- `DDLLMBridge` maps dd-llm `error_type` to typed SPL exceptions (`ModelOverloaded`, `ModelUnavailable`, timeout) and carries the retry hint, instead of a bare `RuntimeError`.
- `spl3 run` reports a limit/unavailable failure in one line and exits with a dedicated code (75); the traceback is shown only with `--verbose`.
- Follow-up (other repos): cb_biology `batch_generate.py` aborts on the exit code rather than scraping stdout.

## Capabilities

### New Capabilities
- `llm-limit-handling`: how usage/rate limits and provider unavailability are classified, surfaced as typed errors, and reported by the CLI.

### Modified Capabilities

## Impact

- `dd-llm`: `dd_llm/adapters/claude_cli.py`, new classifier module and packaged `limit_markers.yaml`.
- SPL.py: `spl/adapters/dd_llm_bridge.py`, `spl3/cli/run_cmd.py`, exception types in `spl/executor.py`, tests.
- cb_biology: `scripts/batch_generate.py` (follow-up, separate repo).
- No breaking change to `.spl` files; `EXCEPTION WHEN ModelOverloaded` starts matching real limits.
