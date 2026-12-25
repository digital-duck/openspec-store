## 1. Guard

- [x] 1.1 Check whether `spl3/judge/` and `spl3/compare/` import from `spl3.cli`; record the placement decision in design.md
- [x] 1.2 Add `tests/test_cli_surface.py`: Click-tree snapshot (paths, params, defaults, help) against `tests/data/spl3_cli_surface.json`, generated from the current code
- [x] 1.3 Add the `--help` smoke test over every command path
- [x] 1.4 Add a test that `python -m spl3.cli --help` matches `spl3 --help`, and that the re-exported names import
- [x] 1.5 Run full `pytest`: green before touching any code. Baseline accepted (user decision): 1091 passed, 5 skipped, 5 failed, all in `tests/test_mcp_bridge.py` (`mcp` package not installed in `spl123`). Pass criterion for this change: the same 5 failures, nothing new.

## 2. Package conversion

- [x] 2.1 `git mv spl3/cli.py spl3/cli/__init__.py`, add `spl3/cli/__main__.py`; suite and snapshot unchanged (one forced non-verbatim edit: `skill_src` now uses `Path(__file__).parent.parent`, since `__file__` moved one level down)
- [x] 2.2 Extract `_common.py` (llm options/specs, `_resolve_llm`, `_make_out_stem`, run-log helpers) and re-export from `__init__`; repoint `spl3/splc/cli.py` and `spl3/docs/cli.py` (`splc/cli.py` repointed; `docs/cli.py` only imports `main` inside a subprocess string, so it needs no change. `_SPL_LOG_DIR` moved to `_common` and is re-exported.)

## 3. Extract groups (one commit each; snapshot must stay identical)

- [x] 3.1 `configure` and its dotenv/config helpers (`spl3/cli/configure.py`; group is a standalone `@click.group`, registered from `__init__`)
- [x] 3.2 `experiment` and the `_exp_*` helpers (`spl3/cli/experiment.py`)
- [x] 3.3 `util` converters (mermaid, graph, image, pdf) and their helpers/prompts (`util_mermaid`, `util_graph`, `util_image`, `util_pdf`, plus `util_misc` for install-skill/explain/describe/clean-port, `_groups.py` for the shared `cmd_util` group, `_spl_format.py` for `format_spl`/`_rewrite_for_loops`; `_extract_spec_intro` went to `_common.py`)
- [x] 3.4 `compare`, `compare-bom`, `judge`, `show` (`compare.py`, `judge.py`, `show.py` in `spl3/cli/`; each a standalone `@click.command` registered from `__init__`)
- [x] 3.5 `vibe`, `migrate` (`vibe.py` also holds `_VIBE_PROMPT`, which no code references; left as is, listed for the dead-code follow-up)
- [x] 3.6 `code-rag`, `text2spl`, `tool-api` (`code_rag.py`, `text2spl.py` with `_open_code_rag` re-exported from `spl3.cli`, `tool_api.py`). Found along the way: `tests/test_cli_surface.py` leaked `main`'s logging setup (`spl` logger `propagate=False`) into later tests' `caplog`; fixed with an autouse fixture that restores the logger.
- [x] 3.7 `hub` (workflow, registry, peers, register) (`hub.py`; done after 3.8 because `workflow resume` calls `_run_workflow`, so `hub.py` imports it from `run_cmd.py`)
- [x] 3.8 `run`, `test`, `validate` and `_run_workflow`, leaving `__init__.py` as registration plus re-exports only (`run_cmd.py`, `spl_test.py`, `validate.py`; `__init__.py` is now 109 lines: `main`, `help`, imports/re-exports, one `add_command` block. `python -m spl3.cli` runs `__main__.py`, so the old `if __name__` guard in `__init__` was dropped. The unused `_log` and `_SPL_VERSION`-adjacent imports stayed with the code that uses them; `_run_workflow` and `_run_tests` each define `_log = get_logger("cli")`, the same logger.)

## 4. Docs and verify

- [x] 4.1 Update `CLAUDE.md`, `docs/DEV/` mentions of `spl3/cli.py`, and `spl3/_skill/SKILL.md` (CLAUDE.md, `README-CLI.md`, `merge-v1-v2-v3.md` and the two live pointers in `spl3-tool-api.md` updated; `SKILL.md` has no such references. Left as history: the changelog tables in `spl3-tool-api.md`, the line-numbered bug reports in `spl3-compare.md`, and the old plan in `spl3-state-management-dbos.md`.)
- [x] 4.2 Confirm `cookbook/run_all.py --check` and one `python -m spl3.cli run ...` invocation still work
- [x] 4.2a Spot-run one cheap, offline command from each extracted group (`configure`, `experiment`, `util`, `compare`/`judge`/`show`, `vibe`/`migrate`, `code-rag`/`text2spl`/`tool-api`, `hub`) with an echo adapter or a read-only subcommand, to catch lost module-level globals (`_log`, `_SPL_LOG_DIR`, `_CONFIG_SOURCES`, `_VIBESCOPE_CANDIDATES`) that the surface snapshot cannot see
- [x] 4.3 Full `pytest`: zero failures; snapshot identical to the one generated in 1.2 (result: the 5 accepted `test_mcp_bridge.py` failures only, 1091 passed, 5 skipped; golden file byte-identical to the 1.2 copy, and a regeneration from the refactored code is byte-identical too)
- [x] 4.4 Run `openspec validate spl-py__split-spl3-cli` (valid)
