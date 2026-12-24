# Tasks

## 1. The alias
- [ ] 1.1 Add `graph_store_main` to `src/openspec_store/cli.py` (notice to stderr, then `main` with `prog_name="openspec-store"`) and the `graph-store` script to `pyproject.toml`. Verify: tests with CliRunner (stdout and stderr separated) for identical stdout and exit code against `openspec-store`, the notice on stderr only, and `--help` usage starting with `openspec-store`.
- [ ] 1.2 Test the alias the way `openspec-ui` calls it: run `graph-store locations --json` and `graph-store --version` as subprocesses and parse stdout. Verify: the JSON parses and the version line is on stdout.

## 2. Status and install
- [ ] 2.1 Make `status` report an installed `graph-store` distribution and a `graph-store` entry in the skills folder, each with its removal command, and nothing when neither exists. Verify: tests with a fake distribution lookup and a temporary skills folder for present, absent and symlink cases.
- [ ] 2.2 Check that `install-skill` leaves a `graph-store` entry untouched. Verify: a test that creates the entry, runs `install-skill`, and compares it before and after.

## 3. Docs
- [ ] 3.1 Add "Migrating from graph-store" to the README with the per-machine steps and the note that the alias is temporary. Verify: every command in the section runs against a scratch environment or matches `--help`.
