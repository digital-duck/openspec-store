## Why

`openspec-store publish` only suits one direction, a private checkout to the public one, and its name says so. Moving a store the other way, or between two private checkouts (for example one per team), is a legitimate need, and the visibility check and the audit exist to protect a public checkout, not to slow down a move between private ones.

## What Changes

- **BREAKING**: the command `openspec-store publish` is renamed `openspec-store move`. There is no alias. The module is `move.py`, the commit subjects are `<id>: move: from <source>` and `<id>: move: to <target>`, and the archived entry records `moved_to` and `moved_on` (entries archived earlier keep `published_to` and `published_on`).
- `--from` and `--to` may name any two checkouts; the defaults are unchanged (source: where the id is registered; target: the checkout holding the `openspec-store` folder).
- The "code repo is public" check and the audit now apply only when the target is, or may be, public. The target's `origin` remote is asked of `gh`: shown private or internal means both are skipped; public, no remote, or unreadable means both run. `--force` is unchanged and does nothing for a private target.
- The report gains a `target` line.

## Capabilities

### New Capabilities

### Modified Capabilities
- `store-publish`: the command is `move`; the visibility check and the audit depend on the target's visibility; the commit subjects and archive keys change. The capability folder keeps its name to avoid churn in existing links.

## Impact

- `openspec_store/src/openspec_store/{move.py,cli.py,visibility.py,audit.py,register.py}`, `tests/test_move.py`, `README.md`, `docs/DEV/store-design.md`, `skills/openspec-store/SKILL.md`, and the root `README.md`.
- openspec-console will call `openspec-store move` (change `add-move-repo-section` in the `ui` store).
- Nothing in the console calls `publish` today.
