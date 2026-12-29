# Design

## Context

See proposal.md. `destructive.py` reads the text of a Bash call. It already lets an `rm`/`rmdir` through when every target is plainly in a scratch folder, by blanking that `rm` and judging what is left. This change adds two more kinds of cleanup to the same step. Nothing here knows the real working folder or what a script does; the check is a precaution that errs towards asking.

## Goals / Non-Goals

**Goals:** let routine test cleanup through; keep anything that can reach beyond the working folder waiting; keep one place and one way of deciding.

**Non-Goals:** a settings page for the lists; reading scripts; resolving paths on disk.

## Decisions

1. **Same mechanism, more rules.** `_scratch_cleanup` becomes a short chain: the Docker rule, the temp rule (unchanged), the leftovers rule. Each returns true only when every target of that `rm` passes; any other word or flag keeps the call destructive. Alternative, a separate allow step after the match, rejected: two places to keep in step.
2. **Docker rule.** Applies when the words before `rm` are `docker`, `docker container` or `docker network`. Flags: `-f`/`--force` only. Each target must be a plain name or id (`[A-Za-z0-9][\w.-]*`): no `$`, backtick or glob. `volume`, `image` and `system` forms are not in the rule, so they stay destructive through the ordinary `rm` pattern. `docker compose down` with `-v`/`--volumes` becomes a new destructive pattern, because the first option answer promised that volumes ask.
3. **Leftovers rule.** Only relative paths, no leading `/` or `~`, no `..`, no `$`, no glob (one exception: a path component `NAME.egg-info` written literally; a `*` is not allowed). One path component must be in the fixed name list: `.pytest_cache`, `__pycache__`, `.mypy_cache`, `.ruff_cache`, `.tox`, `htmlcov`, `.coverage`, `build`, `dist`, `tmp`, or end in `.egg-info`; the components before it are plain names. Flags as for scratch cleanup.
4. **"Outside the working folder" is approximated by the text.** The check cannot see the folder, so a relative path is trusted only when no `cd` or `pushd` comes before it in the command; otherwise it is as if it pointed anywhere. Absolute paths are trusted only inside the scratch roots, as today. Alternative, resolving against the turn's folder, rejected for now: a command can change folder in ways the text hides, and the engine would have to pass the folder into a pure function.
5. **The `rm` must be the command itself.** It counts as cleanup only when nothing but shell words (`then`, `do`), `command`, `/bin/` or the Docker form stands before it in its own command. Behind `xargs`, `find -exec`, `ssh`, `docker exec`, `kubectl exec` or `git` with options, its targets or the place it runs are not what the text shows, so it waits; so does an `rm` in a quoted script or heredoc after such a command. Found by trying such commands during the final check: they had been let through. This also closes the same gap in the older scratch-folder rule.
6. **State.** None. No database or file is read or written.

## Risks / Trade-offs

- [A path in the list is real work, such as a `tmp` or `build` folder someone keeps] → it is removed without asking; git is the undo for tracked files, and the list is short and fixed. Documented.
- [A symlink named `build` points elsewhere] → `rm` removes the link, not the target, unless the path has a trailing slash after the link; the text check cannot see links. Documented as a limit of reading text.
- [A script the agent runs does the deleting] → not seen, as before.
- [Docker container names can be real containers the developer cares about] → by name only, `-f` only; bulk and volumes still ask. The developer chose this scope.
