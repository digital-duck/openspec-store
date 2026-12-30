# Tasks

## 1. Offline tests

- [x] 1.1 Isolate the suite in `tests/conftest.py`: no non-local connections, no user keys, `.env` or data folder; verify the suite passes and a test shows an outside connection is refused
- [x] 1.2 Correct the key precedence in the `tests/test_env_keys.py` docstring; verify it matches `env_keys.py`

## 2. Data and key loss

- [x] 2.1 Save every chatbot's history, visible or not, and keep the chosen number of columns on reload; verify with tests for lowering the number, loading a preset, reloading, opening from Review and exporting
- [x] 2.2 Keep one best pick per question across hidden chatbots; verify with a test
- [x] 2.3 Change typed keys only on an edit and add a Forget button; verify with tests for returning to Settings, a second session and forgetting
- [x] 2.4 Update `CLAUDE.md` where it says only visible chatbots are saved; verify by reading the section

## 3. Access

- [x] 3.1 Add `access.py` and the sign-in gate in `app.py`; verify with tests for no password on a network address, wrong password, correct password and local use
- [x] 3.2 Listen on `localhost` by default in `cli.py` and `.streamlit/config.toml`, and add `--network`; verify with tests of the command and by checking the listening address of a started app
- [x] 3.3 Restrict the database file and default folder to their owner; verify with a test on an existing readable file
- [x] 3.4 Document `--network` and `DD_CHAT_PASSWORD` in `README.md`, `example.env` and `CLAUDE.md`; verify the documented commands run

## 4. Comparison results

- [x] 4.1 Credit picks on copied answers in the leaderboard; verify with a test
- [x] 4.2 Remove a question's comparison after a successful redo; verify with tests for success and failure
- [x] 4.3 Store answers as they arrive and mark unanswered chatbots for retry; verify with a test that interrupts a round
- [x] 4.4 Normalise `OLLAMA_HOST`; verify with tests for each format in the spec

## 5. Release and CI

- [x] 5.1 Declare `streamlit>=1.65` and `dd-llm>=0.2.0` in `pyproject.toml` and `requirements.txt`; verify the suite passes in a clean environment with Streamlit 1.65.0
- [x] 5.2 Set version 0.1.3 and fix the README screenshot and page count; verify a wheel built in a temporary folder contains every page
- [x] 5.3 Add a GitHub Actions workflow for lint, graph validation and tests on the newest and minimum Streamlit; verify its commands pass locally

## 6. Integration

- [x] 6.1 Run the full suite, validate both graphs and the change, and start the app once locally and once with `--network`; verify all succeed

## Workflow follow-up

- Publish 0.1.3 to PyPI when the owner decides to.
- Open a change in the GraphLang store for chat messages in `GENERATE`.
