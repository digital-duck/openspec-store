# Proposal

## Why

Streamlit was chosen for a single-user demo. If the team or enterprise use that follows is approved, the Console is expected to need a front end of its own. This change records the findings and the approach. It is **on hold**: nothing is built until it is revisited after the demo in the first week of January 2027.

## What Changes

When taken up:

- A Vue.js front end that does what the Streamlit pages do, run beside them until it reaches parity, starting with the Console page and its chat.
- A small web server that serves the Vue files and forwards requests to the engine, which stays on loopback.
- The Streamlit pages and their tests are removed once every page has a replacement.

**Points where the developer must answer:** none added, changed or removed. Permission prompts and questions wait as before.

**Out of scope:** any implementation before the change is revisited; login, user names, roles, per-user isolation and quotas; ECS hosting and Bedrock; a database other than SQLite; new features beyond what the Streamlit pages do.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The port aims at the same behaviour, so the change is marked `skip_specs`. Check this on revisiting: if a requirement has to change (for example `hosted-console`, or wording about the sidebar and drawer), remove the mark and add the delta specs.

## Impact

`src/openspec_ui/ui/` and `tests/test_ui_*.py` replaced; the `ui` command in `cli.py`; `pyproject.toml` and the release build (Node.js to build, the built files shipped in the package); `deploy/server/`, `README.md` and `docs/DEV/console-design.md`. The engine's routes are expected to stay as they are.

## On revisiting

Team use needs identity and access rules in the engine whichever front end is used (see explore.md). Propose those as changes of their own, ahead of this one, unless approval depends on seeing a Vue front end.
