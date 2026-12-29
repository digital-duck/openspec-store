"""`openspec-store` command line: install the openspec-store skill into Claude Code and check the setup.

    openspec-store install-skill     put the skill in ~/.claude/skills (a symlink into the store checkout when one is registered)
    openspec-store status            say whether openspec, the store and the skill are in place
    openspec-store setup             create an empty checkout for your stores (~/openspec/my-store)
    openspec-store connect           use a checkout that exists: a folder, or a git URL to clone
    openspec-store backup            say whether a checkout is backed up to its remote; --push does it
    openspec-store register          add a code repo (folder or URL) to the store and record where its code is
    openspec-store register --id ID --remove   unregister a store and move it to ARCHIVE/
    openspec-store locations         list each store and where its code is
    openspec-store move              move a store to another checkout; into a public one only after checking it
    openspec-store roadmap           write a repo's roadmap (openspec/roadmap.graph.yaml)
    openspec-store evidence          report which tests cover which spec scenarios
    openspec-store ui                open the search page over the store (needs `pip install openspec-store[ui]`)

`graph-store` is the deprecated name of this command: same CLI, plus a notice on stderr.
"""

from __future__ import annotations

import importlib.util
import json
import os
import shlex
import shutil
import subprocess
import sys
from importlib import metadata
from pathlib import Path

import click

from . import __version__, checkout as co, evidence as ev, locations, move as mv, registry as store_registry, register as reg, repo as repos

SKILL = "openspec-store"
STORE_ID = "openspec-store"
OLD_NAME = "graph-store"      # the former package and skill


def claude_skills_dir() -> Path:
    """Claude Code's skills folder; honours CLAUDE_CONFIG_DIR like Claude Code does."""
    base = os.environ.get("CLAUDE_CONFIG_DIR")
    return (Path(base).expanduser() if base else Path.home() / ".claude") / "skills"


def skill_source() -> Path:
    """The skill that ships with this package: the packaged copy, else the repo checkout (editable install or tests)."""
    here = Path(__file__).resolve().parent
    for candidate in (here / "skills" / SKILL, here.parent.parent / "skills" / SKILL):
        if (candidate / "SKILL.md").is_file():
            return candidate
    raise click.ClickException(f"cannot find the packaged skill (skills/{SKILL}/SKILL.md); reinstall openspec-store")


def registered_store() -> Path | None:
    """The local checkout of the openspec-store store as the openspec CLI knows it, or None."""
    try:
        done = subprocess.run(["openspec", "store", "list", "--json"], capture_output=True, text=True, timeout=30)
        stores = json.loads(done.stdout).get("stores", [])
    except (OSError, subprocess.SubprocessError, ValueError, AttributeError):
        return None
    for store in stores:
        if store.get("id") == STORE_ID and store.get("root"):
            return Path(store["root"])
    return None


def openspec_version() -> str | None:
    try:
        done = subprocess.run(["openspec", "--version"], capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.SubprocessError):
        return None
    return done.stdout.strip() or None if done.returncode == 0 else None


def _files(folder: Path) -> dict[str, bytes]:
    return {str(p.relative_to(folder)): p.read_bytes() for p in sorted(folder.rglob("*")) if p.is_file()}


def same_content(a: Path, b: Path) -> bool:
    return a.is_dir() and b.is_dir() and _files(a) == _files(b)


def describe(dest: Path, expected: Path) -> str:
    """What is at `dest` compared with the skill `expected`."""
    if dest.is_symlink():
        if not dest.exists():
            return "broken link"
        return "linked, current" if same_content(dest.resolve(), expected) else "linked, differs from the expected skill"
    if dest.is_dir():
        return "copied, current" if same_content(dest, expected) else "copied, outdated"
    if dest.exists():
        return "not a directory"
    return "not installed"


def _remove(path: Path) -> None:
    if path.is_symlink() or path.is_file():
        path.unlink()
    else:
        shutil.rmtree(path)


def _store_skill(store: Path | None) -> Path | None:
    skill = store / "skills" / SKILL if store else None
    return skill if skill and (skill / "SKILL.md").is_file() else None


