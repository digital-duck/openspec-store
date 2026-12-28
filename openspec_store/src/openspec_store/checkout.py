"""The folder that holds the repo stores: create one (`setup`), connect one that exists (`connect`), back it up (`backup`).

A checkout is a git repo and not an OpenSpec root itself; each child folder with an `openspec/` folder is one store.
"""

from __future__ import annotations

import re
import subprocess
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Callable
from urllib.parse import urlsplit

import click

from . import locations, registry
from .register import ARCHIVE, store_id_of
from .visibility import Visibility, lookup

HOME = Path("~/openspec")
DEFAULT_NAME = "my-store"
README = """# {name}

OpenSpec specs and changes of my repos: one folder (a store) per repo, kept outside the code repos with [openspec-store](https://github.com/digital-duck/openspec-store).

Add a repo with `openspec-store register <folder or git URL> --store {name}`, or on the Settings page of the OpenSpec Console. Commit this checkout before the code repo.

## Repos

{begin}
{table}
{end}
"""
GITIGNORE = f"# where each repo's code is on this machine\n{locations.FILE}\n"


def check_url(url: str) -> str:
    """Refuse a URL that carries a secret, without repeating it: it would show in the process list and in logs."""
    if "://" in url:
        try:
            parts = urlsplit(url)
            secret = parts.password is not None or (parts.scheme.lower() in ("http", "https") and "@" in parts.netloc)
        except ValueError:
            raise click.ClickException("that is not a valid URL") from None
        if secret:
            raise click.ClickException("the URL carries a user name, password or token; leave it out and let git sign in")
    return url


def git(cwd: Path, *args: str) -> subprocess.CompletedProcess:
    try:
        return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True)
    except OSError as e:
        raise click.ClickException(f"cannot run git: {e}") from None


def _why(done: subprocess.CompletedProcess) -> str:
    return (done.stderr.strip() or done.stdout.strip() or f"exit code {done.returncode}")


def _git_ok(cwd: Path, *args: str) -> str:
    done = git(cwd, *args)
    if done.returncode:
        raise click.ClickException(f"git {args[0]} failed: {_why(done)}")
    return done.stdout.strip()


# --- setup

def check_new(folder: Path) -> None:
    if folder.is_symlink() or (folder.exists() and (not folder.is_dir() or any(folder.iterdir()))):
        raise click.ClickException(f"{folder} exists and is not empty; choose another folder, or use `openspec-store connect {folder}` if it is a store checkout")


def create(folder: Path) -> dict:
    """Make an empty checkout with one commit. A refused commit is reported; the checkout is usable without it."""
    check_new(folder)
    folder.mkdir(parents=True, exist_ok=True)
    _git_ok(folder, "init", "-q", "-b", "main")
    (folder / ".gitignore").write_text(GITIGNORE)
    (folder / "README.md").write_text(README.format(name=folder.name, begin=registry.BEGIN, table=registry.table([]), end=registry.END))
    registry.save(folder, [])
    _git_ok(folder, "add", "-A")
    done = git(folder, "commit", "-q", "-m", "Set up the store checkout")
    return {"folder": str(folder), "committed": done.returncode == 0, "problem": None if done.returncode == 0 else _why(done)}


# --- connect

@dataclass
class Found:
    id: str
    folder: str
    state: str = "available"        # available | registered | skipped
    reason: str = ""


def stores_in(checkout: Path) -> list[Found]:
    """The stores in the checkout, archived ones left out. The id is the store's own, else the registry's, else the folder's name."""
    named = {str(e.get("folder") or e["id"]): str(e["id"]) for e in registry.load(checkout)}
    found = []
    for child in sorted(checkout.iterdir()):
        if child.name.startswith(".") or child.name == ARCHIVE or child.is_symlink() or not (child / "openspec").is_dir():
            continue
        found.append(Found(store_id_of(child) or named.get(child.name) or child.name.replace("_", "-"), str(child)))
    return found


def open_checkout(folder: Path) -> list[Found]:
    if not folder.is_dir():
        raise click.ClickException(f"{folder} is not a directory")
    found = stores_in(folder)
    if not found and not registry.path(folder).is_file():
        raise click.ClickException(f"{folder} is not a store checkout: it has no {registry.FILE} and no folder with an `openspec/` folder")
    return found


