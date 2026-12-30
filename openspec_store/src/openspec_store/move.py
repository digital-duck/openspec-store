"""Move a store from one checkout to another (`openspec-store move`); the gates apply when the target is public.

`make_plan` resolves the two checkouts and reads the store's registry entry; `check` runs the gates (refusals, visibility, audit) and
changes nothing; `steps` lists what a move would do.
"""

from __future__ import annotations

import json
import shutil
import subprocess
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path
from typing import Callable

import click

from . import audit, locations, registry
from .register import ARCHIVE, ENTRY_FILE, TOOLING_ID, check_id, drop_registry_entry, move_to_archive, save_entry
from .visibility import NOT_PUBLIC, Lookups, Visibility


@dataclass
class Plan:
    store_id: str
    source: Path                       # the checkout the store is in
    target: Path                       # the checkout it moves to
    entry: dict | None                 # its row in the source registry
    registered_at: Path | None         # where `openspec store list` has it on this machine
    today: str = field(default_factory=lambda: date.today().isoformat())

    @property
    def folder(self) -> str:
        return str((self.entry or {}).get("folder") or self.store_id)

    @property
    def src_dir(self) -> Path:
        return self.source / self.folder

    @property
    def dst_dir(self) -> Path:
        return self.target / self.folder

    @property
    def archive_dir(self) -> Path:
        return self.source / ARCHIVE / f"{self.today}-{self.store_id}"

    @property
    def target_subject(self) -> str:
        return f"{self.store_id}: move: from {self.source.name}"

    @property
    def source_subject(self) -> str:
        return f"{self.store_id}: move: to {self.target.name}"


def make_plan(store_id: str, registered: dict[str, Path], from_: Path | None = None, to: Path | None = None,
              today: str | None = None) -> Plan:
    """Resolve source and target. `registered` is what `openspec store list` says on this machine (id -> store folder)."""
    check_id(store_id)
    if from_ is None:
        if store_id not in registered:
            raise click.ClickException(f"store {store_id!r} is not registered on this machine; register it, or pass --from PATH")
        source = registered[store_id].parent
    else:
        source = from_
    if to is None:
        if TOOLING_ID not in registered:
            raise click.ClickException("no openspec-store checkout is registered; pass --to PATH or run `openspec store register PATH`")
        target = registered[TOOLING_ID].parent
    else:
        target = to
    source, target = Path(source).resolve(), Path(target).resolve()
    entry = next((e for e in registry.load(source) if e["id"] == store_id), None)
    plan = Plan(store_id, source, target, entry, registered.get(store_id))
    if today:
        plan.today = today
    return plan


def _git(cwd: Path, *args: str) -> subprocess.CompletedProcess:
    try:
        return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.SubprocessError) as e:
        return subprocess.CompletedProcess(["git", *args], 1, "", str(e))


def is_checkout(folder: Path) -> bool:
    """`folder` is the top of a git working tree."""
    done = _git(folder, "rev-parse", "--show-toplevel") if folder.is_dir() else None
    return bool(done and done.returncode == 0 and Path(done.stdout.strip()).resolve() == folder.resolve())