@click.group(context_settings={"help_option_names": ["-h", "--help"]})
@click.version_option(__version__, "-v", "--version", prog_name="openspec-store")
def main() -> None:
    """Install and check the openspec-store Claude Code skill (naming and commit rules for the shared OpenSpec store)."""


@main.command("install-skill", short_help='Install the openspec-store skill into Claude Code.')
@click.option("--mode", type=click.Choice(["auto", "link", "copy"]), default="auto", show_default=True,
              help="link = symlink into the registered store checkout (a git pull updates it); copy = a plain copy. "
                   "auto links when a checkout is registered and copies otherwise.")
@click.option("--skills-dir", type=click.Path(file_okay=False, path_type=Path), default=None,
              help="Claude Code skills folder (default: ~/.claude/skills, or $CLAUDE_CONFIG_DIR/skills).")
@click.option("--force", is_flag=True, help="Replace whatever is already installed under that name.")
@click.option("--dry-run", is_flag=True, help="Say what would happen and change nothing.")
def install_skill(mode: str, skills_dir: Path | None, force: bool, dry_run: bool) -> None:
    """Install the openspec-store skill into Claude Code."""
    skills_dir = skills_dir or claude_skills_dir()
    dest = skills_dir / SKILL
    store_skill = _store_skill(registered_store())
    if mode == "auto":
        mode = "link" if store_skill else "copy"
    if mode == "link":
        if store_skill is None:
            raise click.ClickException(
                "no registered openspec-store store with skills/openspec-store; register openspec_store/ "
                "(`openspec store register PATH`) or use --mode copy")
        origin = store_skill
    else:
        origin = skill_source()

    if mode == "link" and dest.is_symlink() and dest.exists() and dest.resolve() == origin.resolve():
        click.echo(f"already installed: {dest} -> {origin}")
        return
    if mode == "copy" and not dest.is_symlink() and same_content(dest, origin):
        click.echo(f"already installed: {dest} (copy, current)")
        return

    exists = dest.is_symlink() or dest.exists()
    if exists and not force:
        raise click.ClickException(f"{dest} already exists ({describe(dest, origin)}); use --force to replace it")

    verb = "link" if mode == "link" else "copy"
    if dry_run:
        click.echo(f"would {'replace' if exists else 'create'} {dest}: {verb} of {origin}")
        return
    skills_dir.mkdir(parents=True, exist_ok=True)
    if exists:
        _remove(dest)
    if mode == "link":
        dest.symlink_to(origin, target_is_directory=True)
        click.echo(f"installed: {dest} -> {origin}")
    else:
        shutil.copytree(origin, dest)
        click.echo(f"installed: {dest} (copy of {origin})")
    click.echo("Restart Claude Code (or start a new session) so it picks the skill up.")


def old_package_installed() -> bool:
    try:
        metadata.distribution(OLD_NAME)
    except metadata.PackageNotFoundError:
        return False
    return True


def leftovers(skills_dir: Path) -> list[str]:
    """What is left of the old `graph-store` tooling, each with the command that removes it. Removes nothing."""
    lines = []
    if old_package_installed():
        lines.append(f"old pkg  : {OLD_NAME} is installed; remove it with: pip uninstall {OLD_NAME}")
    skill = skills_dir / OLD_NAME
    if skill.is_symlink() or skill.exists():
        rm = "rm -r" if skill.is_dir() and not skill.is_symlink() else "rm"    # never recurse through a link
        lines.append(f"old skill: {skill}; remove it with: {rm} {shlex.quote(str(skill))}")
    return lines


@main.command(short_help='Check that openspec, the store and the skill are in place.')
@click.option("--skills-dir", type=click.Path(file_okay=False, path_type=Path), default=None,
              help="Claude Code skills folder (default: ~/.claude/skills, or $CLAUDE_CONFIG_DIR/skills).")
