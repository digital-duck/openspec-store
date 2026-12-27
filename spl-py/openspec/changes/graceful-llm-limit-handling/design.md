# Design

## Context

Provider behaviour lives in dd-llm; SPL.py only bridges it (`spl/adapters/dd_llm_bridge.py`). dd-llm's `claude_cli` adapter already tags limit failures `error_type="ModelOverloaded"` via `_LIMIT_MARKERS`, but the bridge drops the type. See proposal.md - Why.

## Goals / Non-Goals

**Goals:** configurable, multilingual, explainable limit detection in dd-llm; typed exceptions in SPL; quiet CLI failure with a stable exit code.

**Non-Goals:** waiting/resuming until reset (deferred; `retry_after` enables it later); changing non-limit error handling; classifier use by non-dd-llm adapters (`echo`, `liquid`, `snap` have no external limits).

## Decisions

- **Classifier in dd-llm** (`dd_llm/limits.py` + `dd_llm/data/limit_markers.yaml`). One copy of the rules. Alternative: duplicate in SPL.py - rejected.
- **Signal families, not flat keywords.** One message matches one phrasing, so "60% of markers" is unreachable on flat lists. Score = hit weight / total weight vs `threshold` (default 0.60). Structured signals (HTTP 429, error types) carry higher weight.
- **Layering:** packaged default < `~/.dd-llm/limit_markers.yaml` < `$DD_LLM_LIMIT_MARKERS` < `providers:` overrides. Invalid layers are skipped with a warning.
- **Bridge maps `error_type`:** `ModelOverloaded` -> `ModelOverloaded`, `FileNotFoundError`/`ModelUnavailable` -> `ModelUnavailable`, other -> `RuntimeError` as today. Exceptions get optional `score` and `retry_after` attributes; message text is unchanged.
- **CLI:** `run_cmd` catches the two types, prints one line, exits 75 (`EX_TEMPFAIL`). `--verbose` restores the traceback.
- **Explain:** `python -m dd_llm.limits "<msg>" [--provider P]` prints per-signal results.

## Risks / Trade-offs

- False positive/negative from scoring -> explain tool, text signals only on failures, conservative default threshold.
- New exception attributes -> optional with defaults; existing `except` clauses unaffected.
- Cross-repo release ordering -> bridge falls back to `RuntimeError` when `error_type` is absent, so older dd-llm still works.
- `--verbose` may already exist or alter the CLI surface -> regenerate `tests/data/spl3_cli_surface.json` deliberately.
