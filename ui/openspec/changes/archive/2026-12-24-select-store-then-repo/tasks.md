# Tasks

Started after `read-several-checkouts` was done.

## 1. Helpers
- [x] 1.1 Add to `ui/shared.py` a grouping of the repo list by checkout (keyed by path, labelled by folder name) and a resolver for a link's `store` and `repo` that returns the repo's real store and whether the link named another. Verify: unit tests for one store, two stores, a repo-only link, a link with the right store, with the wrong store, and an unknown repo.

## 2. Console page
- [x] 2.1 Add the Store dropdown above the Repo dropdown (hidden with one store), narrow the repo list to the picked store and select its first repo on a change. Verify: Streamlit app tests with two stub checkouts for two stores, one store, and changing store.
- [x] 2.2 Put `store` in the URL and in every link the page makes; resolve a link without it, or with the wrong one, by the repo and say so. Verify: app tests for a bookmark with all four parts, one from before this change, and a mismatched one.
- [x] 2.3 Take page texts that name `graph-store` from the engine's store tool name. Verify: the existing page tests pass unchanged in text, and one new test with a stub named `openspec-store`.

## 3. Regression with zinet
- [x] 3.1 Add a `regression` marker, skipped unless `OPENSPEC_UI_REGRESSION=1`, and a hermetic fixture of two temporary checkouts (one holding a repo `zinet` with specs) and a stub store command. Verify: the always-on tests drive the engine and the page through it with no real tool.
- [x] 3.2 Add the opt-in run against the real tool and checkouts: `zinet` is listed with its checkout `openspec-store` and a code folder, its roadmap and at least 3 specs are readable, a spec document opens, and the chat is enabled without sending a message. Verify: `OPENSPEC_UI_REGRESSION=1 pytest -m regression` passes on the developer's machine and says what is missing when the tool or store is absent.
- [x] 3.3 Drive the Console in an app test through the real data: pick store `openspec-store`, then repo `zinet`, open the Specs view. Verify: the same opt-in run passes it.

## 4. Documentation and checks
- [x] 4.1 README: the two dropdowns, the `store` link parameter, and how to run the regression. Verify: the commands in it run.
- [x] 4.2 Run the whole suite and the opt-in run. Verify: both pass.
