# Explore: review of the dd-chat repo (strengths, weaknesses, gaps)

Date: 2026-12-25. Repo at commit `ddf73ee`. Based on all of `src/`, the tests, the packaging and the docs. At the time of review the
`dd-chat` store had no specs and no other changes.

How findings are marked:

- **[verified]**: reproduced by running the code, against a temporary database with fake model calls.
- **[read]**: concluded from reading the code, not run.

Checks run: the test suite (54 pass, 82% line coverage) and `graf validate` on both graphs (valid). No model was called, no paid provider
was tried, and the app was not clicked through in a browser.

An earlier review is in `docs/DEV/codebase-review-opus-5-5.md` (2026-11-14). Most of its findings are fixed. This one lists what is new or
still open.

## Where the repo stands

```
  Chats / Review / Notes / Settings / About      src/views/   ~1,230 lines
        |            |              |
        v            v              v
  +-------------+  +------------+  +-----------------------------+
  | chat_engine |  | chat_db    |  | chat_models, env_keys       |
  | runs graphs |  | SQLite,    |  | providers, prices, API keys |
  | meters cost |  | rev check  |  +-----------------------------+
  +------+------+  +------------+
         |
         +--> chat_turn.graph.yaml, compare_answers.graph.yaml   (text)
         +--> dd_llm directly                                    (images)
```

It is a feature-rich single-user local app in good shape. The main risks are a few data-loss paths in the page state, defaults that expose
the app to the network, and packaging that has fallen behind the code.

## Strengths

- **The layers are clear.** `chat_engine`, `chat_db`, `env_keys` and `link_check` contain no Streamlit code, so they can be tested and used
  from threads. The page files hold mostly UI.
- **It is a fair GraphLang showcase.** The same graph files run in the app and from `graf run`, and the formatting rules live in one place,
  the graph's input default.
- **Spending is limited.** Each run is capped at one model call, identical chatbots are asked once, and tokens and cost are stored per answer.
- **Failures stay contained.** One chatbot's error or timeout does not lose the others' answers, and it can be retried alone.
- **Two tabs cannot overwrite each other's chat.** The `rev` check saves a conflicting chat as a new session.
- **Untrusted content is handled carefully.** The link checker connects only to verified public addresses and re-checks redirects. Reply text
  is escaped in the copy and speak buttons, and model Markdown is rendered without raw HTML.
- **It supports real comparison.** Blind mode, best-answer picks, a leaderboard, batch runs, presets, an LLM comparison and an export that
  can be imported again work together.
- **Tests are quick and cover the core.** `chat_db`, `chat_export` and `env_keys` are at 96% or more, and the main Chats flows are tested.
- **Comments explain why**, and `CLAUDE.md` is detailed and mostly accurate.

## Weaknesses

### Bugs, most serious first

| # | Problem | Where | Basis |
|---|---|---|---|
| B1 | **Lowering "Number of chatbots" deletes saved answers.** The hidden chatbots' messages are removed from the database on the same rerun, with no warning. Raising the number again restores them only while that browser session is alive. Loading a preset with fewer chatbots takes the same path. | `visible()` and `persist()` in `views/multi_chat.py:209,249`, `_write()` in `chat_db.py:118` | [verified] for the number; [read] for presets |
| B2 | **A typed API key is lost when you return to Settings.** Streamlit drops the text box's value when you leave the page. On return the empty box is taken to mean "forget the key". A second browser tab opening Settings also clears it for everyone. | `views/config_llm.py:33-37` | [verified] |
| B3 | **A 🏆 on a copied answer is not counted.** If the pick lands on a chatbot whose reply was copied from a twin, the leaderboard ignores it, and that question no longer counts as a contest for any model. | `leaderboard()` in `chat_db.py:234` | [verified] |
| B4 | **An old comparison survives a redo.** After ↻ replaces an answer, the saved comparison still describes the old one. | `run_round()` in `views/multi_chat.py:430` | [verified] |
| B5 | **Some `OLLAMA_HOST` values crash the model list.** `0.0.0.0`, a common Ollama setting, raises an uncaught `ValueError`. `127.0.0.1:11434` without `http://` can never be reached, so Ollama looks as if it is not running. | `chat_models.py:44,68` | [verified] for the error; the `host:port` case is [read] |
| B6 | **A click during a round can discard paid answers.** Answers join the history only after every chatbot has finished. If the page reruns first, the ones already received are dropped. | `run_round()` in `views/multi_chat.py:384-433` | [read] |

### Security and privacy

- **The app listens on every network interface and has no login.** [verified] `dd-chat` binds to `*:<port>`, because neither `cli.py` nor
  `config.toml` sets an address. Anyone who can reach the machine can read the chats and notes and spend the owner's API credit.
- **The database can be read by other users of the machine.** [verified] `multi_chat.db` has mode 644. The kernel socket folder is already
  restricted to 0700, so the data folder is the inconsistent one.
- **Typed keys are shared by the whole process.** This is acceptable for one user and a leak for several. `deployment-plan.md` already says so.

### Comparison fairness

- **Text and image questions are sent differently.** [read] Text turns put the conversation into one prompt as JSON. Image turns send it as
  normal chat messages. Models may behave differently, and the text route does not test them the way most clients use them.