def status(skills_dir: Path | None) -> None:
    """Check that openspec, the store and the skill are in place (exit 1 if not)."""
    skills_dir = skills_dir or claude_skills_dir()
    ok = True

    version = openspec_version()
    click.echo(f"openspec : {version or 'NOT FOUND on PATH'}")
    ok &= version is not None

    store = registered_store()
    click.echo(f"store    : {store if store else 'NOT REGISTERED (git clone, then `openspec store register PATH`)'}")
    ok &= store is not None

    expected = _store_skill(store) or skill_source()
    state = describe(skills_dir / SKILL, expected)
    click.echo(f"skill    : {state}  ({skills_dir / SKILL})")
    ok &= state.endswith("current")

    for line in leftovers(skills_dir):
        click.echo(line)

    if not ok:
        raise SystemExit(1)


def registered_stores(strict: bool = False) -> dict[str, Path]:
    """Store id -> folder. If openspec cannot be asked: empty, or an error when `strict`."""
    try:
        done = subprocess.run(["openspec", "store", "list", "--json"], capture_output=True, text=True, timeout=30)
        stores = json.loads(done.stdout).get("stores", [])
    except (OSError, subprocess.SubprocessError, ValueError, AttributeError) as e:
        if strict:
            raise click.ClickException(f"cannot list the registered stores (`openspec store list --json`): {e}") from None
        return {}
    return {s["id"]: Path(s["root"]) for s in stores if s.get("id") and s.get("root")}


@main.command("setup", short_help="Create an empty checkout for your repo stores.")
@click.argument("folder", required=False, type=click.Path(path_type=Path))
@click.option("--dry-run", is_flag=True, help="Say what would happen and change nothing.")
@click.option("--json", "as_json", is_flag=True, help="Print JSON.")
def setup(folder: Path | None, dry_run: bool, as_json: bool) -> None:
    """Create FOLDER (default: ~/openspec/my-store), an empty checkout to register repos into: a git repo with one commit.

    Keep it private unless every repo in it is public, and back it up with `openspec-store backup`.
    """
    folder = (folder or co.HOME / co.DEFAULT_NAME).expanduser().absolute()
    co.check_new(folder)
    made = {"folder": str(folder), "committed": False, "problem": None} if dry_run else co.create(folder)
    if as_json:
        click.echo(json.dumps({**made, "dry_run": dry_run}, indent=2))
        return
    if dry_run:
        click.echo(f"would create the store checkout {folder}\ndry run: nothing changed")
        return
    click.echo(f"created {folder}")
    if made["problem"]:
        click.echo(f"warning: the first commit was refused: {made['problem']}", err=True)
    click.echo(f"Next: openspec-store register <folder or git URL> --store {folder}\n"
               f"Back it up: create an empty private repo, then openspec-store backup --store {folder} --remote <URL> --push")


@main.command("connect", short_help="Use a checkout that exists: a folder, or a git URL to clone.")
@click.argument("source")
@click.option("--folder", type=click.Path(path_type=Path), default=None, help="Where to clone a URL (default: ~/openspec/<repo name>).")
@click.option("--only", multiple=True, metavar="ID", help="Register only this store (repeatable).")
@click.option("--none", "none", is_flag=True, help="Register no store; list them.")
@click.option("--dry-run", is_flag=True, help="Say what would happen and change nothing.")
@click.option("--json", "as_json", is_flag=True, help="Print JSON.")
def connect(source: str, folder: Path | None, only: tuple[str, ...], none: bool, dry_run: bool, as_json: bool) -> None:
    """Register the stores of the checkout SOURCE, a folder or a git URL, with OpenSpec on this machine.

    A URL is cloned first, unless it already is. A store id that is registered at another folder is left as it is.
    """
    if only and none:
        raise click.UsageError("--only and --none exclude each other")
    is_url = locations.is_url(source)
    if folder and not is_url:
        raise click.UsageError("--folder is for a URL")
    cloned = True
    if is_url:
        co.check_url(source)
        target = (folder.expanduser().absolute() if folder else co.clone_target(source))
        cloned = locations.already_cloned(source, target)
        if not cloned and not dry_run:
            locations.clone(source, target)
    else:
        target = Path(source).expanduser().absolute()
    found: list[co.Found] = []
    if cloned or not dry_run:
        found = co.open_checkout(target)

        def register_one(f: co.Found) -> None:
            done = reg._run(["openspec", "store", "register", f.folder, "--id", f.id, "--yes"], target)
            if done.returncode:
                raise click.ClickException(f"openspec store register {f.id} failed: {(done.stderr or done.stdout).strip()}")

        co.connect(found, [] if none else list(only) or None, registered_stores(strict=True), None if dry_run else register_one)
    if as_json:
        click.echo(json.dumps({"folder": str(target), "dry_run": dry_run, "would_clone": dry_run and not cloned,
                               "stores": [vars(f) for f in found]}, indent=2))
        return
    if dry_run and not cloned:
        click.echo(f"would clone {source} into {target}, then register its stores")
    else:
        click.echo(f"checkout {target}")
    for f in found:
        click.echo(f"  {f.id:<20} {f.state}" + (f"  ({f.reason})" if f.reason else ""))
    if dry_run:
        click.echo("dry run: nothing changed")