def refusals(plan: Plan) -> list[str]:
    """Why the store cannot be moved at all. An empty list means nothing stands in the way."""
    out: list[str] = []
    sid = plan.store_id
    if sid == TOOLING_ID:
        out.append(f"{sid!r} is the tooling itself, not a store to move")
    if plan.source == plan.target:
        out.append(f"the source and the target are the same checkout ({plan.source})")
    src_ok = is_checkout(plan.source)
    if not src_ok:
        out.append(f"the source {plan.source} is not a git checkout")
    if plan.entry is None:
        out.append(f"{registry.path(plan.source)} has no entry for {sid!r}")
    folder = plan.src_dir
    if plan.folder in ("", ".", "..", ARCHIVE) or "/" in plan.folder or "\\" in plan.folder:
        out.append(f"the registry gives {plan.folder!r} as the store folder, which is not a folder name")
    elif folder.is_symlink() or not (folder / "openspec").is_dir():
        out.append(f"there is no store folder {folder} (a store has an `openspec/` folder)")
    else:
        if plan.registered_at and plan.registered_at.resolve() != folder.resolve():
            out.append(f"{sid!r} is registered at {plan.registered_at}, not at {folder}")
        if src_ok:
            dirty = [ln for ln in _git(plan.source, "status", "--porcelain", "--untracked-files=all", "--", plan.folder).stdout.splitlines() if ln.strip()]
            if dirty:
                shown = ", ".join(ln[3:] for ln in dirty[:5]) + (f" and {len(dirty) - 5} more" if len(dirty) > 5 else "")
                out.append(f"the store has uncommitted changes in {plan.source}: {shown}; commit or discard them first")
    if plan.archive_dir.exists() or plan.archive_dir.is_symlink():
        out.append(f"{plan.archive_dir} already exists; move it away first")
    if not is_checkout(plan.target):
        out.append(f"the target {plan.target} is not a git checkout")
    elif not registry.path(plan.target).is_file():
        out.append(f"the target {plan.target} has no {registry.FILE}")
    else:
        if plan.dst_dir.exists() or plan.dst_dir.is_symlink():
            out.append(f"the target already has a folder {plan.dst_dir}")
        if any(e["id"] == sid for e in registry.load(plan.target)):
            out.append(f"the target's {registry.FILE} already has an entry for {sid!r}")
    return out


@dataclass
class Report:
    plan: Plan
    problems: list[str]                # refusals: always stop a move
    visibility: Visibility | None      # the code repo; None when not asked (--force, or the target is not public)
    findings: list[audit.Finding]
    forced: bool = False
    target: Visibility | None = None   # the target checkout's own repo
    gated: bool = True                 # the visibility check and the audit apply: the target is, or may be, public

    @property
    def visibility_ok(self) -> bool:
        return self.visibility is None or self.visibility.public

    @property
    def ok(self) -> bool:
        """Nothing stops the move: no refusal, and the visibility check and the audit pass, were forced, or do not apply."""
        return not self.problems and (not self.gated or self.forced or (self.visibility_ok and not self.findings))

    def lines(self) -> list[str]:
        p = self.plan
        out = [f"store     : {p.store_id}", f"from      : {p.source}", f"to        : {p.target}"]
        out += [f"refused   : {m}" for m in self.problems]
        if self.target is not None:
            out.append(f"target    : {'public' if self.target.public else 'not public' if self.target.status == NOT_PUBLIC else 'not known to be private'}"
                       + (f" ({self.target.reason})" if self.target.reason else ""))
        if not self.gated:
            out += ["visibility: not checked (the target is not public)", "audit     : not needed (the target is not public)", "result    : ok"]
            return out
        if self.visibility is None:
            out.append("visibility: skipped (--force)")
        elif self.visibility.public:
            out.append("visibility: public")
        else:
            out.append(f"visibility: NOT public ({self.visibility.reason})" if self.visibility.status == NOT_PUBLIC
                       else f"visibility: could not be confirmed ({self.visibility.reason})")
        out.append("audit     : clean" if not self.findings else f"audit     : {len(self.findings)} finding(s)")
        out += [f"  {f}" for f in self.findings]
        if self.ok and self.forced and (self.findings or not self.visibility_ok or self.visibility is None):
            out.append("result    : ok, forced (the gates above were not enforced)")
        else:
            out.append("result    : ok" if self.ok else "result    : blocked")
        return out


def nonpublic_stores(plan: Plan, lookups: Lookups) -> list[tuple[str, str | None]]:
    """(id, url) of the other stores in the source registry whose code repo is not shown to be public (a failed lookup counts)."""
    others = [e for e in registry.load(plan.source) if e["id"] != plan.store_id and e.get("url")]
    lookups.prefetch(e["url"] for e in others)
    return [(e["id"], e["url"]) for e in others if not lookups(e["url"]).public]


