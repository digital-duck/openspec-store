## 1. Rename

- [x] 1.1 Rename `publish.py` to `move.py`, the command to `move`, `PublishFailed` to `MoveFailed`, the commit subjects, and the archive keys to `moved_to` and `moved_on`
- [x] 1.2 Update the docstrings in `visibility.py`, `audit.py` and `register.py`

## 2. Target-dependent gates

- [x] 2.1 Read the target's `origin` visibility with `gh`; skip the code-repo check and the audit only for a private or internal target
- [x] 2.2 Add the `target` line to the report, and the "not checked / not needed" lines for a private target
- [x] 2.3 Only add the forced note to commits and output when the gates applied

## 3. Tests and docs

- [x] 3.1 Port `tests/test_publish.py` to `tests/test_move.py` and add the five target cases (private, public, no remote, unreadable, forced with a private target); the whole suite passes (302)
- [x] 3.2 Update `README.md`, the root `README.md`, `docs/DEV/store-design.md` (section 7) and `SKILL.md`

## 4. Wrap up

- [x] 4.1 Commit and push the store checkout (no release is cut)
