"""Register a code repo as a openspec-store store and move its local OpenSpec content into it (`openspec-store register`)."""

from __future__ import annotations

import re
import shutil
import subprocess
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

import click
import yaml

from . import locations, registry

POINTER = "store: {id}\n\nschema: spec-driven\n"
TOOLING_ID = "openspec-store"          # the tooling's own store: it is never removed or published
ARCHIVE = "ARCHIVE"
ENTRY_FILE = "registry-entry.yaml"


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


def store_id_of(folder: Path) -> str | None:
    """The id a store folder gives itself in `.openspec-store/store.yaml`."""
    meta = folder / ".openspec-store" / "store.yaml"
    declared = re.search(r"^id:\s*(\S+)", meta.read_text(), re.M) if meta.is_file() else None
    return declared.group(1) if declared else None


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


# --- removal: `register --id ID --remove` -----------------------------------------------------------------------------------------
# move_to_archive, save_entry and drop_registry_entry are shared with `publish`, which archives a store the same way.

def move_to_archive(folder: Path, target: Path) -> None:
    """Move the store folder to `target` (ARCHIVE/<date>-<id>/) with every file, untracked ones too. A plain rename, never a delete."""
    target.parent.mkdir(exist_ok=True)
    folder.rename(target)


def save_entry(target: Path, entry: dict, extra: dict | None = None) -> None:
    """Keep the store's registry entry (no local path) in the archived folder."""
    (target / ENTRY_FILE).write_text(yaml.safe_dump({**entry, **(extra or {})}, sort_keys=False, allow_unicode=True))


def drop_registry_entry(checkout: Path, store_id: str) -> str:
    """Take the store out of the registry and the README table; returns what happened to the table (`updated`, `no markers`, ...)."""
    stores = [e for e in registry.load(checkout) if e["id"] != store_id]
    registry.save(checkout, stores)
    return registry.update_readme(checkout, stores)


@dataclass
class Removal:
    store_id: str
    checkout: Path
    folder: Path                       # <checkout>/<folder>, the store to archive
    target: Path                       # <checkout>/ARCHIVE/<date>-<id>
    entry: dict | None                 # its registry entry
    registered: bool                   # OpenSpec on this machine lists it
    repo: Path | None = None           # the code repo whose config gets restored
    config_text: str = ""              # what it gets
    skipped: str = ""                  # why no config is restored


def plan_removal(store_id: str, checkout: Path, registered: dict[str, Path]) -> Removal:
    """Check that the store can be archived and read all that is needed; changes nothing."""
    check_id(store_id)
    if store_id == TOOLING_ID:
        raise click.ClickException(f"{TOOLING_ID!r} is the tooling itself and cannot be removed")
    entry = next((e for e in registry.load(checkout) if e["id"] == store_id), None)
    folder = checkout / str((entry or {}).get("folder") or store_id)
    declared = store_id_of(folder)
    tooling = registered.get(TOOLING_ID)
    if (folder.parent != checkout or folder.name in ("..", ARCHIVE) or folder.is_symlink() or not (folder / "openspec").is_dir()
            or (declared and declared != store_id) or (tooling and folder.resolve() == tooling.resolve())):
        raise click.ClickException(f"no store folder for {store_id!r} in {checkout}")
    if store_id in registered and registered[store_id].resolve() != folder.resolve():
        raise click.ClickException(f"store id {store_id!r} is registered at {registered[store_id]}, not at {folder}")
    target = checkout / ARCHIVE / f"{date.today().isoformat()}-{store_id}"
    if target.exists() or target.is_symlink():
        raise click.ClickException(f"{target} already exists; move it away first")
    r = Removal(store_id, checkout, folder, target, entry, store_id in registered)

    recorded = locations.load(checkout).get(store_id)
    if not recorded:
        r.skipped = "no code location is recorded"
    elif not Path(recorded).is_dir():
        r.skipped = f"the code folder {recorded} is missing"
    elif pointed_at(Path(recorded)) != store_id:
        r.skipped = f"{recorded} has no `store: {store_id}` line"
    else:
        r.repo = Path(recorded)
        config = folder / "openspec" / "config.yaml"
        r.config_text = (_without_store_line(config.read_text()) if config.is_file() else "") or "schema: spec-driven\n"
    return r


def apply_removal(r: Removal) -> tuple[list[str], list[str]]:
    """Archive the store; return (messages, steps that failed after the move). Nothing is deleted or committed."""
    out: list[str] = []
    failed: list[str] = []
    if r.registered:
        done = _run(["openspec", "store", "unregister", r.store_id], r.checkout)     # never `store remove`: it deletes
        if done.returncode:
            raise click.ClickException(f"openspec store unregister failed: {(done.stderr or done.stdout).strip()}")
        out.append(f"unregistered store {r.store_id!r}")
    try:
        move_to_archive(r.folder, r.target)
    except OSError as e:
        state = "nothing was changed"
        if r.registered:
            done = _run(["openspec", "store", "register", str(r.folder), "--id", r.store_id], r.checkout)
            if done.returncode:
                state = f"register it again with: openspec store register {r.folder} --id {r.store_id}"
        raise click.ClickException(f"cannot move {r.folder} to {r.target}: {e}; {state}") from None
    out.append(f"archived {r.folder} -> {r.target}")

    def drop_entry() -> str:
        if r.entry is None:
            return f"{registry.FILE} had no entry for {r.store_id!r}"
        save_entry(r.target, r.entry)
        outcome = drop_registry_entry(r.checkout, r.store_id)
        return f"registry: removed from {registry.FILE}; README table {outcome}"

    def drop_location() -> str:
        locations.forget(r.checkout, r.store_id)
        return f"location: removed from {locations.FILE}"

    def restore_config() -> str:
        config = r.repo / "openspec" / "config.yaml"
        config.write_text(r.config_text)
        return f"restored {config}"

    steps = [(f"update {registry.FILE} and the README table", drop_entry),
             (f"remove {r.store_id!r} from {locations.FILE}", drop_location)]
    if r.repo:
        steps.append((f"restore {r.repo / 'openspec' / 'config.yaml'} from {r.target / 'openspec' / 'config.yaml'}", restore_config))
    for label, step in steps:
        try:
            out.append(step())
        except (OSError, click.ClickException) as e:
            failed.append(f"{label}: {e}")
    return out, failed
