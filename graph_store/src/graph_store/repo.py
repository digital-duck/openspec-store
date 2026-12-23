"""Which OpenSpec root a `--repo` value means, and writing a file there."""

from __future__ import annotations

import json
import os
import re
import subprocess
import tempfile
from datetime import date
from pathlib import Path

import click


def openspec_list(path: Path) -> dict:
    """`openspec list --json` run in `path`; its `root` is the OpenSpec root that folder uses."""
    try:
        done = subprocess.run(["openspec", "list", "--json"], cwd=path, capture_output=True, text=True, timeout=30)
        data = json.loads(done.stdout)
    except FileNotFoundError:
        raise click.ClickException("the `openspec` command is not on PATH") from None
    except (OSError, subprocess.SubprocessError, ValueError) as e:
        raise click.ClickException(f"`openspec list --json` failed in {path}: {e}") from None
    return data if isinstance(data, dict) else {}


def resolve_root(value: str, stores: dict[str, Path]) -> Path:
    """The root for a registered store id, else for a directory, as OpenSpec itself resolves it (a `store:` line is followed)."""
    if value in stores:
        return stores[value].resolve()
    path = Path(value).expanduser()
    if not path.is_dir():
        raise click.ClickException(f"{value!r} is neither a registered store id nor a directory")
    data = openspec_list(path)
    root = data.get("root")
    if not isinstance(root, dict) or not root.get("path"):
        reasons = " ".join(s.get("message", "") for s in data.get("status") or [] if isinstance(s, dict))
        raise click.ClickException(f"no OpenSpec root for {value!r}. {reasons}".strip())
    return Path(root["path"]).resolve()


def snapshot_path(root: Path, name: str) -> Path:
    """`openspec/roadmaps/<today>-<name>.graph.yaml`. OpenSpec does not read that folder."""
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
        raise click.ClickException(f"snapshot name {name!r} must be kebab-case, such as mvp-1")
    return root / "openspec" / "roadmaps" / f"{date.today().isoformat()}-{name}.graph.yaml"


def create_new(target: Path, text: str) -> None:
    """Write a file that must not exist yet; a failed write leaves none behind."""
    target.parent.mkdir(exist_ok=True)
    try:
        out = target.open("x", encoding="utf-8")
    except FileExistsError:
        raise click.ClickException(f"snapshot {target} already exists; choose another name") from None
    try:
        with out:
            out.write(text)
    except BaseException:
        target.unlink(missing_ok=True)
        raise


def write_atomically(target: Path, text: str) -> None:
    """Replace `target` in one step, so a failed write leaves the previous file."""
    handle, name = tempfile.mkstemp(dir=target.parent, prefix=f".{target.name}-", suffix=".tmp")
    temp = Path(name)
    try:
        with os.fdopen(handle, "w", encoding="utf-8") as out:
            out.write(text)
        temp.chmod(0o644)  # mkstemp makes it private; this file is committed like any other
        temp.replace(target)
    finally:
        temp.unlink(missing_ok=True)
