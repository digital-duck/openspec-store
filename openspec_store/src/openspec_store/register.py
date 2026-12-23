"""Register a code repo as a openspec-store store and move its local OpenSpec content into it (`openspec-store register`)."""

from __future__ import annotations

import re
import shutil
import subprocess
from dataclasses import dataclass, field
from pathlib import Path

import click

POINTER = "store: {id}\n\nschema: spec-driven\n"


def default_id(repo: Path) -> str:
    """The last path component, lower-cased, with anything but letters, digits and '-' turned into '-' (SPL.py -> spl-py)."""
    return re.sub(r"[^a-z0-9-]+", "-", repo.resolve().name.lower()).strip("-")


def pointed_at(repo: Path) -> str | None:
    """The store id in the repo's `store:` line, if it has one."""
    return _store_line(repo / "openspec" / "config.yaml")


def check_id(store_id: str) -> str:
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", store_id):
        raise click.ClickException(f"invalid store id {store_id!r}: use lower-case letters, digits and '-'")
    return store_id


def _local(repo: Path) -> list[Path]:
    """Local OpenSpec content that would win over a `store:` line: capability folders and change folders."""
    out: list[Path] = []
    for kind in ("specs", "changes"):
        folder = repo / "openspec" / kind
        if folder.is_dir():
            for p in sorted(folder.iterdir()):
                if p.name.startswith("."):
                    continue
                # the archive folder itself stays; its children move one by one
                out += sorted(p.iterdir()) if p.name == "archive" and kind == "changes" else [p]
    return out


def _store_line(config: Path) -> str | None:
    if not config.is_file():
        return None
    m = re.search(r"^store:\s*(\S+)", config.read_text(), re.M)
    return m.group(1) if m else None


def _without_store_line(text: str) -> str:
    return re.sub(r"^store:.*\n?", "", text, flags=re.M).lstrip("\n")


@dataclass
class Plan:
    repo: Path
    store_id: str
    folder: Path                                   # <checkout>/<id>
    moves: list[tuple[Path, Path]] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)
    create_store: bool = True
    only_locate: bool = False                      # already registered: just record where the code is
    config_text: str = "schema: spec-driven\n"     # the new store's openspec/config.yaml


def plan(repo: Path, store_id: str, checkout: Path, registered: dict[str, Path]) -> Plan:
    repo = repo.resolve()
    if not repo.is_dir():
        raise click.ClickException(f"{repo} is not a directory")
    folder = checkout / store_id
    p = Plan(repo, store_id, folder)
    config = repo / "openspec" / "config.yaml"
    local = _local(repo)

    pointed = _store_line(config)
    if pointed and pointed != store_id:
        raise click.ClickException(f"{config} already points at store {pointed!r}; remove that line first or use --id {pointed}")
    if pointed and not local:
        if store_id not in registered and not (folder / "openspec" / "config.yaml").is_file():
            raise click.ClickException(f"{repo} points at store {store_id!r}, which is not registered and not in {checkout}")
        p.create_store = False
        p.only_locate = True
        return p
    if store_id in registered and registered[store_id].resolve() != folder.resolve():
        raise click.ClickException(f"store id {store_id!r} is already registered at {registered[store_id]}; choose another --id")
    if folder.exists() and (folder / "openspec" / "config.yaml").is_file():
        p.create_store = False
        p.notes.append(f"store folder {folder} exists: adding to it")
    elif folder.exists() and any(folder.iterdir()):
        raise click.ClickException(f"{folder} exists and is not an OpenSpec root; move it away or use another --id")

    if config.is_file() and not pointed and p.create_store:
        p.config_text = _without_store_line(config.read_text())
        p.notes.append("the repo's config.yaml (context, rules) becomes the store's config.yaml")

    for item in local:
        rel = item.relative_to(repo / "openspec")
        dest = folder / "openspec" / rel
        if dest.exists():
            raise click.ClickException(f"cannot migrate {item}: {dest} already exists")
        p.moves.append((item, dest))
    return p


def _run(cmd: list[str], cwd: Path) -> subprocess.CompletedProcess:
    try:
        return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=300)
    except (OSError, subprocess.SubprocessError) as e:
        raise click.ClickException(f"{' '.join(cmd)} failed: {e}")


def _remove_local(repo: Path, item: Path) -> None:
    """Delete a migrated path from the code repo: `git rm` when tracked (so the deletion is staged), else plain removal."""
    _run(["git", "rm", "-r", "-q", "--ignore-unmatch", "--", str(item)], repo)
    if item.exists():
        shutil.rmtree(item) if item.is_dir() else item.unlink()


def apply(p: Plan, register: bool = True) -> list[str]:
    """Do the plan; return the messages to print."""
    out: list[str] = []
    if p.create_store:
        (p.folder / ".openspec-store").mkdir(parents=True, exist_ok=True)
        (p.folder / ".openspec-store" / "store.yaml").write_text(f"version: 1\nid: {p.store_id}\n")
        (p.folder / "openspec" / "specs").mkdir(parents=True, exist_ok=True)
        (p.folder / "openspec" / "changes" / "archive").mkdir(parents=True, exist_ok=True)
        (p.folder / "openspec" / "config.yaml").write_text(p.config_text)
        out.append(f"created store {p.folder}")
    if register:
        done = _run(["openspec", "store", "register", str(p.folder), "--id", p.store_id], p.folder.parent)
        if done.returncode:
            raise click.ClickException(f"openspec store register failed: {(done.stderr or done.stdout).strip()}")
        out.append(f"registered store {p.store_id!r}")
    for src, dest in p.moves:
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(src, dest) if src.is_dir() else shutil.copy2(src, dest)
        _remove_local(p.repo, src)
        out.append(f"moved {src.relative_to(p.repo)} -> {dest.relative_to(p.folder.parent)}")
    for leftover in ("changes/archive", "changes", "specs"):    # emptied folders would still shadow the store
        folder = p.repo / "openspec" / leftover
        if p.moves and folder.is_dir() and all(f.name == ".gitkeep" for f in folder.iterdir()):
            for keep in folder.iterdir():
                _remove_local(p.repo, keep)
            if folder.is_dir():    # `git rm` of the last tracked file already removed it
                folder.rmdir()
    config = p.repo / "openspec" / "config.yaml"
    config.parent.mkdir(parents=True, exist_ok=True)
    config.write_text(POINTER.format(id=p.store_id))
    out.append(f"wrote {config}")
    return out


def validate(p: Plan) -> tuple[bool, str]:
    done = _run(["openspec", "validate", "--all", "--strict"], p.folder)
    return done.returncode == 0, (done.stdout + done.stderr).strip()