def remote_url(checkout: Path) -> str | None:
    """The address of the checkout's `origin`, or None when it has none."""
    done = _git(checkout, "remote", "get-url", "origin")
    return done.stdout.strip() or None if done.returncode == 0 else None


def check(plan: Plan, force: bool = False, lookups: Lookups | None = None) -> Report:
    """Run every gate and report them together. Changes nothing.

    The visibility check (the code repo must be public) and the audit protect a public target. They apply unless the target's own
    repo is shown to be not public; a target with no remote, or whose visibility cannot be read, is treated as possibly public.
    """
    lookups = lookups or Lookups()
    problems = refusals(plan)
    url = remote_url(plan.target) if is_checkout(plan.target) else None
    target = lookups(url) if url else Visibility("unknown", "the target has no `origin` remote")
    if target.status == NOT_PUBLIC:
        return Report(plan, problems, None, [], forced=force, target=target, gated=False)
    vis = None if force else lookups((plan.entry or {}).get("url"))
    findings = audit.scan(plan.src_dir, nonpublic_stores(plan, lookups)) if (plan.src_dir / "openspec").is_dir() else []
    return Report(plan, problems, vis, findings, forced=force, target=target)


LOCAL_ONLY = "ignored by git: stays on this machine only"


def _ignored(checkout: Path, path: str) -> bool:
    """Whether git would refuse to add `path`. A tracked path is never reported as ignored."""
    return _git(checkout, "check-ignore", "-q", "--", path).returncode == 0


def _archive_ignored(plan: Plan) -> bool:
    # Asked about a file inside, so that an `ARCHIVE/` rule matches before the folder exists.
    return _ignored(plan.source, f"{ARCHIVE}/{plan.archive_dir.name}/{ENTRY_FILE}")


def steps(plan: Plan, has_location: bool = False, commit: bool = True, forced: bool = False) -> list[str]:
    """What a move does, in order; used by --dry-run."""
    body = " The message says the gates were forced." if forced else ""
    out = [f"copy      {plan.src_dir} -> {plan.dst_dir}"]
    if has_location:
        out.append(f"location  move the {plan.store_id!r} entry of {locations.FILE} from {plan.source.name} to {plan.target.name}")
    out += [f"register  openspec store unregister {plan.store_id}, then register {plan.dst_dir} --id {plan.store_id}",
            f"archive   {plan.src_dir} -> {plan.archive_dir} (with {ENTRY_FILE}: moved_to, moved_on)"
            + (f"; {LOCAL_ONLY}" if _archive_ignored(plan) else ""),
            f"registry  remove {plan.store_id!r} from {plan.source.name}'s {registry.FILE}; add it to {plan.target.name}'s",
            "readme    regenerate the table in both checkouts"]
    if commit:
        out += [f"commit    {plan.target.name}: \"{plan.target_subject}\"", f"commit    {plan.source.name}: \"{plan.source_subject}\".{body}"]
    else:
        out.append("commit    none (--no-commit): the changes stay staged")
    return out


# --- apply: every step records its own undo before it runs, so a failure at any point can be rolled back --------------------------

class MoveFailed(click.ClickException):
    """A step failed. The message says what was undone and, if an undo failed too, what is left to do by hand."""


def _openspec(*args: str, cwd: Path) -> subprocess.CompletedProcess:
    try:
        return subprocess.run(["openspec", *args], cwd=cwd, capture_output=True, text=True, timeout=120)
    except (OSError, subprocess.SubprocessError) as e:
        return subprocess.CompletedProcess(["openspec", *args], 127, "", f"cannot run openspec: {e}")


