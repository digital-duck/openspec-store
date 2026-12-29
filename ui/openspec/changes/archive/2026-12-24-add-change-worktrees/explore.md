# Exploration: team use on a cloud VM (2026-12-23), the starting point of this change

This note covers the whole path to team use. This change is only its first step: a worktree per change, with contention rules.

## The question

Support the Agent SDK beside `claude -p`, and host the runner on a cloud VM so a team can use it together.

## Findings

**The Agent SDK runner exists** (`agent/sdk_runner.py`, chosen in Settings or by `OPENSPEC_UI_RUNNER=sdk`). It was checked against the real SDK on 2026-12-22; its tests use a fake. It still starts a Claude Code process. Hosting does not depend on it, but per-turn environments and external transcript storage (`SessionStore`) make it the better fit for a server.

**What breaks if today's engine is simply shared:**

- `user_id` is one engine-wide setting, so everyone's decisions carry the same name.
- There is one conversation per repo. Anyone can answer anyone's permission prompt, and Accept All applies to everyone.
- Agents run as the engine's OS account. An agent allowed to run `curl` could call the engine and approve its own requests.
- One turn runs per code folder, so teammates block each other.
- Both runners remove `ANTHROPIC_API_KEY` and `ANTHROPIC_AUTH_TOKEN`, and the `agent-runner` spec requires subscription sign-in. Anthropic's terms do not allow serving other users through one person's subscription.
- The engine accepts only loopback host names.
- `decisions.py` reads the file, changes it and writes it back without a lock. The write is atomic, but two writers at once can lose an entry.

## Decided (Wen)

| Topic | Decision |
|---|---|
| Use | Everyone works independently on the shared VM: explore, design, apply, archive |
| Contention | Warn or block when it exists |
| Agents | The backend decides how many are needed and starts them; users do not manage them |
| First users | A small trusted team, so sandboxes come last |
| Pull requests | Raised on the target (code) repo, not on `graph-store` |
| `decisions.yaml` | Stays one file per store. Writers take a lock: the first wins, the others wait for its release |
| Sign-in | Okta SSO |
| Commit, push, pull request | The change's owner does all three, under their own account, in the target repo and in `graph-store` |
| Where worktrees are used | Only for a repo cloned from a URL. A developer's own folder is worked in directly, as today |
| Files git does not track (`.env`, environments) | Set up by people, not copied by the engine |
| Removing a worktree | After the merge |
| Model access | AWS inference profile (Bedrock); an LLM gateway is another option |

## What follows from the decisions (proposed)

**Worktrees are for the code repo only.** With no pull request on `graph-store`, the VM keeps one shared store checkout. Each change already has its own folder there, everyone sees the current documents, and one `decisions.yaml` works.

```text
 code repo:   worktree + branch per change  --> pull request on the target repo
 graph-store: one shared checkout           --> committed and pushed by the owner, no pull request
```

**Clone or own folder.** Clones go under `OPENSPEC_UI_WORKTREE_DIR`, so the engine can tell them by location and needs no "server mode" switch. On the VM every repo is registered by URL. So this change does not let a developer run several changes at once in their own folder; one turn per code folder still applies there.

**Committing in the shared `graph-store` checkout:**

- Commit only the change's own folder (and `decisions.yaml` when it changed), never everything: others have work in progress.
- All share one branch, so a push also publishes teammates' unpushed commits, under their own names. Accepted.
- Whoever commits `decisions.yaml` includes other people's entries; each entry has its own `by`.

**A new worktree's missing files.** The engine lists the ignored files the clone has and the worktree lacks. It copies nothing.

**Removing a worktree.** Order: merge, archive, remove. Ask GitHub for the pull request's state, since git alone can miss a squash merge. A worktree with uncommitted or unpushed work is kept, and the user is told.

**The decisions lock is held only while the file is written,** not while a question waits for its answer; otherwise one unanswered question would stop every decision in the store. It must be on a separate lock file, because saving replaces `decisions.yaml`. Edits by hand or by an agent do not take the lock.

**Contention rules.** The unit is the change, not the repo.

| Step | Same change, someone else active | Different changes |
|---|---|---|
| Explore | allowed (own conversation) | allowed |
| Design | block, naming who | warn if both modify the same spec |
| Apply | block, naming who | warn if both branches touch the same files |
| Archive | block | block: one archive at a time per store, since it writes the main specs |

- A block lasts while a turn runs or waits for an answer. Afterwards a teammate is told who worked on it last and may go on.
- A teammate may stop an abandoned turn, recorded under their name. No timeout.
- Only the person who started a turn answers its permission prompts; Accept All belongs to that person's conversation.
- Archive normally follows the merge of the code pull request, or the main specs describe code that is not there yet.

**Agents.** One per active turn, up to a limit set by the size of the VM. On a server a turn over the limit waits in line and shows its position. Today's rule is "refused, not queued" (`agent-runner`, Running turns are limited).

**Sign-in and model access are separate.** Okta says who the person is; the server's AWS role pays for and reaches the model.

- Okta sits in front of the page (a proxy or load balancer). The engine must verify the identity it is given, in a way an agent on the same machine cannot forge.
- Bedrock: the AWS variables are not removed from the agent's environment today. To check: whether the sign-in test (`claude auth status`) passes with Bedrock, and how a profile's ARN is chosen as the model.
- LLM gateway: would need `ANTHROPIC_BASE_URL` and probably a token, which both runners remove today.
- Git credentials are personal. Proposed: one Linux account per teammate, the engine starting each agent under its owner's account. Then one person's agent cannot read another's credentials, worktrees or `.env`. The engine needs permission to start processes as other users, and the store checkout needs group access. To confirm: that the company allows such accounts.
- Everyone shares one AWS identity, so usage per person comes from our turn log.

## Plan

1. **This change:** worktree and branch per change, conversations per change (and per person's exploration), contention rules, the lock on `decisions.yaml`. Testable on one machine with a repo registered by URL; work in one's own folder does not change.
2. **Identity:** Okta, a real name on every action, engine calls an agent cannot forge, and (proposed) a Linux account per teammate with their own git credentials.
3. **Server mode:** Bedrock or gateway, SDK runner, waiting line, Postgres.
4. **Sandboxes:** a container per turn, before opening it beyond the trusted team.

## Answered last (Wen)

- **Where it runs:** one shared engine for the team, likely as a web app on AWS ECS. The company also uses Coder for Linux environments.
- **Model access:** Bedrock first.

What this means for later steps:

- With ECS there is no VM with a Linux account per person, so the proposal under step 2 must be looked at again: accounts inside the container, or a container per person.
- Owners have no terminal on ECS. They would commit and push by asking the agent, so step 2 needs each person's GitHub sign-in.
- A container's own disk is lost when it is replaced. Clones, worktrees, the store checkout and sessions need a lasting volume.

## Out of scope for this change

Login, cloud hosting, Linux accounts, model credentials, sandboxes. Commits, pushes and pull requests stay with the owner; the Console adds no button for them.