def connect(found: list[Found], wanted: list[str] | None, registered: dict[str, Path],
            register: Callable[[Found], None] | None) -> list[Found]:
    """Register the wanted stores (None: all). An id registered at another folder is left alone. `register` None: a dry run."""
    unknown = sorted(set(wanted or []) - {f.id for f in found})
    if unknown:
        raise click.ClickException(f"not in this checkout: {', '.join(unknown)}; it has {', '.join(f.id for f in found) or 'no stores'}")
    for f in found:
        at = registered.get(f.id)
        if at is not None and at.resolve() == Path(f.folder).resolve():
            f.state = "registered"
        elif wanted is not None and f.id not in wanted:
            continue
        elif at is not None:
            f.state, f.reason = "skipped", f"already registered at {at}"
        elif register:
            register(f)
            f.state = "registered"
        else:
            f.reason = "would be registered"
    return found


# --- backup

@dataclass
class State:
    folder: str
    remote: str | None
    branch: str | None
    uncommitted: list[str] = field(default_factory=list)
    unpushed: int = 0
    visibility: str | None = None    # public | not-public | unknown; None: not asked
    visibility_reason: str = ""

    @property
    def backed_up(self) -> bool:
        return bool(self.remote) and not self.uncommitted and not self.unpushed

    def data(self) -> dict:
        return {**asdict(self), "backed_up": self.backed_up}


def state(folder: Path) -> State:
    """Read from the checkout alone: it does not fetch."""
    top = git(folder, "rev-parse", "--show-toplevel")
    if top.returncode or Path(top.stdout.strip()).resolve() != folder.resolve():
        raise click.ClickException(f"{folder} is not a git checkout")
    url = git(folder, "remote", "get-url", "origin")
    branch = git(folder, "symbolic-ref", "--short", "HEAD").stdout.strip() or None
    listed = git(folder, "status", "--porcelain", "-z", "--untracked-files=all", "--no-renames").stdout
    behind = ["--not", "--remotes=origin"] if url.returncode == 0 else []
    count = git(folder, "rev-list", "--count", "HEAD", *behind)      # fails before the first commit: nothing to push yet
    return State(str(folder), locations.without_credentials(url.stdout.strip()) if url.returncode == 0 else None, branch,
                 [item[3:] for item in listed.split("\0") if item], int(count.stdout) if count.returncode == 0 else 0)


def check_remote(folder: Path, url: str) -> bool:
    """Whether `url` still has to be set. A different remote is refused, never replaced."""
    now = state(folder).remote
    if now and not locations._same(now, url):
        raise click.ClickException(f"{folder} already has the remote {now}; change it with git if that is what you want")
    return not now


def refusal(seen: Visibility) -> str:
    if seen.public:
        return "the remote repo is public, so anyone could read the store; nothing was pushed. Use --allow-public if that is what you want"
    return f"could not find out whether the remote repo is private ({seen.reason}); nothing was pushed. Use --allow-public to push anyway"


def backup(folder: Path, remote: str | None = None, push: bool = False, allow_public: bool = False,
           ask: Callable[[str | None], Visibility] = lookup) -> State:
    before = state(folder)
    new = check_remote(folder, remote) if remote else False
    target = remote or before.remote
    seen = ask(target) if target and (push or remote) else None     # a plain look stays quick and offline
    if push:
        if not target:
            raise click.ClickException("the checkout has no remote; pass --remote URL")
        if not before.branch:
            raise click.ClickException("the checkout is not on a branch; nothing was pushed")
        if seen.status != "not-public" and not allow_public:
            raise click.ClickException(refusal(seen))
    if new:
        _git_ok(folder, "remote", "add", "origin", remote)
    if push:
        if before.uncommitted:
            _git_ok(folder, "add", "-A")
            _git_ok(folder, "commit", "-q", "-m", f"Back up {len(before.uncommitted)} file(s)")
        _git_ok(folder, "push", "-u", "origin", "HEAD")
    after = state(folder)
    if seen:
        after.visibility, after.visibility_reason = seen.status, seen.reason
    return after


def clone_target(url: str) -> Path:
    name = re.split(r"[/:]", url.rstrip("/"))[-1].removesuffix(".git")
    if name in ("", ".", "..") or name.startswith("-"):
        raise click.ClickException("cannot tell the repo's name from that URL; pass --folder")
    return HOME.expanduser() / name
