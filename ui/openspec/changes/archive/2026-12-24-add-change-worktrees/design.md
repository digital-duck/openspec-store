# Design

## Context

See proposal.md for why, and explore.md for the four steps and the decisions behind them.

- `ChatService` keeps one `_Live` record per repo: conversation, running flag, pending requests, Accept All, queue. The code folder comes from `graph-store locations`. `_check_room` already refuses two turns in one folder.
- Claude Code keeps a session under the folder it ran in, so a conversation cannot simply move to another folder.
- `graph-store register <url>` clones into `OPENSPEC_UI_WORKTREE_DIR` (default `~/openspec/worktree`), which the engine reads as `Settings.worktree_dir` but does not use yet.
- A change's documents are in the store checkout, outside the code repo, shared by all changes.
- `decisions.py` replaces the file atomically without a lock. Inside one engine its calls run on one event loop and cannot interleave, so the case at risk is two engine processes, for example during a redeployment.

Where it will run: one shared engine, probably on AWS ECS, with Bedrock. Neither is built here, but the design must fit.

## Goals / Non-Goals

**Goals:** several changes of a cloned repo at once; no silent collisions; no lost work; own folders exactly as today.

**Non-Goals:** more than one engine on the same clones; detecting work done outside the Console; per-person rules (step 2).

## Decisions

**1. The location decides, not a mode.** A repo has worktrees when its resolved code folder is inside `worktree_dir` and its OpenSpec root is not inside that code folder. Otherwise it works as today. *Alternative:* a setting; rejected, it could disagree with how the repo was registered. *Why the second condition:* with documents inside the code repo every worktree would hold its own copy, and the page would show the wrong one.

**2. A `_Live` per slot.** The key becomes `(repo, change)` for repos with worktrees and `(repo, None)` for others and for work with no change selected. Everything per conversation follows from that. The queue moves to a record per repo, since it spans changes. Requests that act on a conversation (stop, Accept All, new, and a queue for its Accept All) take an optional `change`, ignored for own folders. An answer needs none: the id of the request it answers is unique. An archived change whose worktree is gone uses the repo's conversation, because its agent session belonged to that folder. A change that is only planned gets its worktree at its first turn too.

**3. Folder and branch.** `<worktree_dir>/.changes/<clone folder>/<change>`, branch `openspec/<change>`. It is outside the clone, so the folder check keeps working unchanged. Starting point, in order: the local branch, the remote branch of that name, the remote's default branch.

**4. The worktree is made inside the turn,** after the slot is taken and before the agent starts. `git fetch` can outlast the page's 15-second request, so `send` returns first and a failure ends the turn as an error in the chat. Git calls on one clone are serialized and never prompt for credentials. *Alternative:* create it on a button; rejected as one more step to forget.

**5. Missing files** come from `git status --porcelain --ignored` in the clone: names only, folders collapsed, logged as a warning in the conversation. The list includes an `openspec/config.yaml` that registering created and nobody committed.

**6. Blocking.** Same slot: the running flag. Archive: a slot records that its turn was sent by `/openspec-archive-change`, and a second one for the same root is refused. "Archive it" typed in free words is not recognized. Checks and taking the slot stay in one step with no `await` between, as today.

**7. Warnings.** Same spec: compare the folder names under `specs/` of open changes, on each view. Same files: for each worktree, files changed since it left the default branch plus uncommitted ones; computed when a turn ends or on first view after a restart, and kept in memory, so polling runs no git.

**8. Merged means GitHub says so.** `gh pr list --head openspec/<change> --state merged --json headRefOid`, asked only when removing a worktree or checking a prerequisite. Git alone cannot recognize a squash merge, and a branch with no commits looks merged. The branch tip must equal one of the `headRefOid`s, which also covers unpushed commits (a `gh` too old for that field is asked for `commits`, whose last one is the same). Without `gh`, or on another host, the answer is "not confirmed" and the page shows the git commands. *Alternative:* the GitHub API with a token; rejected, the engine should hold no token.

**9. Removal is a click.** `git worktree remove` without `--force` refuses uncommitted work but deletes ignored files such as `.env` silently, so the page lists those first. The local branch is deleted afterwards.

**10. The queue stays one at a time,** each change in its worktree. A prerequisite must be merged, because the next worktree starts from the default branch. *Alternative:* start from the prerequisite's branch; rejected, it stacks pull requests and makes a rejected one spread.

**11. The decisions lock** is `flock` on a separate file, since saving replaces `decisions.yaml`. The file is in the checkout's `.git` folder (beside `decisions.yaml` if there is none), so it is never committed and is on the same disk for every engine. The system frees it when a process dies. Waiting is limited to 10 seconds. Edits by hand or by an agent do not take it.

**12. Refreshing the roadmap** after a turn is serialized per repo, since two turns can now end together.

**Where state lives**

| State | Place |
|---|---|
| Code of a change | git: its branch and worktree |
| Documents, decisions | the store checkout, as before |
| Which worktrees exist | git (`git worktree list`), not stored again |
| Conversation of a change | database: new nullable `chat_session.change_name` |
| Running turns, queue, warnings | engine memory; lost on restart |

**Thin client.** The view gains `branch`, `worktree`, `warnings` and `others` (`change`, `running`, `waiting`). The page only shows them, so a React page needs nothing more.

## Risks / Trade-offs

- [What was said while exploring is not in the change's conversation] → Save exploration writes `explore.md`, which the change's turns read.
- [Each worktree needs disk and its own environment] → named on creation; removed after the merge.
- [Allow rules in an ignored `.claude/settings.local.json` are missing in a worktree] → listed; more prompts until added.
- [A forgotten prompt blocks its change] → shown on every page of the repo; anyone can stop the turn.
- [Several agents write to one store checkout] → each change has its own folder; Archive is one at a time. An agent that edits another change's documents is not prevented.
- [An agent leaves its worktree] → not prevented here; needs sandboxes (step 4).
- [Agents share one account and its git credentials] → must not be opened to a team before step 2.
- [On ECS a container's own disk is lost] → step 3 must put clones, worktrees, the store checkout and Claude Code's session folder on a lasting volume, and run a single engine.

## Migration Plan

1. Run the migration: it adds a nullable column. Existing conversations have no change and stay as they are.
2. Repos already cloned from a URL start using worktrees at the next turn of a change. Uncommitted work in the clone stays there and is listed as missing.

Rollback: revert the code. The column can stay, and branches and worktrees are ordinary git.
