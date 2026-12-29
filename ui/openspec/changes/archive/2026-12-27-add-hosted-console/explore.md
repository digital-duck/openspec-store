# Exploration: a hosted OpenSpec Console (2026-12-26)

For the owner's decision on priorities and cost. Nothing is designed or built. "Recommended" marks a suggestion, not a
decision. Prices are deliberately not quoted: check current provider pricing before choosing.

## The four questions

1. Where can the Console be used remotely, by one person?
2. What does a team mode for several users need?
3. Where does the database live after SQLite becomes PostgreSQL?
4. Where do `openspec-store` and `graph-store` live (GitHub, an object store, or both)?

## What the code says today

| Fact | Where | Why it matters |
|---|---|---|
| The engine answers 403 to any Host or Origin that is not 127.0.0.1, localhost or ::1 | `api.py` middleware `local_only`; `bind_host` defaults to 127.0.0.1 | This is the only access control there is. A hosted engine needs real authentication, not a wider allow-list |
| The agent is `claude -p` (or the Agent SDK) run as a subprocess in the developer's checkout | `chat.py`, `runner/`, setting `runner` | Hosting the Console means hosting a shell that runs model-chosen commands |
| Accept All and the destructive check read the text of a command | `destructive.py` | A guard against slips, not a sandbox. It cannot protect a shared host |
| Conversation state is held in the engine process: the live turn, the queue, Accept All, Sync Now | `chat.py` (`_Live`, `_Queue`) | One user's session must stay on one engine process. No round-robin across instances |
| Records carry `user_id` and `workspace_id` | `db/models.py` | The data model is ready for several users. The engine is not: `user_id` is not taken from a login |
| Database access goes through SQLModel and Alembic; `PRAGMA` is confined to `db/session.py` | `db/`, `tests/test_portability.py` | The move to PostgreSQL is mostly configuration. The portability guard was written for it |
| Each change has its own worktree and branch `openspec/<change>` under `worktree_dir` | `worktrees.py` | Two users on the same change would share one folder and one branch |
| Git and the `openspec/` folders are canonical; the database holds the Chat Log and turn costs | `config.yaml` context | Losing the database loses history, not decisions |
| Sizes: graph-store `.git` is 8.5 MB; the local data folder is 43 MB | measured | Small. Storage is not the cost driver |

## The real problem: hosting a sandbox, not a website

```
  browser --> [ auth ] --> Streamlit pages --> FastAPI engine --> claude -p --> shell
                                                    |                            |
                                                    v                            v
                                                 database                checkout + git
                                                                      + the user's secrets
```

Almost everything to the left of the engine is ordinary. The arrow into the shell is the hard part: the agent can read
and change anything its account can. For one trusted user on their own machine that is fine. For several users on a
shared host it needs an isolation boundary (a container or VM per user or per session), a non-root account, no host
secrets in reach, and a limit on network and CPU. The database choice matters much less.

## Question 1: remote use by one person

| Option | What it is | Cost and effort | Catches |
|---|---|---|---|
| A. Reach your own machine | Keep running on the workstation. Reach it with a private network (Tailscale or WireGuard), an SSH tunnel, or a Cloudflare Tunnel with access control | Near zero; hours | The machine must be on. The engine stays loopback-only if the tunnel ends on the machine. Exposing it without a login is unsafe |
| B. One small server | One VM runs the Console, `claude`, the checkouts and SQLite in WAL mode. Reached through HTTPS and a login in front | One small VM; a day or two | You own patching, backups and the Claude login on that VM |
| C. Container image | B packaged so it can move between providers | Adds a Dockerfile and volumes | Worth it only when B is repeated |