@main.command("backup", short_help="Say whether a checkout is backed up to its remote; --push does it.")
@click.option("--store", "store_path", required=True, type=click.Path(exists=True, file_okay=False, path_type=Path), help="The checkout.")
@click.option("--remote", default=None, metavar="URL", help="Set the remote `origin`, for example an empty private GitHub repo you created.")
@click.option("--push", is_flag=True, help="Commit everything that is uncommitted in the checkout and push the current branch.")
@click.option("--allow-public", is_flag=True, help="Push although the repo is public, or it cannot be found out whether it is.")
@click.option("--json", "as_json", is_flag=True, help="Print JSON.")
def backup(store_path: Path, remote: str | None, push: bool, allow_public: bool, as_json: bool) -> None:
    """Without --remote or --push: read only. It does not fetch, and never forces a push."""
    if remote is not None:
        co.check_url(remote)
        if not locations.is_url(remote) and not Path(remote).is_absolute():
            raise click.ClickException("--remote needs a git URL")
    now = co.backup(store_path.resolve(), remote, push, allow_public)
    if as_json:
        click.echo(json.dumps(now.data(), indent=2))
        return
    click.echo(f"checkout  : {now.folder}\nremote    : {now.remote or 'none'}")
    if now.visibility:
        click.echo(f"visibility: {now.visibility}" + (f" ({now.visibility_reason})" if now.visibility_reason else ""))
    for name in now.uncommitted:
        click.echo(f"  not committed: {name}")
    if now.unpushed:
        click.echo(f"  not pushed: {now.unpushed} commit(s)")
    click.echo(f"backed up : {'yes' if now.backed_up else 'NO'}")


@main.command("register", short_help='Register a repo as a store, or unregister it (--remove).')
@click.argument("repo", required=False, metavar="[REPO]")
@click.option("--id", "store_id", default=None, help="Store id (default: the repo's `store:` line, else its folder name lower-cased: SPL.py -> spl-py).")
@click.option("--store", "store_path", type=click.Path(exists=True, file_okay=False, path_type=Path), default=None,
              help="The checkout that holds the repo stores (default: the parent of the registered openspec-store folder).")
