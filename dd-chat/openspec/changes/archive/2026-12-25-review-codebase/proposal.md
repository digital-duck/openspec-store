# Proposal

## Why

The review in `explore.md` found that dd-chat can lose saved answers and typed API keys, is open to the whole network without a login, and
declares a Streamlit version it cannot run on. These should be fixed before the evaluation tool is built on top.

## What Changes

- Lowering the number of chatbots, or loading a smaller preset, hides columns and no longer deletes their saved answers (B1).
- A typed API key stays until it is replaced, forgotten with a button, or the app stops (B2).
- **BREAKING**: the app listens on `localhost` by default. `dd-chat --network` opens it to other devices and requires a password.
- The chat database is readable only by its owner.
- A 🏆 on a copied answer counts for the model that gave it (B3), and redoing an answer removes the comparison made from the old one (B4).
- `OLLAMA_HOST` works in the forms Ollama itself accepts (B5).
- Answers are kept as they arrive, so a click during a round does not discard them (B6).
- Release 0.1.3: correct minimum versions, `dd-llm` declared, README corrected.
- CI runs the tests offline, on the newest and the minimum Streamlit version.

Not in this change (see `explore.md`, suggested order 6 to 8): chat messages for text turns, which start in GraphLang; the evaluation tool;
the hosted app.

## Capabilities

### New Capabilities

- `chat-sessions`: what is kept of a chat, and when.
- `answer-comparison`: how picks and comparisons relate to the answers they are about.
- `api-keys`: how long a key typed in the app is used.
- `app-access`: who can reach the app and its data.
- `ollama-connection`: how the app finds the local Ollama server.

### Modified Capabilities

None: the store has no specs yet.

## Impact

- Code: `views/multi_chat.py`, `views/config_llm.py`, `chat_db.py`, `chat_models.py`, `cli.py`, `app.py`, a new `access.py`.
- Configuration: `.streamlit/config.toml`, a new variable `DD_CHAT_PASSWORD`.
- Dependencies: `streamlit>=1.65`, `dd-llm>=0.2.0`.
- Users who open the app from another device must start it with `--network` and a password.
- No database schema change.
