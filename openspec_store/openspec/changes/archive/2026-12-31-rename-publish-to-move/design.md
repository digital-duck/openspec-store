## Context

`publish` assumed the target is public. The gates (code repo public, audit) are what make a move into a public checkout safe; for a private target they only add friction and a `gh` lookup.

## Decisions

- **Ask the target, not the user.** The target's visibility is read from its `origin` remote with the same `gh repo view` lookup used for code repos, so no new flag and no setting to keep in step with reality. The alternative, a `--to-private` flag, can be wrong silently.
- **Fail closed.** Only an answer of private or internal skips the gates. No `origin` or a failed lookup keeps them, as the existing rule "never read unknown as public" requires. The cost is that a purely local private checkout needs `--force` or a private remote; the benefit is that a typo in `--to` or a missing `gh` can never skip the audit.
- **No alias for `publish`.** `publish` was released in 0.3.0 only days ago and has one caller (the user's own habit). A second name would keep two spellings in docs and tests.
- **New archive keys, old ones left.** `moved_to`/`moved_on` for new entries; nothing rewrites existing archives, which are history.
- **Capability name kept.** `store-publish` stays the spec's folder name; renaming it moves history links for no behaviour gain. A later change can rename it.
- `--force` keeps its meaning and only has effect when the gates apply; the forced note in commit messages is added only then.

## Risks

- A script calling `publish` breaks (**BREAKING**). Mitigation: it is in the README and release notes of the next release; no release is cut with this change.
- A moved-out store's code repo can be private while the target is private too, so a later move private to public still runs the gates. That is intended.
