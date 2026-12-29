# Tasks

Needs `openspec-store` with `setup`, `connect` and `backup` (change `add-checkout-setup` in the `openspec-store` store).

## 1. Checkouts from the settings file

- [x] 1.1 Keep `checkouts:` in the settings file (`app_settings.py`: read, validate, add; not reachable through `PUT /settings`); verify in `tests/test_app_settings.py`
- [x] 1.2 Let `RoadmapTool` read them after the environment's, beside the command's own when the variable is unset; verify in `tests/test_roadmap_api.py` all four scenarios of the `roadmap-api` delta

## 2. Setup engine

- [x] 2.1 Add `setup.py` with input checks, git without prompts, and one background job with a time limit and shutdown; verify in `tests/test_setup.py`: refused values, a second job, a job past its limit, and no token in any message
- [x] 2.2 Add create, connect, backup, preview, register, examples and source, and the `/setup` routes; verify with a stub store command: a preview is required, a running turn blocks, examples are not a target, and a failed validation after registering is a warning
- [x] 2.3 Require `openspec-store>=0.2.0`; verify with `tests/test_packaging.py`

## 3. Pages

- [x] 3.1 Add the client calls and `ui/setup_panel.py` as a fragment on the Settings page; verify in `tests/test_ui_setup.py` creating a store, preview then register, backup with a public repo, and extras not preselected
- [x] 3.2 Link to the Settings page from the board and the Console when there is no store or repo; verify in `tests/test_ui_setup.py`

## 4. Documentation and whole check

- [x] 4.1 Describe setup in `README.md`, section 14 of `docs/DEV/console-design.md` and step 6 of `docs/DEV/hosted-server.md`; verify the documented commands exist
- [x] 4.2 Try the whole flow with the real `openspec-store` in a temporary home folder: create, register a folder, back up to a local bare repo; verify the repo is listed and the user's own stores are untouched
- [x] 4.3 Run the whole suite; verify no test fails that passed before, and `openspec validate add-console-setup --strict` is clean

## 5. Settings page in sections

- [x] 5.1 Split the page into *In force*, *Agent* and *Store & Repo*, linked in the sidebar and named in the address, and show each coding agent's provider; verify in `tests/test_ui_settings.py` the five scenarios of "The Settings page has sections"
- [x] 5.2 Point the setup links of the board and the Console at *Store & Repo*; verify in `tests/test_ui_setup.py`
- [x] 5.3 Describe the sections in section 14 of `docs/DEV/console-design.md` and `README.md`; run the whole suite and verify no test fails that passed before