Recommended first step: A. It answers "use it remotely" at once, adds no code, and shows how much you use it away from
the desk before paying for a server. Streamlit and the engine have no login, so anything public needs one in front
(a tunnel's access policy, or an authenticating reverse proxy).

## Question 2: team mode

What changes, in order of difficulty:

1. **Identity.** A login (OIDC or a GitHub sign-in) in front, and the engine reads the user from a trusted header and sets
   `user_id`. The loopback guard is replaced by "only the proxy may reach the engine".
2. **Per-user workspace.** One checkout and worktree folder per user. Branch names include the user, or a change is
   locked to one user at a time, so two people do not edit the same `openspec/<change>` branch.
3. **Per-user agent credentials.** Each user signs in to Claude with their own account or key. A shared login is a
   terms-of-use question to settle with Anthropic before it is a technical one.
4. **Isolation.** A container per user (or per session) around the engine and the agent. This is the largest piece.
5. **Git credentials.** Per-user tokens or a deploy key, never the host's.
6. **Quotas and cost.** The Console records turn costs already; a limit per user is new.
7. **Permissions between users.** Who may read whose Chat Log. The Chat Log filters by store and repo today, not by user.

Two shapes are possible:

```
 Shape X: one shared engine                 Shape Y: one instance per user
 +------------------------+                 +----------+ +----------+
 | engine (many users)    |                 | engine U1| | engine U2|   <- same code as today
 | sessions in memory     |                 +----+-----+ +----+-----+
 | needs user routing,    |                      |            |
 | per-user sandboxes     |                      +-----+------+
 +-----------+------------+                            v
             v                                  shared PostgreSQL
        database                               (user_id, workspace_id)
```

Shape Y reuses what exists: it is the "two instances" you already run, with a login in front and a container each.
Memory-held state stays safe because each user has their own process. Shape X is cheaper per user at scale but
needs the engine rewritten around users. Recommended: Y first.

## Question 3: the database

Needed only when several engine processes on different machines share data. One host with SQLite in WAL mode (done in
`use-wal-for-sqlite`) already handles several tabs and several instances on that host. Shape Y with all instances on one
VM can stay on SQLite for a long time, but one file per user is the simplest of all.

| Option | Good for | Catches |
|---|---|---|
| Stay on SQLite, one file per user | Shape Y on one VM | No shared view across users; no cross-user Chat Log |
| PostgreSQL on the same VM | Cheapest shared database | You run backups and upgrades |
| Managed PostgreSQL (a cloud provider's, or a serverless Postgres service) | Little operations work | A monthly floor cost; the engine needs a network path to it; check region and latency |

Work for the move, whichever host: a PostgreSQL driver; run the Alembic migrations on it; remove the `connect` listener
for non-SQLite (it already does nothing there); test the Chat Log queries and the JSON columns; a data copy from SQLite
(small, tens of MB). Backups matter more than the host: a nightly dump to an object store is the usual pattern.
Recommended: decide the database after the sandbox decision, not before.

## Question 4: where the stores live

Git is the sync protocol and the source of truth, so an object store (S3-style) is the wrong home for the repositories
themselves: it has no merge, no history, and no `git clone`.

| Thing | Recommended home | Why |
|---|---|---|
| `openspec-store` (public tooling and published stores) | GitHub, as now | Public; PyPI already ships the package |
| `graph-store` (private per-repo stores, including `ui`) | A private git host: GitHub private repo, or a self-hosted git (Gitea/Forgejo) if you want the data off GitHub | The hosted Console clones it per user, so it needs a stable HTTPS or SSH remote and a credential per user |
| Database backups, exported Chat Logs, large attachments | An object store | This is what an object store is good at; cheap and versioned |
| A mirror of the git repos | Optional: a second git remote or a bucket of `git bundle` files | Protects against losing the only remote |

"Both GitHub and an object store" works if the object store holds backups and artifacts, and GitHub holds the repos.

## Phased path

```
 Phase 0  (now)     use it remotely via private network or tunnel        no code
 Phase 1            one small server, login in front, SQLite, one user   packaging, docs
 Phase 2            instance per user in containers, login sets user_id  identity, isolation
 Phase 3            shared PostgreSQL, cross-user Chat Log, quotas       migration, permissions
 Phase 4 (maybe)    one shared engine for many users (shape X)           large engine change
```

Each phase stands alone, and stopping after any one of them is a finished state.

## Risks and unknowns

- **Isolation is the cost driver**, in effort and in money (a container or VM per user). It is also the main security risk.
- **Claude credentials** in a team are unsettled: personal accounts or keys per user, or an organization arrangement.
  Needs a check with Anthropic's current terms.
- **Streamlit has no built-in login or user model.** The pages would need identity passed from the proxy.
- **Long turns** hold a connection and a process; hosts that sleep idle services will cut them off.
- **Worktree collisions** between users on the same change (see the table above).
- **Unverified:** how the pages behave behind a proxy with a path prefix, and how the engine's origin check should be
  replaced. Neither has been tried.

## Decisions for the owner

Answer inline after each [REPLY].

1. **Who uses it, and when?** Only you from elsewhere (stop at phase 0 or 1), or a team (phase 2 and up)? How many users?

   [REPLY] currently 1 user - myself, but I develop from 2 locations

2. **Monthly budget:** near zero (phase 0), a small server (phase 1), or per-user containers (phase 2)?

   [REPLY] I prefer a small server in cloud, leaving the server at home running all the time, is not a good idea

3. **Trust:** are the other users people you trust with a shell on the host, or must they be isolated from each other?

   [REPLY] ignore team mode for now, if my team at work decides to adopt OpenSpec, then I will design/build it at workplace, this exploration is for my private projects only.

4. **Claude accounts:** one per user, or a shared one?

   [REPLY] 1 per user

5. **Data location:** is the private `graph-store` allowed on GitHub's private repos, or must it be self-hosted?

   [REPLY] use github for now

## What this exploration does not do

It does not create a proposal, specs or tasks, and it makes no code change. When priorities are chosen, the next step
is a proposal for the chosen phase only.
