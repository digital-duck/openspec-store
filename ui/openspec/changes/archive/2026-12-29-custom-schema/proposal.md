## Why

Some things only a person can check: a real browser, a real account, a purchase, a judgement of whether the result is what was wanted. The developer already writes hand-off guides for these, but they sit in the code repo, are not archived with their change, and do not record a result or a sign-off. An archived change can have checks that were never done.

Security is also looked at late or not at all in AI-assisted work. Risks should be written down before the code is, scored, followed up, and traceable to a named person.

## What Changes

- `security.md`, written by the agent after the proposal and before the tasks of every change: the risks it sees, each scored Critical, High, Medium or Low, or a short note that there is nothing security-relevant. A person (the developer or someone from a security team) can review it and is named in it. `tasks` follows it in the schema, so proposing a change writes it; it is not mandatory: applying and archiving work without it and nothing waits for it.
- A High or Critical risk gets a change of its own, named `security-<topic>`, linked from `security.md`, so security work can be listed and analysed later.
- An approval or sign-off records the developer's name from git `user.name` when `OPENSPEC_UI_USER_ID` is not set, instead of `local`.
- A review names who reviewed and which commits, and says when later commits have made it out of date.
- A custom OpenSpec schema, `spec-driven-verify`, in the `ui` store: `spec-driven` plus four optional documents, `explore.md` before the proposal, `security.md` after it, and `verify.md` and `review.md` after the tasks.
- `verify.md` is the hand-off from the agent to the developer: what to check and why a person is needed, the steps and expected results, the result found, and the developer's verdict. It is written only for a change that needs a person, and is separate from the automated tests, which the agent runs.
- `review.md` is an audit the developer asks for, of a pull request or before production: what was looked at, the findings, what is still open (unticked tasks and checks among it), and the developer's decision.
- The Console shows a `security` tab, the last one, when a change has the document, with **Approve** above it.
- The Console shows a `review` tab when a change has the document, with **Approve** above it.
- The Console shows a `verify` tab when a change has the document, with **Sign off** above it, recorded like an approval: who, when and a fingerprint of the text.
- The `ui` store uses the new schema for new changes. Existing changes and existing guides stay as they are.
- **No new point where the developer must answer before the agent goes on:** signing off is optional and nothing waits for it or for a review, archiving included.

Out of scope:

- A gate or warning that keeps an unsigned change from being archived.
- A separate `evaluation.md`: the verdict is part of `verify.md`.
- Ticking checks or editing documents from the page.
- Moving the guides in `tests/verify_tasks/`, and using the schema in other stores.

## Capabilities

### New Capabilities

- `verification-handoff`: the `verify.md` document, when it is written, what it holds, and the developer's sign-off.
- `change-review`: the `review.md` document and what it must state.
- `security-assessment`: the `security.md` document, its scores, the person named, and the change a High or Critical risk gets.

### Modified Capabilities

- `audit-trail`: `verify.md` can be approved, as the sign-off, and so can `review.md` and `security.md`.
- `roadmap-page`: a change shows its tabs in the order explore, proposal, specs, design, tasks, verify, review, security. The delta specs share one `specs` tab with a list to pick from, instead of a tab each.

## Impact

- `ui` store: `openspec/schemas/spec-driven-verify/`, `openspec/config.yaml`.
- `openspec-ui`: `decisions.py`, `chat.py`, `ui/console_page.py`, `README.md`, `docs/DEV/console-design.md`.
- **Another repo, `zinet`:** its reader records only `explore`, `proposal`, `design` and `tasks`, so `security`, `verify` and `review` must be added there, with a change of its own in the `zinet` store because its `openspec-reading` spec lists the documents. A release of `zinet` is needed before installed copies of the Console show the tab.
- `explore` already has its tab.