def _registered_path(cwd: Path, store_id: str) -> Path | None:
    out = _openspec("store", "list", "--json", cwd=cwd)
    try:
        for entry in json.loads(out.stdout).get("stores", []):
            if entry.get("id") == store_id and entry.get("root"):
                return Path(entry["root"])
    except (ValueError, AttributeError):
        pass
    return None


def _tree(folder: Path) -> dict[str, bytes]:
    return {p.relative_to(folder).as_posix(): p.read_bytes() for p in sorted(folder.rglob("*")) if p.is_file() and not p.is_symlink()}


class _Backup:
    """The bytes of some files (or their absence), to put back on failure."""

    def __init__(self, *files: Path) -> None:
        self.saved = {f: (f.read_bytes() if f.is_file() else None) for f in files}

    def restore(self) -> None:
        for f, data in self.saved.items():
            if data is None:
                f.unlink(missing_ok=True)
            else:
                f.write_bytes(data)


def _git_ok(cwd: Path, *args: str) -> str:
    done = _git(cwd, *args)
    if done.returncode:
        raise RuntimeError(f"git {' '.join(args[:2])} failed in {cwd}: {(done.stderr or done.stdout).strip()}")
    return done.stdout


def _commit_paths(checkout: Path, names: list[str]) -> list[str]:
    """The paths a commit may name: those that exist, or that git still tracks (a moved folder is gone from disk).

    An ignored archive folder is left out, since `git add` fails on it. Any other ignored path still fails the move:
    leaving the moved store or the registry out of the commit without a word would lose it from git.
    """
    return [n for n in names if _git(checkout, "ls-files", "--", n).stdout.strip()
            or ((checkout / n).exists() and not (n.startswith(f"{ARCHIVE}/") and _ignored(checkout, n)))]


