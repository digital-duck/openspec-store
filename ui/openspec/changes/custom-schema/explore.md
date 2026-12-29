# Explore: ideas for the custom schema

Started 2026-12-27. Brainstorming. **Nothing under "For further consideration" is decided or part of this change**; each needs a decision before it is planned.

## Taken into the change

- `verify.md`: the agent's hand-off to the developer, and the sign-off.
- `review.md`: an audit before a pull request or production, asked for by the developer. It names the reviewer and commits (added 2026-12-28).
- `security.md` (added 2026-12-28): written for every change by the agent, not mandatory; a High or Critical risk gets a `security-<topic>` change.

## For further consideration

### A notice at archive time

Say, without blocking, that a change has unticked tasks or an unsigned `verify.md`. A review only catches what slipped if someone asks for it.

### Using the schema in other stores

After it has been used on a few changes in `ui`.

### Private security details

`security.md` and `security-<topic>` changes describe weaknesses. In a public store, what may be written, and which changes have to live in a private one?

### Gaps seen against a ticket-to-archive workflow

Plan critique findings are not kept. The agent that writes the code also tests it: a review by a fresh session or another model would be independent. A stakeholder who does not use the Console cannot sign, so the developer records their verdict in `verify.md`.

### Notifications (Slack, Teams, email)

Events worth sending: a question or permission request waiting, a `verify.md` ready to sign, a High or Critical risk. A message leaves the private store, so it carries the change name and what is waiting, never security detail.

### Limits of the schema as built

Only the `ui` store has it, and new stores start on `spec-driven`. With every task ticked, Archive is highlighted even when `verify.md` is unsigned. Scores, the `security-<topic>` change and stale reviews are instructions to the agent that nothing checks. Not checked: whether moving a store with `openspec-store` takes `openspec/schemas/` along.