@click.option("--status", default=None, help="Status in the registry and the README table (default: integrated for a new entry, unchanged otherwise).")
@click.option("--notes", default=None, help="A note for the registry and the README table.")
@click.option("--remove", is_flag=True, help="Unregister the store named by --id and move its folder to ARCHIVE/ (takes no REPO).")
@click.option("--dry-run", is_flag=True, help="Say what would happen and change nothing.")
def register(repo: str | None, store_id: str | None, store_path: Path | None, status: str | None, notes: str | None,
             remove: bool, dry_run: bool) -> None:
    """Register REPO, a folder or a git URL (default: the current folder), as a store and record where its code is.

    A URL is first cloned under $OPENSPEC_UI_WORKTREE_DIR (default ~/openspec/worktree). Creates <checkout>/<id>, registers it
    with openspec, moves local capabilities and changes (names kept), and replaces the repo's openspec/config.yaml with the
    `store:` pointer. Adds the repo to store.registry.yaml and the README table. A repo that is already registered only gets its
    location recorded. Commits nothing: review, then commit the store before the repo.

    With --id ID --remove it does the reverse: unregisters the store, moves its folder to <checkout>/ARCHIVE/<date>-<id>/,
    drops it from the registry, README table and locations, and gives the code repo its config.yaml back. Nothing is deleted.
    """
    if remove:
        if not store_id:
            raise click.UsageError("--remove needs --id")
        if repo is not None or status is not None or notes is not None:
            raise click.UsageError("--remove takes no REPO, --status or --notes")
    elif repo is None:
        repo = str(Path.cwd())  # no REPO: the folder you are in (its full path, so the default id has a name to take)
    stores = registered_stores(strict=True) if remove else registered_stores()
    checkout = store_path or (stores[STORE_ID].parent if STORE_ID in stores else None)
    if checkout is None:
        raise click.ClickException("no openspec-store checkout is registered; pass --store PATH, or create one with `openspec-store setup`")
    checkout = checkout.resolve()
    if remove:
        _remove_store(store_id, checkout, stores, dry_run)
        return
    if store_id:
        reg.check_id(store_id)
    locations.load(checkout)                        # a broken file stops us before anything changes
    if locations.is_url(repo):
        repo_path = locations.clone_target(repo)
        if not locations.already_cloned(repo, repo_path):
            if dry_run:
                click.echo(f"would clone {locations.without_credentials(repo)} into {repo_path}, then register it")
                click.echo("dry run: nothing changed")
                return
            locations.clone(repo, repo_path)
    else:
        repo_path = Path(repo).expanduser()
        if not repo_path.is_dir():
            raise click.ClickException(f"{repo_path} is not a directory")
    store_id = store_id or reg.check_id(reg.pointed_at(repo_path) or reg.default_id(repo_path))
    p = reg.plan(repo_path, store_id, checkout, stores)
    if p.only_locate:
        holder = stores[store_id].resolve().parent if store_id in stores else checkout
        if holder != checkout:
            if store_path:
                raise click.ClickException(f"the store {store_id!r} is in {holder}, not in {checkout}; leave out --store, or name that one")
            checkout = holder
            locations.load(checkout)                    # its file may be broken too
        click.echo(f"repo  : {p.repo}\nstore : {store_id}  (already registered)")
        if dry_run:
            click.echo("dry run: nothing changed")
            return
        locations.record(checkout, store_id, p.repo)
        click.echo(f"location: recorded in {locations.FILE}")
        return
    click.echo(f"repo  : {p.repo}\nstore : {store_id}  ({p.folder})")
    for note in p.notes:
        click.echo(f"note  : {note}")
    for src, dest in p.moves:
        click.echo(f"move  : {src.relative_to(p.repo)} -> {dest.relative_to(p.folder.parent)}")
    if not p.moves:
        click.echo("move  : nothing (no local specs or changes)")
    entry = {"id": store_id, "folder": store_id, "name": p.repo.name, "url": store_registry.remote_url(p.repo),
             "status": status or ("" if store_id in {e["id"] for e in store_registry.load(p.folder.parent)} else "integrated"),
             "notes": notes or ""}
    click.echo(f"registry: {store_registry.FILE} gets an entry for {store_id!r}")
    if dry_run:
        click.echo("dry run: nothing changed")
        return
    for line in reg.apply(p):
        click.echo(line)
    locations.record(checkout, store_id, p.repo)
    click.echo(f"location: recorded in {locations.FILE}")
    stores = store_registry.upsert(store_registry.load(p.folder.parent), entry)
    store_registry.save(p.folder.parent, stores)
    click.echo(f"registry: wrote {store_registry.FILE}; README table {store_registry.update_readme(p.folder.parent, stores)}")
    ok, text = reg.validate(p)
    click.echo("validate: ok" if ok else f"validate: FAILED\n{text}")
    click.echo(f"Next: edit the status and notes of {store_id} in {store_registry.FILE} if needed (then `openspec-store registry`), commit the store ({p.folder.parent}) first, "
               f"then {p.repo}. Names inside migrated files that cite old local paths may need fixing.")
    if not ok:
        raise SystemExit(1)


