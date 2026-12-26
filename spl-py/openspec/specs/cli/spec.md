# cli Specification

## Purpose

TBD - created by archiving change spl-py__split-spl3-cli. Update Purpose after archive.

## Requirements

### Requirement: The spl3 entry point exposes a stable command tree
The `spl3` command SHALL expose the same commands, subcommands, options, defaults and help text across refactors of its implementation, unless a change deliberately alters them and updates the recorded surface.

#### Scenario: Surface unchanged
- **WHEN** the command tree is compared with the recorded surface after a refactor
- **THEN** every command path, option name, default and help text is identical

#### Scenario: Deliberate change
- **WHEN** a change adds, removes or alters a command or option
- **THEN** the recorded surface is updated in the same change, and the difference is visible in review

### Requirement: Every command can show its help
Running any command or subcommand with `--help` SHALL succeed without importing optional dependencies that the command does not need to display help.

#### Scenario: Help for each command
- **WHEN** `--help` is run for every command path in the command tree
- **THEN** each exits with status 0 and prints usage text

### Requirement: The CLI is runnable as a module
`python -m spl3.cli` SHALL behave the same as the `spl3` command.

#### Scenario: Module invocation
- **WHEN** `python -m spl3.cli --help` is run
- **THEN** it prints the same top-level help as `spl3 --help`

### Requirement: Existing import paths keep working
The names `main`, `llm_options`, `_parse_llm_spec`, `_resolve_llm` and `_open_code_rag` SHALL remain importable from `spl3.cli`.

#### Scenario: Importing from spl3.cli
- **WHEN** code runs `from spl3.cli import main, llm_options`
- **THEN** the import succeeds and `main` is the same Click group that the `spl3` script runs