def apply(plan: Plan, *, commit: bool = True, forced_note: str = "") -> list[str]:
    """Move the store. Call only after `check` passed (or was forced). Returns what was done; never pushes.

    On any failure the steps already done are undone in reverse; if an undo fails too, the error names what is left.
    """
    done: list[str] = []
    warnings: list[str] = []
    undo: list[tuple[str, Callable[[], None]]] = []
    current = ["the first step"]
    sid, src, dst = plan.store_id, plan.src_dir, plan.dst_dir
    entry = dict(plan.entry or {})
    src_loc, dst_loc = plan.source / locations.FILE, plan.target / locations.FILE
    had_location = sid in locations.load(plan.source)
    registered_before = plan.registered_at is not None
    created_archive_root = not (plan.source / ARCHIVE).exists()
    dst_existed, archive_existed = dst.exists(), plan.archive_dir.exists()
    files = _Backup(registry.path(plan.source), registry.path(plan.target), plan.source / "README.md", plan.target / "README.md", src_loc, dst_loc)
    heads: dict[Path, str] = {}

    def step(label: str, action: Callable[[], None], reverse: Callable[[], None]) -> None:
        current[0] = label
        undo.append((f"undo: {label}", reverse))          # recorded first: a half-done step is also undone
        action()
        done.append(label)

    def copy() -> None:
        shutil.copytree(src, dst, symlinks=True)
        if _tree(src) != _tree(dst):
            raise RuntimeError(f"the copy of {src} differs from the original")

    def uncopy() -> None:
        if dst.exists() and not dst_existed:             # never remove what was there before
            shutil.rmtree(dst)

    def move_location() -> None:
        if had_location:
            locations.record(plan.target, sid, Path(locations.load(plan.source)[sid]))
            locations.forget(plan.source, sid)

    def register() -> None:
        if registered_before:
            out = _openspec("store", "unregister", sid, cwd=plan.target)
            if out.returncode:
                raise RuntimeError(f"openspec store unregister failed: {(out.stderr or out.stdout).strip()}")
        out = _openspec("store", "register", str(dst), "--id", sid, cwd=plan.target)
        if out.returncode:
            raise RuntimeError(f"openspec store register failed: {(out.stderr or out.stdout).strip()}")

    def unregister() -> None:
        now = _registered_path(plan.source, sid)
        if now is not None and now.resolve() == src.resolve():
            return                                                                   # still (or again) registered where it was
        if now is not None:
            _openspec("store", "unregister", sid, cwd=plan.source)                   # never `store remove`: it deletes
        if registered_before:
            out = _openspec("store", "register", str(src), "--id", sid, cwd=plan.source)
            if out.returncode:
                raise RuntimeError(f"register it again with: openspec store register {src} --id {sid}")

    def archive() -> None:
        move_to_archive(src, plan.archive_dir)
        save_entry(plan.archive_dir, entry, {"moved_to": plan.target.name, "moved_on": plan.today})

    def unarchive() -> None:
        if plan.archive_dir.exists() and not archive_existed and not src.exists():
            (plan.archive_dir / ENTRY_FILE).unlink(missing_ok=True)
            plan.archive_dir.rename(src)
        if created_archive_root and (plan.source / ARCHIVE).is_dir() and not any((plan.source / ARCHIVE).iterdir()):
            (plan.source / ARCHIVE).rmdir()

    def rows() -> None:
        outcomes = {plan.source: drop_registry_entry(plan.source, sid)}
        there = registry.upsert(registry.load(plan.target), entry)
        registry.save(plan.target, there)
        outcomes[plan.target] = registry.update_readme(plan.target, there)
        for checkout, outcome in outcomes.items():
            if outcome == "no markers":                       # a README that has no table to keep: say so, do not fail the move
                warnings.append(f"warning: {checkout / 'README.md'} has no registry table markers, so its table was not updated")

    def commit_in(checkout: Path, names: list[str], subject: str) -> None:
        paths = _commit_paths(checkout, names)
        heads[checkout] = _git_ok(checkout, "rev-parse", "HEAD").strip()
        _git_ok(checkout, "add", "-A", "--", *paths)
        if commit:
            body = ["-m", forced_note] if forced_note else []
            _git_ok(checkout, "commit", "-q", "-m", subject, *body, "--", *paths)

    def uncommit(checkout: Path, names: list[str]) -> None:
        head = heads.get(checkout)
        if head:
            _git(checkout, "reset", "-q", "--soft", head)
            for name in names:                                    # one by one, and even a path that is gone from disk and index:
                _git(checkout, "reset", "-q", head, "--", name)    # it is matched against the commit, so a staged deletion is undone

    t_names = [plan.folder, registry.FILE, "README.md"]
    s_names = [plan.folder, f"{ARCHIVE}/{plan.archive_dir.name}", registry.FILE, "README.md"]
    try:
        step("copy the store to the target", copy, uncopy)
        step("move the recorded code folder", move_location, lambda: None)           # restored with the files below
        step("register the id at the target", register, unregister)
        step("archive the source folder", archive, unarchive)
        step("update both registries and README tables", rows, lambda: None)
        step("commit in the target" if commit else "stage in the target", lambda: commit_in(plan.target, t_names, plan.target_subject),
             lambda: uncommit(plan.target, t_names))
        step("commit in the source" if commit else "stage in the source", lambda: commit_in(plan.source, s_names, plan.source_subject),
             lambda: uncommit(plan.source, s_names))
        if _archive_ignored(plan):
            warnings.append(f"note: {plan.archive_dir} is {LOCAL_ONLY}")
    except Exception as e:                                        # any step: undo what was done, newest first
        left: list[str] = []
        for label, reverse in reversed(undo):
            try:
                reverse()
            except Exception as again:                            # noqa: BLE001 - say what is left, go on undoing
                left.append(f"{label} ({again})")
        try:
            files.restore()
        except OSError as again:
            left.append(f"restore the registries, README tables and locations files ({again})")
        text = f"move failed while trying to {current[0]}: {e}"
        raise MoveFailed(text + ("; everything was undone" if not left else "; NOT undone, finish by hand: " + "; ".join(left))) from None
    return done + warnings