def _remove_store(store_id: str, checkout: Path, stores: dict[str, Path], dry_run: bool) -> None:
    r = reg.plan_removal(store_id, checkout, stores)
    click.echo(f"store   : {store_id}  ({r.folder}){'' if r.registered else '  (not registered on this machine)'}")
    click.echo(f"archive : {r.target}")
    if r.repo:
        click.echo(f"restore : {r.repo / 'openspec' / 'config.yaml'}")
    else:
        click.echo(f"warning : config not restored: {r.skipped}", err=True)
    if dry_run:
        if r.repo:
            click.echo("".join(f"    {line}\n" for line in r.config_text.splitlines()), nl=False)
        click.echo("dry run: nothing changed")
        return
    done, failed = reg.apply_removal(r)
    for line in done:
        click.echo(line)
    click.echo(f"Next: commit the store ({checkout}) first: {r.folder.name}/ is now {r.target.relative_to(checkout)}/."
               + (f" Then commit config.yaml in {r.repo}; it has no specs or changes, those are in the archive." if r.repo else "")
               + f" Other machines that registered it: openspec store unregister {store_id}")
    if failed:
        raise click.ClickException("the store is archived, but these steps failed and are left to do:\n  " + "\n  ".join(failed))


@main.command("move", short_help='Move a store to another checkout (private <-> public, or any two).')
@click.argument("store_id")
@click.option("--from", "from_path", type=click.Path(exists=True, file_okay=False, path_type=Path), default=None,
              help="The checkout the store is in (default: where `openspec store list` has it).")
@click.option("--to", "to_path", type=click.Path(exists=True, file_okay=False, path_type=Path), default=None,
              help="The checkout to move it to (default: the one holding the registered openspec-store folder, the public one).")
@click.option("--check", is_flag=True, help="Run the checks (refusals, repo visibility, audit) and change nothing.")
@click.option("--dry-run", is_flag=True, help="Run the checks, say every step, and change nothing.")
@click.option("--force", is_flag=True, help="Go on although the repo is not public or the audit found something (when the target is public). Refusals still stop it.")
@click.option("--no-commit", is_flag=True, help="Leave the changes staged in both checkouts instead of committing them.")
def move_cmd(store_id: str, from_path: Path | None, to_path: Path | None, check: bool, dry_run: bool, force: bool,
                no_commit: bool) -> None:
    """Move the store STORE_ID from one checkout to another (--from, --to).

    Checks first: nothing in the way (the target lacks the store, the source store has no uncommitted changes). When the target
    checkout is public, or not known to be private (its `origin` is asked of `gh`), also that the code repo is public and an audit
    of the store's files (credentials, home paths, personal emails, private repos) finds nothing. Moving to a private checkout needs
    no such check.
    Then the store's folder is copied to the target, registered there, archived in the source under ARCHIVE/, the two registries
    and README tables are updated, and each checkout gets one commit (none with --no-commit). It never pushes. If a step fails,
    the steps already done are undone.
    """
    plan = mv.make_plan(store_id, registered_stores(), from_path, to_path)
    report = mv.check(plan, force=force)
    for line in report.lines():
        click.echo(line)
    if force and report.gated and (report.findings or report.visibility is None):
        click.echo("note      : --force given: the visibility check and the audit do not stop this")
    if check and not dry_run:
        raise SystemExit(0 if report.ok else 1)
    if dry_run:
        for line in mv.steps(plan, has_location=store_id in locations.load(plan.source), forced=force and report.gated):
            click.echo(("would " if report.ok else "would (blocked above) ") + line)
        click.echo("dry run: nothing changed")
        raise SystemExit(0 if report.ok else 1)
    if not report.ok:
        raise SystemExit(1)
    note = ""
    if force and report.gated:
        note = (f"Moved with --force: the visibility check was skipped and {len(report.findings)} audit finding(s) were let through.")
    for line in mv.apply(plan, commit=not no_commit, forced_note=note):
        click.echo(line if line.startswith("warning:") else f"done      : {line}")
    click.echo(f"moved     : {store_id} ({plan.source.name} -> {plan.target.name})" + ("; changes are staged, not committed" if no_commit else ""))
    click.echo(f"Next: push both checkouts (`git -C {plan.target} push`, `git -C {plan.source} push`); nothing was pushed. On another machine, pull "
               f"both and run `openspec store unregister {store_id}` then `openspec store register {plan.dst_dir} --id {store_id}`.")


