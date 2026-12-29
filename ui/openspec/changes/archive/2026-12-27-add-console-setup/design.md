# Design

## Context

See `proposal.md`. The store command owns the layout of a checkout and every rule about registering; the engine runs it and the pages only render. Whoever reaches the pages can already run commands through the agent, so these forms open no new door, but they must not become a way to pass options or secrets by accident.

## Goals / Non-Goals

**Goals:**
- Every rule and refusal is in the engine or the store command.
- A long clone neither blocks the page nor is lost when the user clicks elsewhere.

**Non-Goals:**
- A general job system. There is one setup job at a time, and it is not stored.

## Decisions

**1. A `SetupService` in `setup.py` runs `openspec-store` for each step.** It passes arguments as a list, puts a user's value after `--`, turns off git's prompts (`GIT_TERMINAL_PROMPT=0`, SSH batch mode, no standard input) and refuses URLs that carry a password or token, or use a scheme other than `https` or `ssh`.

**2. Work that changes something is a job; previews are answered directly.** `POST` starts a job and returns; `GET /setup` returns the state with the latest job. One job runs at a time, for up to 15 minutes; then its whole process group is ended. Shutting down the engine ends it too. Jobs are in memory: after a restart the state comes from the files. Alternative: a long HTTP request. Rejected, because a Streamlit fragment waiting on it is interrupted by the next click.

**3. A registration must follow a preview of the same values.** The engine keeps the latest preview and refuses to register anything else, so the page cannot skip it. It refuses while a turn is running in that code folder or in any folder of that repo, checked again when the job starts.

**4. Whether a registration worked is read from the list of repos, not the exit code.** If the command failed but the repo is now listed with its folder, the job ends as "done, with a warning" and shows the output.

**5. Checkouts added on the page are kept in the settings file**, as `checkouts:` with `path` and `example`. In force are those of `OPENSPEC_UI_STORE_DIR`, then the page's. With the variable unset, the command's own checkout stays in force beside them, if it has one, so that adding a store hides nothing. Alternative: let the page's list replace the variable's, like other settings. Rejected: one click could make a user's repos disappear.

**6. Examples are never a target.** The checkout cloned as examples is marked `example: true`; the user cannot push there. The form offers the other checkouts and preselects one only when it is the only one. A repo that is already registered goes to the checkout that holds its store.

**7. The extras are two fixed URLs in the engine.** `openspec-store` goes through `connect --none`, then `connect --only` for the picked ids. The Console's source is a plain `git clone` to `~/openspec/openspec-console`. The client sends a name, never a URL.

**8. One fragment, `setup_panel.panel`, polls only while a job runs.** It is drawn below the settings form. When a job ends it reruns the page once, so the table of stores is current. Its forms are Streamlit forms, so typing causes no rerun.

**9. One section is shown at a time, named in the address** (`?section=in-force`, `agent` or `store`), with links in the sidebar as on the Chat Log. The last one picked is remembered for the browser session. Alternative: jump links on one long page. Rejected: the page stays long, and every rerun still loads all of it. *Store & Repo* does not ask for the agents' versions, which start a process each. The store command and checkouts in force are shown under *In force*. A choice made under *Agent* but not saved is dropped when another section is opened.

### Where state lives

| State | Place |
|---|---|
| Stores, registry | files in the user's checkout, in git |
| Which checkouts the Console reads | `OPENSPEC_UI_STORE_DIR` and the settings file |
| Code locations | `repo.locations.yaml` in the checkout |
| The running or latest job, the latest preview | the engine's memory |
| Database | nothing |

A React front end would use the same routes; nothing here depends on Streamlit.

## Risks / Trade-offs

- [Registering changes the user's code repo and commits nothing] → The preview says so, and the result names the two folders to commit, store first.
- [Push commits everything uncommitted in the store] → The files are listed beside the button.
- [Git needs a password] → Prompts are off, so it fails at once with git's message. The page says that git on the engine's machine must be signed in.
- [An older `openspec-store` is installed] → The engine says it is too old, as it does for roadmaps.
- [A step is interrupted halfway] → The commands are safe to run again, and an existing clone is reused.