- **Timings are affected by load.** [read] All chatbots run at once, so local Ollama models compete for the same hardware, and the
  leaderboard averages those times.
- **A failed chatbot falls behind.** [read] If you ask the next question instead of pressing Retry, its history lacks the failed question,
  so later answers come from a different context.
- **The judge can be one of the contestants.** [read] "Compared by" offers only the models in the current line-up, always lists answers in
  the same order, and the result does not feed the leaderboard.

### Maintenance

- **`views/multi_chat.py` is growing again.** At 653 lines it holds attachments, batch parsing, voice and copy widgets, presets, persistence
  and the round logic. The round logic can only be tested through the page.
- **Every save rewrites the whole session.** This is open from the November review. One 👍 rewrites every message, including attached files
  of up to 100,000 characters each.
- **It relies on a private GraphLang attribute.** `runtime.kernels` is undocumented and `graflang` has no upper version limit. If the
  attribute disappears, the app still works but loses the kernel reuse.
- **Dead code.** `warn_{i}` is cleared and displayed but never set.

## Gaps

### Packaging and release

| Gap | Detail |
|---|---|
| **The minimum Streamlit version is wrong** | `streamlit>=1.50` is declared, but 1.50.0 has no `st.iframe`, no `st.space` and no `alt` on `st.dataframe`, all of which the app uses. The Chats page would fail once an answer is shown. [verified] in the 1.50.0 wheel; the app itself was not run on it |
| **The built package predates the Notes page** | The 0.1.2 wheel in `dist/` has no `views/notes.py`, while the source is still at version 0.1.2. A new release needs a new version number. [verified] for the local wheel; PyPI was not checked |
| **An undeclared dependency** | `dd_llm` is imported directly but arrives only through `graflang`. |
| **No CI** | Nothing runs the tests, a linter or a minimum-version check on push. |

### Tests

- **The suite uses the network.** The Settings page test asks OpenRouter for its model list, and OpenAI too when a key is set, using the real
  key. No model is called, but the suite is not offline as `deployment-plan.md` states. [verified] by intercepting the requests on that page.
- **Tests can read the user's real files.** `.env` files are loaded on import, and `chat_models.CONFIG` is not redirected by the `temp_db`
  fixture. [read]
- **Untested paths**: image turns, the timeout, batch runs, presets, attachments, Compare in the page, Review's delete and import, and `cli.py`.

### Features

- **No token-by-token streaming**, so time to first token cannot be shown. It needs support in dd-llm and GraphLang first.
- **No backup or restore** for the whole database, which now also holds note attachments.
- **Notes stand alone.** They cannot be created from an answer, linked to a chat or exported, and a deleted note's files are never purged.
- **No repeat runs or scoring in batch mode.** Each question is asked once, with no expected answer to check against.
- **No spending limit or cost estimate** before a batch, which can reach 500 calls (100 questions, 5 chatbots).

### Documentation

- The README's screenshot is missing: it links to `docs/images/dd-chat-1.png`, but the folder has only `multi-chat-1.png`. [verified]
- The README says "the four pages", and there are five.
- The default Claude models are a version behind for Opus and Sonnet (`claude-opus-5-5` and `claude-sonnet-5-5`, where 5.6 is current).
- `tests/test_env_keys.py` states the key precedence backwards in its docstring. The tests themselves are right.
- There are no OpenSpec specs yet, so intended behaviour, such as what should happen to hidden chatbots, is not written down.

## Decisions

Made by the owner on 2026-12-25, in answer to this review's open questions.

1. **Direction: all three, evaluation first.** dd-chat stays a GraphLang showcase, a personal evaluation tool and a future hosted app. After
   the fixes, the evaluation tool comes first (scoring, repeat runs, fairness). It builds on what exists and needs no login or new database.
2. **A hidden chatbot's answers are kept.** Lowering the number of chatbots, or loading a smaller preset, hides the column and leaves the
   saved session's messages alone. This sets the fix for B1.
3. **Network access is an explicit option and requires a password.** The app listens on `localhost` by default. The option that opens it to
   other devices refuses to start without a password.
4. **Text turns use normal chat messages**, as image turns already do. `dd-llm` accepts messages, but GraphLang's `generate()` takes one
   prompt string, so GraphLang has to change first, as a separate change in its own repo and store. dd-chat's graph follows.

## Suggested order

1. **Stop the data and key loss**: B1 (keep the answers, hide only the column) and B2, each with a test.
2. **Close the network exposure**: listen on `localhost` by default, add the network option with its required password, and restrict the data
   folder's permissions.
3. **Fix the release**: raise the Streamlit minimum, declare `dd-llm`, bump the version, repair the README image.
4. **Correct the comparison results**: B3 and B4, then B5 and B6.
5. **Add CI** with an offline test suite.
6. **Send text turns as chat messages**: first in GraphLang, then in `chat_turn.graph.yaml` and `chat_engine`.
7. **Build the evaluation tool**: scoring, repeat runs, a judge that is not a contestant, and a cost estimate before a batch.
8. **Later, the hosted app**: login, per-user keys and PostgreSQL, as in `deployment-plan.md`.

Items 1 to 3 do not depend on each other, so each could be its own change. Item 6 can start in GraphLang at any time.