@main.command("registry", short_help='Regenerate the README "Repos" table.')
@click.option("--store", "store_path", type=click.Path(exists=True, file_okay=False, path_type=Path), default=None,
              help="The checkout (default: the parent of the registered openspec-store folder).")
@click.option("--check", is_flag=True, help="Exit 1 if the README table differs from the registry, changing nothing.")
def registry_cmd(store_path: Path | None, check: bool) -> None:
    """Regenerate the README "Repos" table from store.registry.yaml (run it after editing the yaml by hand)."""
    tooling = registered_stores().get(STORE_ID)
    checkout = store_path or (tooling.parent if tooling else None)
    if checkout is None:
        raise click.ClickException("no openspec-store checkout is registered; pass --store PATH")
    stores = store_registry.load(checkout)
    if check:
        readme = (checkout / "README.md").read_text()
        if store_registry.table(stores) not in readme:
            raise click.ClickException("the README table is out of date; run `openspec-store registry`")
        click.echo("README table is current")
        return
    click.echo(f"README table {store_registry.update_readme(checkout, stores)} ({len(stores)} stores)")


@main.command("locations", short_help='List each registered store with its folder and code path.')
@click.option("--store", "store_path", type=click.Path(exists=True, file_okay=False, path_type=Path), default=None,
              help="The checkout (default: the parent of the registered openspec-store folder).")
@click.option("--json", "as_json", is_flag=True, help="Print JSON.")
def locations_cmd(store_path: Path | None, as_json: bool) -> None:
    """List each registered store with its store folder, code folder and URL. Writes nothing."""
    stores = registered_stores()
    checkout = store_path or (stores[STORE_ID].parent if STORE_ID in stores else None)
    if checkout is None:
        raise click.ClickException("no openspec-store checkout is registered; pass --store PATH")
    recorded = locations.load(checkout)
    urls = {e["id"]: e.get("url") for e in store_registry.load(checkout)}
    rows = []
    for store_id, root in sorted(stores.items()):
        path = recorded.get(store_id) or (str(root) if store_id == STORE_ID else None)    # the tooling's code is its store
        rows.append({"id": store_id, "store": str(root), "path": path,
                     "missing": bool(path) and not Path(path).is_dir(), "url": urls.get(store_id)})
    if as_json:
        click.echo(json.dumps({"stores": rows}, indent=2))
        return
    for row in rows:
        shown = row["path"] or "(no location: openspec-store register <folder>)"
        click.echo(f"{row['id']:<14} {shown}{'  (missing)' if row['missing'] else ''}")
        click.echo(f"{'':<14} store {row['store']}" + (f"  {row['url']}" if row["url"] else ""))


ROADMAP_FILE = "roadmap.graph.yaml"


@main.command(short_help='Write roadmap.graph.yaml: milestones from milestones.yaml.')
@click.option("--repo", "value", required=True, help="A registered store id, or the path of a repo that uses OpenSpec.")
@click.option("--print-path", is_flag=True, help="Print where the roadmap file is (or would be) and write nothing.")
@click.option("--snapshot", "name", default=None, help="Also keep a dated copy, openspec/roadmaps/<today>-NAME.graph.yaml (never overwritten).")
def roadmap(value: str, print_path: bool, name: str | None) -> None:
    """Write openspec/roadmap.graph.yaml: milestones (from openspec/milestones.yaml), specs and changes with their progress.

    The file goes where the repo's specs and changes are, so a repo with a `store:` line writes into its store.
    """
    if print_path and name is not None:
        raise click.UsageError("--snapshot writes files, so it cannot be combined with --print-path")
    root = repos.resolve_root(value, registered_stores())
    target = root / "openspec" / ROADMAP_FILE
    if print_path:
        click.echo(target)
        return
    from zinet.openspec.reader import store_id      # zinet's imports are only needed here
    from zinet.openspec.roadmap import RoadmapError, roadmap_text

    copy = None if name is None else repos.snapshot_path(root, name)
    try:
        text, warnings = roadmap_text(root)
        header = ("# Generated by `openspec-store roadmap`. Do not edit; edit milestones.yaml.\n"
                  f"# repo: {store_id(root) or root.name}\n")
        if copy:
            repos.create_new(copy, header + text)       # first: a taken name must leave both files as they are
        try:
            repos.write_atomically(target, header + text)
        except OSError:
            if copy:
                copy.unlink(missing_ok=True)
            raise
    except (RoadmapError, OSError) as e:
        raise click.ClickException(str(e)) from None
    for warning in warnings:
        click.echo(f"warning: {warning}", err=True)
    click.echo(f"wrote {target}")
    if copy:
        click.echo(f"snapshot {copy}")


