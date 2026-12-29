# Proposal

## Why

One repo can run one agent turn at a time, in one folder and one conversation. A team sharing one engine would block each other all day. This is the first of four steps to team use (see explore.md): changes of one repo get their own folder, branch and conversation, and the engine blocks or warns where work would collide.

## What Changes

For a repo that was **cloned from a URL** (its code is under `OPENSPEC_UI_WORKTREE_DIR`):

- Each change gets its own git worktree and branch, made at its first turn, and its own conversation.
- Turns of different changes can run at the same time, within the existing limit on running turns.
- A second turn on the same change, or a second Archive in the same store, is blocked, saying what is in the way.
- The page warns when two open changes modify the same spec, or two branches touch the same files.
- The page shows which other changes are running or waiting for an answer.
- A new worktree lists the files it lacks compared with the clone, such as `.env`. Nothing is copied.
- A worktree can be removed from the page once its pull request is merged and the change archived.
- A queued change is skipped while a change it must start after is not merged, because its code would be missing.

For every repo: writers of `decisions.yaml` take a lock, so that two engines cannot lose each other's entries.

**A repo registered from the developer's own folder works as before:** one folder, one conversation, one turn.

**Out of scope:** login and names per person, so for now "someone else" means another turn; who may answer a prompt; hosting on ECS; Bedrock; a waiting line for turns over the limit; Commit, Push or pull request buttons (the change's owner does these); copying secrets or building environments; worktrees for `graph-store`.

**Checkpoints touched:** none are added, changed or removed. A warning never waits for an answer.

## Capabilities

### New Capabilities
- `change-worktrees`: a separate folder and branch per change for cloned repos, from creation to removal, and warnings where changes overlap.

### Modified Capabilities
- `agent-runner`: where the agent works, and conversations and turns per change in a cloned repo; one archive at a time.
- `agent-console`: what waits elsewhere in the repo is visible; an unmerged prerequisite counts as not done.
- `audit-trail`: decision writers take turns.

## Impact

- `openspec-ui`: chat service, API and client (requests name the change), chat panel and Console page, decisions, a new worktree module, one database migration (a nullable column), tests and README.
- Uses `git`, and `gh` (GitHub CLI) only to confirm a merge. No new Python dependency, no change to `graph-store`.
- Follows `add-console-actions`, which must be archived first.
