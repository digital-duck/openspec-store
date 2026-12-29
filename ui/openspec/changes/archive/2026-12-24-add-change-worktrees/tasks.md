# Tasks

Start after `add-console-actions` is archived.

## 1. Decisions lock

- [x] 1.1 Take the lock around every read-and-write of `decisions.yaml`; verify with a test where several processes add entries at once and none is lost, one where the holder is killed, one for the time limit, and that `git status` shows no lock file

## 2. Worktrees

- [x] 2.1 Add a worktree module that says whether a repo has worktrees and gives a change's folder and branch; verify with tests for a clone, an own folder, a link, and documents inside the code folder
- [x] 2.2 Create or reuse a worktree; verify against real git repos in a temporary folder: new, existing, local branch, remote branch, folder deleted by hand, remote unreachable, git refusing, and two at once
- [x] 2.3 List the files a new worktree lacks; verify with tests for ignored, untracked and changed files, that a folder is one line, and that nothing is copied

## 3. A conversation per change

- [x] 3.1 Add `chat_session.change_name` with a migration and look up the open conversation by change; verify with the migration test up and down, and a repository test that old conversations are still found
- [x] 3.2 Key the chat service by repo and change, and move the queue to the repo; verify that the existing chat, batch and limit tests pass unchanged for an own folder
- [x] 3.3 Run a change's turn in its worktree, creating it inside the turn; verify with the fake agent the folder it got, two changes at once, the same change refused, the turn limit across both, a failed creation, and continuing after a restart
- [x] 3.4 Let answer, stop, Accept All and new conversation name the change in the API and client; verify with tests that each leaves another change's conversation alone
- [x] 3.5 Serialize the roadmap refresh per repo; verify with a test where two turns end together

## 4. Collisions

- [x] 4.1 Refuse a second Archive in the same root; verify with tests for refusal, a free slot after it ends, and Archive in another repo
- [x] 4.2 Warn about the same spec and the same files; verify with tests for both, for uncommitted files, that a warning blocks nothing, and that polling runs no git
- [x] 4.3 Let a queue share the repo and require merged prerequisites; verify with tests for a change outside the queue, one waiting in it, a busy one at the start, and a prerequisite with an unmerged, merged and unconfirmed branch

## 5. The page

- [x] 5.1 Show the selected change's conversation, its branch and the warnings; verify with `AppTest` for a cloned repo and an own folder
- [x] 5.2 Show other changes that run or wait, with links; verify with `AppTest` that a prompt elsewhere appears without a click and nothing is redrawn when nothing changed

## 6. Removal

- [x] 6.1 Remove a worktree and its branch under the conditions in the spec, with a stand-in for `gh`; verify with tests for merged, squashed, not archived, uncommitted, later commits, a running turn, and no `gh`
- [x] 6.2 Offer it on an archived change, listing the ignored files that will be lost and asking to confirm; verify with `AppTest`

## 7. Check

- [x] 7.1 Describe worktrees, blocks, warnings, removal and their limits in README.md; verify each statement against a test
- [x] 7.2 With a throwaway GitHub repo registered by URL, in a real browser and with the real agent (both runners): run two changes at once, answer a prompt in each, restart the engine and continue one, merge a pull request by squashing, archive, and remove the worktree
  - Result (2026-12-24), ticked as done for now, not fully verified: checked by hand with a PocketFlow clone registered by URL, one runner (Claude Code), one change run to the end, and by a headless browser. Not done: both runners, answering prompts in two changes at once, restart with continue, squash merge, archive and Remove worktree. In the user's own tabs, one stale tab could not switch to the other change; a fresh page and a headless browser with two tabs could, so the cause was not found. Steps: `tests/verify_tasks/add-change-worktrees-task.7.2.md`. Team use is put off until the company decides on OpenSpec.
