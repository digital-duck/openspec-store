# Design

## Context

See `proposal.md` for the motivation and `explore.md` for the evidence. Three facts shape the approach:

- Streamlit drops a widget's value when its page is left, and may stop a page's script at almost any Streamlit call when the user clicks.
- `streamlit run src/app.py` does not go through `cli.py`, so a check made only in the command can be bypassed.
- The Ollama adapter in `dd-llm` reads `OLLAMA_HOST` itself.

## Goals / Non-Goals

**Goals:** fix the listed bugs with small, tested changes, and keep the database schema and export format as they are.

**Non-Goals:** user accounts, HTTPS, per-user keys, moving the round logic out of the page, and writing only changed messages on save.

## Decisions

**1. Separate "saved" from "visible".** Saving and change detection use every chatbot history in the session state. Display, totals and export
keep using the visible ones. A new browser session keeps the chosen number of columns; only opening a session from Review widens it.
*Alternative:* ask before deleting. Rejected by the owner's decision to keep the answers.

**2. Change a typed key only on an edit.** The key box uses a change callback, which does not run when the box is merely redrawn empty. A
Forget button covers removal after the box was emptied by leaving the page. *Alternative:* refill the box with the key. Rejected because it
sends the key back to every browser that opens Settings.

**3. Enforce access in the app and refuse early in the command.** `app.py` checks the listening address and password before any page is
registered, so every way of starting is covered. `dd-chat --network` also exits at once without a password. The password comes from
`DD_CHAT_PASSWORD`, through the same environment and `.env` lookup as the API keys. If one is set, sign-in is always asked for, which also
covers a reverse proxy in front of `localhost`. *Alternative:* Streamlit's `st.login`. Rejected for now because it needs an identity provider.

**4. Restrict the database file, not any folder the user chose.** The file becomes 0600. The folder becomes 0700 only when it is the default
`~/.dd-chat` or newly created, because `DD_CHAT_HOME` may point at a folder used for other things.

**5. Credit a pick on a copy in the leaderboard query.** An answer wins when it, or a copy of it from the same question and model, is
picked. Stored data stays unchanged, so earlier picks are corrected too.

**6. Store each answer before drawing it.** An answer joins its history as soon as its thread finishes, before the next Streamlit call that
could stop the script. Chatbots without an answer when the script stops get the usual error and Retry.

**7. Normalise `OLLAMA_HOST` once, in the environment.** The cleaned address is written back to the process environment, so the model list
and the adapter agree.

**8. Test the declared minimum.** `st.dataframe(alt=...)` first exists in Streamlit 1.65, so that is the minimum. CI runs the suite on it and
on the newest version. The test setup blocks non-local connections and ignores the user's own keys and data folder.

## Risks / Trade-offs

- [Someone relies on opening the app from another device] → The README and release notes describe `--network`.
- [The password travels unencrypted over HTTP] → Documented. Use an HTTPS proxy or SSH tunnel on untrusted networks.
- [A page reload asks for the password again] → Accepted. Remembering it needs cookies, which belong with real login.
- [An answer still in flight when a round is interrupted is lost] → It is shown as a failure that can be retried.
- [A shared answer whose original was redone with another model has no source to credit] → The pick is then not counted, as today.

## Migration Plan

No data migration. File permissions are corrected on first use. To go back, install 0.1.2; the database stays compatible.
