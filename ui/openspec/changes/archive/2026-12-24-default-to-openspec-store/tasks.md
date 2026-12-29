# Tasks

Started after both were archived.

## 1. Dependency
- [x] 1.1 Declare `openspec-store` in `pyproject.toml` as a direct reference to the public repo's `openspec_store` folder. Verify: a test reads `pyproject.toml` and finds it among `dependencies`, and `pip install --dry-run .` resolves it.
- [x] 1.2 In a scratch virtual environment, install the Console. Verify: `openspec-store --version` runs from that environment's `bin` and `openspec-store locations --json` answers.

## 2. Default command
- [x] 2.1 Change the default in `config.py` to `openspec-store`, found on `PATH` and then beside `sys.executable`; a configured value is used as written. Verify: settings tests for nothing set with the tool on `PATH`, only beside the interpreter, and nowhere, and for a configured name and a configured path.
- [x] 2.2 Say, in the missing-command message of `roadmap.py` and `chat.py`, that `openspec-store` is a dependency of the Console and how to reinstall it, only when the default was in use. Verify: tests that the default gives that text and an explicit setting gives the earlier one naming `OPENSPEC_UI_STORE_COMMAND`.
- [x] 2.3 Run the existing suite unchanged. Verify: tests that name `graph-store` as the default now name `openspec-store`, and nothing else changes.

## 3. Documentation
- [x] 3.1 README: the quick start installs the Console alone, the manual `graph-store` steps and the "required" note go, the table shows the new default, and "Switching the store command" becomes "Using another store command". Verify: read it against the code, and run the quick-start commands in a scratch environment.
- [x] 3.2 Run the whole suite. Verify: it passes.
