# Tasks

## 1. Engine
- [x] 1.1 Let `ChatLog.sessions` restrict to a set of repos and `GET /log/sessions` take `store` (a checkout path, resolved through the repo list). Verify: tests for a store that holds some of the logged repos, none, and no `store` (unchanged); `total` counts all.

## 2. Pages
- [x] 2.1 Add the Store filter to the Chat Log sidebar (hidden with one store), pass it with every log request, and clear a repo or change the store does not hold. Verify: page tests for two stores, one store, and clearing.
- [x] 2.2 Put the Console's Store dropdown above the Repo heading and its buttons. Verify: a page test that the Store dropdown comes before the Repo picker in the sidebar, and the existing Console tests pass.

## 3. Check
- [x] 3.1 Run the whole suite. Verify: it passes.
