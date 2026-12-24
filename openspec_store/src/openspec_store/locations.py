"""Where each store's code is on this machine (`repo.locations.yaml` in the checkout), and cloning a repo given as a URL."""

from __future__ import annotations

import os
import re
import subprocess
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit

import click
import yaml

from .repo import write_atomically

FILE = "repo.locations.yaml"
HEADER = "# Where each store's code is on this machine. Written by `openspec-store register`; ignored by git.\n\n"
CLONE_DIR_VAR = "OPENSPEC_UI_WORKTREE_DIR"
CLONE_DIR_DEFAULT = "~/openspec/worktree"


def load(checkout: Path) -> dict[str, str]:
    f = checkout / FILE
    try:
        data = yaml.safe_load(f.read_text(encoding="utf-8")) if f.is_file() else None
    except (OSError, ValueError, yaml.YAMLError) as e:
        raise click.ClickException(f"cannot read {f}: {e}") from None
    if data is None:
        return {}
    found = data.get("locations") if isinstance(data, dict) else None
    if not isinstance(found, dict) or any(not isinstance(v, str) for v in found.values()):
        raise click.ClickException(f"{f} is malformed: expected `locations:` mapping store ids to folders")
    return {str(k): v for k, v in found.items()}


def record(checkout: Path, store_id: str, repo: Path) -> None:
    found = load(checkout)
    found[store_id] = str(repo.resolve())
    write_atomically(checkout / FILE, HEADER + yaml.safe_dump({"locations": found}, sort_keys=True, allow_unicode=True))


def forget(checkout: Path, store_id: str) -> None:
    """Drop the store's recorded code folder; nothing is written when there is none."""
    found = load(checkout)
    if found.pop(store_id, None) is not None:
        write_atomically(checkout / FILE, HEADER + yaml.safe_dump({"locations": found}, sort_keys=True, allow_unicode=True))


def is_url(value: str) -> bool:
    """A URL with a scheme, or git's `user@host:path` form. Anything else is a folder."""
    return bool(re.match(r"[a-z][a-z0-9+.-]*://", value, re.I) or re.match(r"[\w.-]+@[\w.-]+:", value))


def without_credentials(url: str) -> str:
    """Drop the user and token of an http(s) URL, and the password of any other; an SSH user name stays."""
    parts = urlsplit(url)
    if not parts.scheme or "@" not in parts.netloc:
        return url
    user, _, host = parts.netloc.rpartition("@")
    if parts.scheme.lower() not in ("http", "https"):
        host = f"{user.split(':')[0]}@{host}"
    return urlunsplit(parts._replace(netloc=host))


def clone_dir() -> Path:
    return Path(os.environ.get(CLONE_DIR_VAR) or CLONE_DIR_DEFAULT).expanduser().resolve()


def clone_target(url: str) -> Path:
    name = re.split(r"[/:]", url.rstrip("/"))[-1].removesuffix(".git")
    if name in ("", ".", ".."):
        raise click.ClickException(f"cannot tell the repo's name from {without_credentials(url)!r}")
    return clone_dir() / name


def _git(cwd: Path, *args: str) -> str | None:
    try:
        done = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.SubprocessError):
        return None
    return done.stdout.strip() if done.returncode == 0 else None


def _identity(url: str) -> tuple[str, str]:
    """(host, path) of a repo URL, so the https, ssh and `user@host:path` forms of one repo compare equal.

    The scheme, user, password, port, a trailing slash and `.git` do not say which repo it is. The host is lower-cased; the path
    is not, because a server may tell `O/R` from `o/r`.
    """
    url = url.strip()
    scp = re.fullmatch(r"(?:[^@/\s]+@)?([^:/\s]+):(?!//)(.+)", url) if "://" not in url else None
    if scp:
        host, path = scp.group(1), scp.group(2)
    else:
        parts = urlsplit(url)
        host, path = parts.hostname or "", parts.path
    return host.lower(), path.strip("/").removesuffix(".git").strip("/")


def _same(a: str, b: str) -> bool:
    ida, idb = _identity(a), _identity(b)
    if ida[0] and idb[0]:  # two URLs with a host: the repo is host and path, in any form
        return ida == idb and bool(ida[1])
    def plain(url: str) -> str:  # a folder or file:// URL has no host: compare as written, minus credentials, slash and `.git`
        return without_credentials(url).rstrip("/").removesuffix(".git")
    return plain(a) == plain(b) and bool(plain(a))


def already_cloned(url: str, target: Path) -> bool:
    """False if `target` is free, True if it is a clone of `url`; otherwise refuse."""
    if not target.exists() and not target.is_symlink():
        return False
    if target.is_dir():
        top = _git(target, "rev-parse", "--show-toplevel")
        origin = _git(target, "config", "--get", "remote.origin.url")
        if top and Path(top).resolve() == target.resolve() and origin and _same(origin, url):
            return True
    raise click.ClickException(f"{target} exists and is not a clone of {without_credentials(url)}; move it away or set {CLONE_DIR_VAR}")


def clone(url: str, target: Path) -> None:
    """Clone with the user's own git setup; its output and any prompt go to the terminal. Credentials are not kept."""
    target.parent.mkdir(parents=True, exist_ok=True)
    try:
        done = subprocess.run(["git", "clone", "--", url, str(target)])
    except OSError as e:
        raise click.ClickException(f"cannot run git: {e}") from None
    if done.returncode:
        raise click.ClickException(f"git clone of {without_credentials(url)} failed; nothing was registered")
    clean = without_credentials(url)
    if clean != url and _git(target, "remote", "set-url", "origin", clean) is None:
        raise click.ClickException(f"cloned into {target}, but could not remove the credentials from its origin; fix that and register the folder")
