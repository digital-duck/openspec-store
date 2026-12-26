# Proposal

## Why

`spl3/cli.py` is 5,585 lines with about 60 commands in one module. It is the largest change-collision and review hazard in the repo, and a refactor of it is risky today because almost no `spl3` command is tested: `tests/test_cli.py` covers the old 2.0 CLI (`spl.cli`), and only `run`, `docs`, `util html2pdf` and the judge commands are exercised for `spl3`. Three groups (`cache`, `docs`, `splc`) already live in their own modules and are registered with `main.add_command`, so the pattern is proven.

## What Changes

- Add a CLI surface snapshot test (every command path, option, default and help text, recorded as a golden JSON file) and a `--help` smoke test over every command. These land first and guard every later step.
- Convert `spl3/cli.py` into a package `spl3/cli/` (layout "hybrid"):
  - `spl3/cli/__init__.py` defines `main`, registers all groups, and re-exports the names that other code imports today (`main`, `llm_options`, `_parse_llm_spec`, `_resolve_llm`, `_open_code_rag`).
  - `spl3/cli/__main__.py` keeps `python -m spl3.cli` working.
  - `spl3/cli/_common.py` holds the shared plumbing (`llm_options`, `_parse_llm_spec`, `_resolve_llm`, `_make_out_stem`, run-log helpers).
  - Core commands stay in the package: `run`, `configure`, `hub`, `test`, `validate`, `code-rag`, `text2spl`, `tool-api`.
  - Large self-contained groups move to their own modules: the `util` converters (mermaid, graph, image, pdf), `experiment`, `judge`, `compare`/`compare-bom`, `vibe`, `migrate`, `show`.
- Update `CLAUDE.md`, the `docs/DEV/` pointers that name `spl3/cli.py`, and `spl3/_skill/SKILL.md` where paths or commands are referenced.
- Behavior-preserving: no command, option, default, help text, output or exit code changes.
- Out of scope: deleting dead code (`_config_read`, `_config_write`, `fix_node_syntax`, `import_os` have no references; a separate change), the 2.0 CLI `spl/cli.py`, the already-separate `cache`/`docs`/`splc` modules, adding tests for command behavior beyond the surface guards.

## Capabilities

### New Capabilities
- `spl-py/cli`: the `spl3` command-line surface: entry point, command tree, and the importable names other code depends on.

### Modified Capabilities

## Impact

- Code: `spl3/cli.py` (becomes a package), `spl3/splc/cli.py` and `spl3/docs/cli.py` (imports from `spl3.cli`), `pyproject.toml` entry point stays `spl3.cli:main`.
- Tests: new `tests/test_cli_surface.py` plus a golden file; existing tests importing from `spl3.cli` must keep passing unchanged.
- Docs: `CLAUDE.md`, `docs/DEV/*.md` mentions, `spl3/_skill/SKILL.md`.
- Scripts: `cookbook/run_all.py` and `cookbook/spl2spec_batch.py` call `python -m spl3.cli`.