def evidence_folders(value: str) -> tuple[Path, Path, str]:
    """(the OpenSpec root, the code folder, the repo's name) for `--repo`. A path is the code folder itself, so a worktree
    is checked as it is; a store id goes to the recorded code folder."""
    stores = registered_stores()
    root = repos.resolve_root(value, stores)
    name = next((i for i, folder in stores.items() if folder.resolve() == root), root.name)
    if value not in stores:
        return root, Path(value).expanduser().resolve(), name
    recorded = locations.load(root.parent).get(name)
    code = Path(recorded) if recorded else root if name == STORE_ID or (root / "tests").is_dir() else None
    if code is None or not code.is_dir():
        raise click.ClickException(f"no code folder is known for {value!r}; give its path, or run `openspec-store register <folder>`")
    return root, code.resolve(), name


@main.command(short_help="Report which tests cover which spec scenarios.")
@click.option("--repo", "value", required=True, help="A registered store id, or the path of the code repo (or a worktree of it).")
@click.option("--change", default=None, help="Report one change, open or archived, and save evidence.md in its folder.")
@click.option("--all", "everything", is_flag=True, help="Report every identified scenario of the main specs; writes nothing.")
def evidence(value: str, change: str | None, everything: bool) -> None:
    """Compare the `TEST` lines of spec scenarios with the `Covers:` lines of the tests. No test is run, and gaps do not
    make the command fail."""
    if bool(change) == everything:
        raise click.UsageError("give either --change NAME or --all")
    root, code, name = evidence_folders(value)
    try:
        text, target = ev.report(root, code, name, change)
    except (OSError, UnicodeDecodeError) as e:
        raise click.ClickException(str(e)) from None
    click.echo(text, nl=False)
    if target:
        click.echo(f"wrote {target}")


UI_MODULES = ("streamlit", "workgraph")


def missing_ui_modules() -> list[str]:
    return [m for m in UI_MODULES if importlib.util.find_spec(m) is None]


@main.command(short_help="Search the stores' specs and changes in a browser.")
@click.option("--store", "store_path", type=click.Path(exists=True, file_okay=False, path_type=Path), default=None,
              help="The checkout holding the repo stores (default: the parent of the registered openspec-store folder).")
@click.option("--code", type=click.Path(exists=True, file_okay=False, path_type=Path), multiple=True,
              help="A code repo to add to the graph, for scenario-to-test links (repeatable; the build is slower).")
@click.option("--port", type=int, default=8501, show_default=True)
def ui(store_path: Path | None, code: tuple[Path, ...], port: int) -> None:
    """Search the store's specs and changes in a browser (keyword, fuzzy and semantic)."""
    missing = missing_ui_modules()
    if missing:
        raise click.ClickException(f"the search page needs {', '.join(missing)}; install it with: pip install 'openspec-store[ui]'")
    store = store_path
    if store is None:
        tooling = registered_store()            # <checkout>/openspec_store; the repo stores sit beside it in <checkout>
        if tooling is None:
            raise click.ClickException("no openspec-store checkout is registered; pass --store PATH or run `openspec store register PATH`")
        store = tooling.parent
    app = Path(__file__).resolve().parent / "ui" / "app.py"
    cmd = [sys.executable, "-m", "streamlit", "run", str(app), "--server.port", str(port), "--", "--store", str(store)]
    for c in code:
        cmd += ["--code", str(c)]
    raise SystemExit(subprocess.call(cmd))


def graph_store_main() -> None:
    """The `graph-store` script: the deprecated name. The notice goes to stderr so stdout stays parseable."""
    click.echo("graph-store is deprecated; use openspec-store instead.", err=True)
    main(prog_name="openspec-store")
