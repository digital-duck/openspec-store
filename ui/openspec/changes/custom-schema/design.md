## Context

- OpenSpec 2.4.1 schemas can be forked and extended. Tried in a throwaway project: a schema with an extra artifact validates; `apply` ignores artifacts it does not require, and a change without the extra file shows as complete and archives. Schemas resolve from the project (`openspec/schemas/`) and from the user's data folder.
- Not yet tried: resolving a schema that lies in a store, through `--store`.
- The Console shows the documents the roadmap records. `zinet`'s reader records `explore`, `proposal`, `design`, `tasks` and delta specs only.
- Approvals are entries in `openspec/decisions.yaml`; `decisions.approvable` lists which documents can have one.
- The developer's guides in `tests/verify_tasks/` share one shape, which the template follows.

## Goals / Non-Goals

**Goals:** optional documents for the hand-off with its sign-off and for a review, visible in the Console, using mechanisms that exist.

**Non-Goals:** see the proposal. Also no new database table or engine route.

## Decisions

**One document, `verify.md`.** The check and the verdict are read together and signed once. Alternative: a separate evaluation file, rejected by the developer.

**The schema lives in the store** (`ui/openspec/schemas/spec-driven-verify/`), so it travels with git to other machines and the server. A change records its schema, so a copy only in the user's data folder would break elsewhere. Other stores get it later, when wanted.

**`review.md` is separate from `verify.md`.** Verify asks whether it works and is run by the developer; review asks whether it is ready and is prepared by the agent for the developer to decide. Code and security review skills can supply findings; the document records them. Open items are shown, not enforced, which leaves the developer's judgement in place.

**Optional by construction.** None of `explore`, `security`, `verify` and `review` is required by `apply`, and only `security` by another artifact (`tasks`, as above), so applying and archiving work as before. The `verify` artifact requires `tasks`; its instruction says to write it only when a task needs a person. `review` requires `tasks` too and is written only when asked for. The schema's `apply` instruction says to write it when what remains is the developer's.

**`security.md` is written by default and never enforced.** `security` follows the proposal and `tasks` depends on it. `/openspec-propose`, which the Design button sends, creates only what `apply` requires and what that depends on, so this is what gets the document written. A dependency is a writing order, not a gate: `apply` requires `tasks` alone, and a `tasks.md` written without `security.md` still applies and archives. Its instruction must not call it conditional or optional, or the propose skill may skip it. Alternative: a line in the `tasks` instruction asking for it, which the propose skill's "leave the others alone" rule defeats. Alternative: a section of `design.md`, which is skipped for simple changes and cannot be listed.

**An approval names a person.** The `by` of a new entry is `OPENSPEC_UI_USER_ID` when set, else git `user.name` as read in the store's checkout, else `local`. Existing entries are not rewritten, and the database keeps its `user_id`. This is a record of who was configured, not proof of identity.

**The score is the agent's, the name is a person's.** The document records the agent and model that assessed, and the person who reviewed with their role. The agent writes only a name it was given. Approving it in the Console adds who, when and a fingerprint.

**High and Critical risks get their own change,** `security-<topic>`, whether the current change introduces the flaw or found it. The agent creates it with a proposal and links it both ways; the original lists it as open in its review until it is archived. The security change handles its own risk in itself and does not spawn another for it. The prefix is what makes later analysis possible. Alternative: fix as tasks of the current change, rejected by the developer.

**A review is tied to commits.** It names them and the reviewer. A later commit makes it out of date, which the instruction tells the agent to say; the Console does not check it.

**Sign-off is an approval.** `security`, `verify` and `review` are added to the approvable documents, so who, when and the fingerprint are stored in `decisions.yaml` with no new state. The page words it "Sign off" and "Signed off"; the engine treats it as any approval. Alternative: a signature line in the file, rejected because the agent can write it.

**Tab order.** explore, proposal, specs, design, tasks, verify, review, security, as the developer chose. Proposal, design and tasks always show; the others only when there is such a document. The delta specs share the `specs` tab, with a dropdown on the same line as its title: a change can have many, and a tab each crowded out the rest. The tab is a Streamlit fragment, and the engine is unchanged. The opened tab stays as before.

**State.** The document and sign-off are files in the store; the database gets nothing. The wording is the only logic in Streamlit.

## Risks / Trade-offs

- [`security.md` lists weaknesses, and some stores are public] → the instruction says to leave out how to exploit them in a public store; which changes must be private is still open (see `explore.md`).
- [Nothing forces the security step] → intended; a change without the document shows no security tab.
- [The agent scores its own work] → a named person can review the scores; an independent reviewer or another model is worth more than the author.
- [The archive skill warns about every document that is neither done nor skipped, optional ones included] → the store's `config.yaml` has archive guidance saying their absence is not a warning. Guidance is advice to the agent, so a confirmation may still appear; it blocks nothing.
- [The agent could write a sign-off into `decisions.yaml` or call the engine] → it is told not to, and doing either needs a permission the developer sees; this is a record, not proof.
- [Sign off while checks are unticked] → the text as signed is fingerprinted, so what was open is on record. No warning in this change.
- [Schema commands are experimental in OpenSpec] → the schema is a copy in the store; going back is one line in `config.yaml`.
- [`spec-driven` improves upstream and the copy does not] → compare after upgrading OpenSpec.
- [An older `zinet` leaves the tab out] → the file and its archive work regardless.

## Migration Plan

Add the schema, then change `schema:` in the store's `config.yaml`. Changes already open keep `spec-driven` from their `.openspec.yaml`. To go back, restore that line; changes made with the new schema need their `schema:` line changed too.
