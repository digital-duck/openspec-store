"""`move`: the plan, the refusals, the gates and the dry-run steps. Two temporary git checkouts; `gh` is a fake on PATH."""

import os
import stat
import subprocess
from pathlib import Path

import click
import pytest
from click.testing import CliRunner

from openspec_store import cli, move, registry
from openspec_store.cli import main
from openspec_store.visibility import Lookups

URL = "https://github.com/o/zinet"
PUBLIC_URL = "https://github.com/o/openspec-store"


def git(cwd, *args):
    done = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True)
    assert done.returncode == 0, done.stderr
    return done.stdout


def commit_all(cwd, message="init"):
    git(cwd, "add", "-A")
    git(cwd, "commit", "-q", "-m", message)


def make_checkout(root: Path, entries: list[dict], folders=()):
    root.mkdir(parents=True)
    git(root, "init", "-q")
    for name in folders:
        (root / name / ".openspec-store").mkdir(parents=True)
        (root / name / ".openspec-store" / "store.yaml").write_text(f"version: 1\nid: {name}\n")
        (root / name / "openspec" / "specs" / "cap").mkdir(parents=True)
        (root / name / "openspec" / "specs" / "cap" / "spec.md").write_text("# cap\n")
    registry.save(root, entries)
    (root / "README.md").write_text(f"# checkout\n\n{registry.BEGIN}\n{registry.table(entries)}\n{registry.END}\n")
    commit_all(root)
    return root


@pytest.fixture(autouse=True)
def identity(monkeypatch):
    for k, v in {"GIT_AUTHOR_NAME": "T", "GIT_AUTHOR_EMAIL": "t@example.com", "GIT_COMMITTER_NAME": "T", "GIT_COMMITTER_EMAIL": "t@example.com"}.items():
        monkeypatch.setenv(k, v)


@pytest.fixture
def world(tmp_path):
    """A private checkout holding `zinet` and `other`, a public one holding only the tooling, and what `openspec store list` says."""
    private = make_checkout(tmp_path / "private", [
        {"id": "zinet", "folder": "zinet", "name": "zinet", "url": URL, "status": "integrated"},
        {"id": "other", "folder": "other", "name": "other", "url": "https://github.com/o/other", "status": "integrated"},
    ], folders=["zinet", "other"])
    public = make_checkout(tmp_path / "public", [
        {"id": "openspec-store", "folder": "openspec_store", "name": "tooling", "status": "tooling"},
    ], folders=["openspec_store"])
    git(public, "remote", "add", "origin", PUBLIC_URL)
    registered = {"zinet": private / "zinet", "other": private / "other", "openspec-store": public / "openspec_store"}
    return private, public, registered


def snapshot(*roots):
    """Every file's bytes and the git state of each checkout, to prove a refusal changed nothing."""
    out = {}
    for root in roots:
        for p in sorted(root.rglob("*")):
            if p.is_file() and ".git" not in p.relative_to(root).parts:
                out[str(p)] = p.read_bytes()
        out[f"{root} HEAD"] = git(root, "rev-parse", "HEAD")
        out[f"{root} status"] = git(root, "status", "--porcelain")
    return out


def refuse(world, store_id="zinet", **kw):
    private, public, registered = world
    before = snapshot(private, public)
    plan = move.make_plan(store_id, registered, **kw)
    found = move.refusals(plan)
    assert snapshot(private, public) == before, "a refusal check must change nothing"
    return found


def test_a_clean_world_has_no_refusals_and_defaults_resolve(world):
    private, public, registered = world
    plan = move.make_plan("zinet", registered)
    assert (plan.source, plan.target) == (private.resolve(), public.resolve())
    assert plan.src_dir == private.resolve() / "zinet" and plan.dst_dir == public.resolve() / "zinet"
    assert plan.entry["url"] == URL
    assert move.refusals(plan) == []
    assert plan.target_subject == "zinet: move: from private"
    assert plan.source_subject == "zinet: move: to public"
    assert plan.archive_dir == private.resolve() / "ARCHIVE" / f"{plan.today}-zinet"


def test_from_and_to_override_the_defaults(world):
    private, public, _ = world
    plan = move.make_plan("zinet", {}, from_=private, to=public)
    assert (plan.source, plan.target) == (private.resolve(), public.resolve()) and plan.registered_at is None
    assert move.refusals(plan) == []


def test_an_unregistered_id_without_from_stops_naming_the_id(world):
    _, _, registered = world
    with pytest.raises(click.ClickException, match="'nosuch' is not registered"):
        move.make_plan("nosuch", registered)


def test_no_registered_tooling_without_to_stops(world):
    _, _, registered = world
    with pytest.raises(click.ClickException, match="--to"):
        move.make_plan("zinet", {"zinet": registered["zinet"]})


def test_a_bad_id_is_refused_before_anything_is_read(world):
    _, _, registered = world
    with pytest.raises(click.ClickException, match="invalid store id"):
        move.make_plan("../x", registered)


def test_the_tooling_is_not_a_store_to_move(world):
    found = refuse(world, "openspec-store")
    assert any("tooling itself" in m for m in found)


def test_missing_registry_entry(world):
    private, _, _ = world
    registry.save(private, [e for e in registry.load(private) if e["id"] != "zinet"])
    commit_all(private, "drop row")
    assert any("has no entry for 'zinet'" in m for m in refuse(world))


def test_missing_store_folder(world):
    private, _, _ = world
    subprocess.run(["rm", "-rf", str(private / "zinet")], check=True)
    commit_all(private, "gone")
    assert any("no store folder" in m for m in refuse(world))


def test_registered_somewhere_else(world, tmp_path):
    private, public, registered = world
    elsewhere = tmp_path / "elsewhere" / "zinet"
    (elsewhere / "openspec").mkdir(parents=True)
    registered = {**registered, "zinet": elsewhere}
    found = refuse((private, public, registered), from_=private)
    assert any("is registered at" in m for m in found)


def test_target_already_has_the_folder(world):
    _, public, _ = world
    (public / "zinet" / "openspec").mkdir(parents=True)
    assert any("already has a folder" in m for m in refuse(world))


def test_target_already_has_the_registry_entry(world):
    _, public, _ = world
    registry.save(public, registry.load(public) + [{"id": "zinet", "folder": "elsewhere", "name": "zinet"}])
    commit_all(public, "row")
    assert any("already has an entry for 'zinet'" in m for m in refuse(world))


def test_source_and_target_the_same_checkout(world):
    private, _, registered = world
    found = refuse((private, private, registered), to=private)
    assert any("same checkout" in m for m in found)


@pytest.mark.parametrize("change", ["modify", "untracked"])
def test_uncommitted_changes_in_the_store_are_listed(world, change):
    private, _, _ = world
    if change == "modify":
        (private / "zinet" / "openspec" / "specs" / "cap" / "spec.md").write_text("# edited\n")
    else:
        (private / "zinet" / "openspec" / "notes.md").write_text("new\n")
    found = [m for m in refuse(world) if "uncommitted" in m]
    assert len(found) == 1 and ("spec.md" in found[0] if change == "modify" else "notes.md" in found[0])


def test_uncommitted_work_outside_the_store_is_not_a_refusal(world):
    private, _, _ = world
    (private / "other" / "openspec" / "specs" / "cap" / "spec.md").write_text("# edited\n")
    (private / "scratch.txt").write_text("x")
    assert refuse(world) == []


def test_target_not_a_git_checkout(world, tmp_path):
    plain = tmp_path / "plain"
    plain.mkdir()
    registry.save(plain, [])
    found = refuse(world, to=plain)
    assert any("is not a git checkout" in m for m in found)


def test_target_without_a_registry(world):
    _, public, _ = world
    git(public, "rm", "-q", registry.FILE)
    commit_all(public, "no registry")
    assert any(f"has no {registry.FILE}" in m for m in refuse(world))


def test_source_not_a_git_checkout(world, tmp_path):
    plain = tmp_path / "plain"
    (plain / "zinet" / "openspec").mkdir(parents=True)
    registry.save(plain, [{"id": "zinet", "folder": "zinet", "url": URL}])
    found = refuse(world, from_=plain)
    assert any("source" in m and "not a git checkout" in m for m in found)


def test_archive_folder_already_there(world):
    plan = move.make_plan("zinet", world[2])
    plan.archive_dir.mkdir(parents=True)
    (plan.archive_dir / "x").write_text("x")
    assert any("already exists" in m for m in move.refusals(plan))


def test_a_registry_folder_that_is_not_a_folder_name(world):
    private, _, _ = world
    registry.save(private, [{"id": "zinet", "folder": "../zinet", "url": URL}])
    commit_all(private, "bad folder")
    assert any("not a folder name" in m for m in refuse(world))


def test_a_custom_folder_name_is_used(world):
    private, _, _ = world
    git(private, "mv", "zinet", "zinet_dir")
    registry.save(private, [{"id": "zinet", "folder": "zinet_dir", "url": URL}])
    commit_all(private, "rename")
    plan = move.make_plan("zinet", {"openspec-store": world[2]["openspec-store"]}, from_=private)
    assert plan.src_dir.name == "zinet_dir" and plan.dst_dir.name == "zinet_dir" and move.refusals(plan) == []


# --- the gates: refusals, visibility and audit, reported together ---------------------------------------------------------------

@pytest.fixture
def gh(tmp_path, monkeypatch):
    """A fake `gh`: `answers` maps a url fragment to PUBLIC / PRIVATE / FAIL; anything else is PUBLIC. Every call is logged."""
    bindir = tmp_path / "ghbin"
    bindir.mkdir()
    answers, log = tmp_path / "gh.answers", tmp_path / "gh.log"
    answers.write_text("")
    script = bindir / "gh"
    script.write_text(
        "#!/bin/sh\n"
        f"echo \"$@\" >> '{log}'\n"
        f"while read -r frag val; do case \"$3\" in *\"$frag\"*) hit=$val;; esac; done < '{answers}'\n"
        "case \"$hit\" in FAIL) echo 'HTTP 404: Not Found' >&2; exit 1;; PRIVATE) echo '{\"visibility\":\"PRIVATE\"}';; *) echo '{\"visibility\":\"PUBLIC\"}';; esac\n")
    script.chmod(script.stat().st_mode | stat.S_IEXEC)
    monkeypatch.setenv("PATH", str(bindir) + os.pathsep + os.environ["PATH"])

    def say(**by_fragment):
        answers.write_text("".join(f"{frag} {val}\n" for frag, val in by_fragment.items()))

    say.log = log
    return say


def run_move(world, monkeypatch, *args):
    private, public, registered = world
    monkeypatch.setattr(cli, "registered_stores", lambda: registered)
    return CliRunner().invoke(main, ["move", "zinet", *args])


def test_all_gates_pass(world, gh, monkeypatch):
    private, public, _ = world
    before = snapshot(private, public)
    result = run_move(world, monkeypatch, "--check")
    assert result.exit_code == 0, result.output
    assert "visibility: public" in result.output and "audit     : clean" in result.output and "result    : ok" in result.output
    assert snapshot(private, public) == before


def test_a_private_target_needs_neither_gate(world, gh, monkeypatch):
    private, public, _ = world
    gh(**{"openspec-store": "PRIVATE", "zinet": "PRIVATE"})                    # the target and the code repo are both private
    (private / "zinet" / "openspec" / "notes.md").write_text("mail alice@corp.io\n")
    commit_all(private, "note")
    before = snapshot(private, public)
    result = run_move(world, monkeypatch, "--check")
    assert result.exit_code == 0, result.output
    assert "target    : not public" in result.output and "visibility: not checked" in result.output and "audit     : not needed" in result.output
    assert "result    : ok" in result.output and "forced" not in result.output
    assert snapshot(private, public) == before
    assert [ln for ln in gh.log.read_text().splitlines() if "zinet" in ln] == []      # the code repo was not even asked


def test_a_public_target_keeps_both_gates(world, gh, monkeypatch):
    gh(zinet="PRIVATE")
    result = run_move(world, monkeypatch, "--check")
    assert result.exit_code == 1 and "target    : public" in result.output and "visibility: NOT public" in result.output


def test_a_target_with_no_remote_is_treated_as_possibly_public(world, gh, monkeypatch):
    _, public, _ = world
    git(public, "remote", "remove", "origin")
    gh(zinet="PRIVATE")
    result = run_move(world, monkeypatch, "--check")
    assert result.exit_code == 1
    assert "not known to be private (the target has no `origin` remote)" in result.output and "visibility: NOT public" in result.output


def test_a_target_whose_visibility_cannot_be_read_keeps_the_gates(world, gh, monkeypatch):
    gh(**{"openspec-store": "FAIL", "zinet": "PRIVATE"})
    result = run_move(world, monkeypatch, "--check")
    assert result.exit_code == 1 and "not known to be private" in result.output and "visibility: NOT public" in result.output


def test_a_move_to_a_private_target_goes_through_without_force_notes(world, gh, machine, monkeypatch):
    private, public, _ = world
    gh(**{"openspec-store": "PRIVATE", "zinet": "PRIVATE"})
    result = run_move(world, monkeypatch, "--force")
    assert result.exit_code == 0, result.output
    assert "--force given" not in result.output
    assert "forced" not in git(public, "log", "-1", "--format=%B")


def test_a_private_repo_blocks(world, gh, monkeypatch):
    gh(zinet="PRIVATE")
    result = run_move(world, monkeypatch, "--check")
    assert result.exit_code == 1
    assert "visibility: NOT public (the repo is private)" in result.output and "result    : blocked" in result.output


def test_a_failed_lookup_blocks_and_says_it_could_not_be_confirmed(world, gh, monkeypatch):
    gh(zinet="FAIL")
    result = run_move(world, monkeypatch, "--check")
    assert result.exit_code == 1 and "could not be confirmed" in result.output and "404" in result.output


def test_no_url_blocks(world, gh, monkeypatch):
    private, _, _ = world
    registry.save(private, [{"id": "zinet", "folder": "zinet"}, {"id": "other", "folder": "other", "url": "https://github.com/o/other"}])
    commit_all(private, "no url")
    result = run_move(world, monkeypatch, "--check")
    assert result.exit_code == 1 and "no url" in result.output


def test_an_audit_finding_blocks_and_is_listed_with_file_and_line(world, gh, monkeypatch):
    private, _, _ = world
    (private / "zinet" / "openspec" / "notes.md").write_text("ok\nmail alice@corp.io\n")
    commit_all(private, "note")
    result = run_move(world, monkeypatch, "--check")
    assert result.exit_code == 1
    assert "audit     : 1 finding(s)" in result.output
    assert "openspec/notes.md:2: email: alice@corp.io" in result.output


def test_a_reference_to_a_private_repo_is_a_finding(world, gh, monkeypatch):
    private, _, _ = world
    gh(other="PRIVATE")
    (private / "zinet" / "openspec" / "notes.md").write_text("see https://github.com/o/other\n")
    commit_all(private, "note")
    result = run_move(world, monkeypatch, "--check")
    assert result.exit_code == 1 and "openspec/notes.md:1: private-repo: other" in result.output


def test_a_reference_to_a_public_repo_is_fine(world, gh, monkeypatch):
    private, _, _ = world
    (private / "zinet" / "openspec" / "notes.md").write_text("see https://github.com/o/other\n")
    commit_all(private, "note")
    assert run_move(world, monkeypatch, "--check").exit_code == 0


def test_each_other_repo_is_looked_up_once_per_run(world, gh, monkeypatch):
    run_move(world, monkeypatch, "--check")
    asked = gh.log.read_text().splitlines()
    assert sorted(asked) == sorted(set(asked)) and len(asked) == 3        # the target, zinet and other


def test_refusals_and_gates_are_reported_together(world, gh, monkeypatch):
    private, public, _ = world
    gh(zinet="PRIVATE")
    (private / "zinet" / "openspec" / "notes.md").write_text("mail alice@corp.io\n")     # uncommitted too
    (public / "zinet").mkdir()
    (public / "zinet" / "x").write_text("x")
    result = run_move(world, monkeypatch, "--check")
    out = result.output
    assert result.exit_code == 1
    assert "uncommitted changes" in out and "already has a folder" in out and "NOT public" in out and "1 finding(s)" in out


def test_force_skips_visibility_and_lets_findings_through_but_prints_them(world, gh, monkeypatch):
    private, _, _ = world
    gh(zinet="PRIVATE")
    (private / "zinet" / "openspec" / "notes.md").write_text("mail alice@corp.io\n")
    commit_all(private, "note")
    result = run_move(world, monkeypatch, "--check", "--force")
    assert result.exit_code == 0, result.output
    assert "visibility: skipped (--force)" in result.output
    assert "openspec/notes.md:1: email" in result.output
    assert "ok, forced" in result.output and "--force given" in result.output
    assert all("o/zinet" not in line for line in gh.log.read_text().splitlines())


def test_force_does_not_override_a_refusal(world, gh, monkeypatch):
    _, public, _ = world
    (public / "zinet").mkdir()
    (public / "zinet" / "x").write_text("x")
    result = run_move(world, monkeypatch, "--check", "--force")
    assert result.exit_code == 1 and "already has a folder" in result.output and "result    : blocked" in result.output


def test_report_lines_name_both_checkouts(world, gh):
    private, public, registered = world
    plan = move.make_plan("zinet", registered)
    report = move.check(plan, lookups=Lookups())
    assert report.ok and report.lines()[:3] == ["store     : zinet", f"from      : {private.resolve()}", f"to        : {public.resolve()}"]


# --- dry run ---------------------------------------------------------------------------------------------------------------------

@pytest.fixture
def openspec_calls(tmp_path, monkeypatch):
    """A fake `openspec` on PATH that logs every call, so a test can prove the registration was not touched."""
    bindir = tmp_path / "osbin"
    bindir.mkdir()
    log = tmp_path / "openspec.log"
    script = bindir / "openspec"
    script.write_text(f"#!/bin/sh\necho \"$@\" >> '{log}'\n")
    script.chmod(script.stat().st_mode | stat.S_IEXEC)
    monkeypatch.setenv("PATH", str(bindir) + os.pathsep + os.environ["PATH"])
    return lambda: log.read_text().splitlines() if log.exists() else []


def test_dry_run_lists_every_step_and_changes_nothing(world, gh, openspec_calls, monkeypatch):
    private, public, _ = world
    locations_file = private / "repo.locations.yaml"
    locations_file.write_text("locations:\n  zinet: /code/zinet\n")
    before = snapshot(private, public)
    result = run_move(world, monkeypatch, "--dry-run")
    out = result.output
    assert result.exit_code == 0, out
    for needle in (
        f"would copy      {private.resolve() / 'zinet'} -> {public.resolve() / 'zinet'}",
        "would location  move the 'zinet' entry of repo.locations.yaml from private to public",
        "would register  openspec store unregister zinet, then register",
        f"would archive   {private.resolve() / 'zinet'} -> {private.resolve() / 'ARCHIVE'}",
        "registry-entry.yaml: moved_to, moved_on",
        "would registry  remove 'zinet' from private's store.registry.yaml; add it to public's",
        "would readme    regenerate the table in both checkouts",
        'would commit    public: "zinet: move: from private"',
        'would commit    private: "zinet: move: to public"',
        "dry run: nothing changed",
    ):
        assert needle in out, needle
    assert snapshot(private, public) == before
    assert openspec_calls() == [], "the registration was touched"


def test_dry_run_without_a_recorded_location_has_no_location_step(world, gh, monkeypatch):
    assert "location" not in run_move(world, monkeypatch, "--dry-run").output.split("result")[1]


def test_dry_run_when_blocked_still_lists_the_steps_and_exits_1(world, gh, monkeypatch):
    gh(zinet="PRIVATE")
    result = run_move(world, monkeypatch, "--dry-run")
    assert result.exit_code == 1
    assert "would (blocked above) copy" in result.output and "dry run: nothing changed" in result.output


def test_dry_run_says_the_message_will_state_a_forced_move(world, gh, monkeypatch):
    gh(zinet="PRIVATE")
    out = run_move(world, monkeypatch, "--dry-run", "--force").output
    assert "The message says the gates were forced." in out


def test_dry_run_and_no_commit_flag_wording(world):
    plan = move.make_plan("zinet", world[2])
    assert any(line.startswith("commit    none (--no-commit)") for line in move.steps(plan, commit=False))


# --- apply: copy, locations, registration, archive, registry rows, commits, undo ------------------------------------------------

import json  # noqa: E402
import sys  # noqa: E402

import yaml  # noqa: E402

FAKE_OPENSPEC = """#!{python}
import json, os, sys
state_file, fail_file = {state!r}, {fail!r}
state = json.load(open(state_file))
args = sys.argv[1:]
failing = open(fail_file).read().split() if os.path.exists(fail_file) else []
def once(word):
    if word + "-once" in failing:
        failing.remove(word + "-once"); open(fail_file, "w").write(" ".join(failing)); return True
    return False
def save(): json.dump(state, open(state_file, "w"))
if args[:2] == ["store", "list"]:
    print(json.dumps({{"stores": [{{"id": k, "root": v}} for k, v in sorted(state.items())]}}))
elif args[:2] == ["store", "unregister"]:
    if "unregister" in failing or once("unregister") or args[2] not in state:
        print("cannot unregister", file=sys.stderr); sys.exit(1)
    del state[args[2]]; save()
elif args[:2] == ["store", "register"]:
    sid = args[args.index("--id") + 1]
    if "register" in failing or once("register") or sid in state:
        print("cannot register", file=sys.stderr); sys.exit(1)
    state[sid] = os.path.abspath(args[2]); save()
else:
    sys.exit(2)
"""


class Machine:
    """A stateful fake `openspec store` on PATH: what is registered, and which commands to fail."""

    def __init__(self, tmp_path, registered):
        self.state_file, self.fail_file = tmp_path / "os.state.json", tmp_path / "os.fail"
        self.state_file.write_text(json.dumps({k: str(v) for k, v in registered.items()}))

    @property
    def registered(self):
        return json.loads(self.state_file.read_text())

    def fail(self, *commands):
        self.fail_file.write_text(" ".join(commands))


@pytest.fixture
def machine(world, tmp_path, monkeypatch):
    bindir = tmp_path / "fakeos"
    bindir.mkdir()
    m = Machine(tmp_path, world[2])
    script = bindir / "openspec"
    script.write_text(FAKE_OPENSPEC.format(python=sys.executable, state=str(m.state_file), fail=str(m.fail_file)))
    script.chmod(script.stat().st_mode | stat.S_IEXEC)
    monkeypatch.setenv("PATH", str(bindir) + os.pathsep + os.environ["PATH"])
    return m


def plan_for(world, **kw):
    return move.make_plan("zinet", world[2], **kw)


def head(root):
    return git(root, "rev-parse", "HEAD").strip()


def count(root):
    return int(git(root, "rev-list", "--count", "HEAD"))


def test_copy_registration_and_location_follow_the_store(world, machine):
    private, public, _ = world
    (private / "repo.locations.yaml").write_text("locations:\n  zinet: /code/zinet\n  other: /code/other\n")
    original = move._tree(private / "zinet")
    move.apply(plan_for(world), commit=False)
    assert move._tree(public / "zinet") == original
    assert machine.registered["zinet"] == str((public / "zinet").resolve())
    assert machine.registered["other"] == str(private / "other")                  # the others are not touched
    assert yaml.safe_load((public / "repo.locations.yaml").read_text())["locations"] == {"zinet": str(Path("/code/zinet").resolve())}
    assert yaml.safe_load((private / "repo.locations.yaml").read_text())["locations"] == {"other": "/code/other"}


def test_no_recorded_location_means_no_locations_file_is_created(world, machine):
    private, public, _ = world
    move.apply(plan_for(world), commit=False)
    assert not (public / "repo.locations.yaml").exists() and not (private / "repo.locations.yaml").exists()


def test_an_id_not_registered_before_is_registered_at_the_target_only(world, machine):
    private, public, registered = world
    del registered["zinet"]
    machine.state_file.write_text(json.dumps({k: str(v) for k, v in registered.items()}))
    move.apply(move.make_plan("zinet", registered, from_=private), commit=False)
    assert machine.registered["zinet"] == str((public / "zinet").resolve())


def test_archive_registry_rows_and_readme_tables(world, machine):
    private, public, _ = world
    plan = plan_for(world, today="2026-12-24")
    old_entry = dict(plan.entry)
    move.apply(plan, commit=False)
    archived = private / "ARCHIVE" / "2026-12-24-zinet"
    assert not (private / "zinet").exists()
    assert (archived / "openspec" / "specs" / "cap" / "spec.md").read_text() == "# cap\n"
    assert (archived / ".openspec-store" / "store.yaml").is_file()
    record = yaml.safe_load((archived / move.ENTRY_FILE).read_text())
    assert record == {**old_entry, "moved_to": "public", "moved_on": "2026-12-24"}
    assert [e["id"] for e in registry.load(private)] == ["other"]
    assert registry.load(public)[-1] == {k: v for k, v in old_entry.items() if v}
    assert "[zinet]" not in (private / "README.md").read_text() and "zinet" in (public / "README.md").read_text()
    for checkout in (private, public):
        assert CliRunner().invoke(main, ["registry", "--check", "--store", str(checkout)]).exit_code == 0


def test_the_archive_folder_is_made_when_missing_and_reused_when_there(world, machine):
    private, _, _ = world
    (private / "ARCHIVE").mkdir()
    (private / "ARCHIVE" / "2026-01-01-old").mkdir()
    move.apply(plan_for(world, today="2026-12-24"), commit=False)
    assert (private / "ARCHIVE" / "2026-01-01-old").is_dir() and (private / "ARCHIVE" / "2026-12-24-zinet").is_dir()


def remote_of(root, tmp_path, name):
    bare = tmp_path / f"{name}.git"
    git(tmp_path, "init", "-q", "--bare", str(bare))
    subprocess.run(["git", "remote", "remove", "origin"], cwd=root, capture_output=True)
    git(root, "remote", "add", "origin", str(bare))
    return bare


def test_one_commit_each_with_the_spec_subjects_and_only_the_touched_paths(world, machine, tmp_path):
    private, public, _ = world
    bare_a, bare_b = remote_of(private, tmp_path, "a"), remote_of(public, tmp_path, "b")
    (private / "scratch.txt").write_text("unrelated, untracked")
    (private / "other" / "openspec" / "specs" / "cap" / "spec.md").write_text("# edited elsewhere\n")      # unrelated, modified
    git(public, "config", "user.name", "T")
    before = (count(private), count(public))
    move.apply(plan_for(world, today="2026-12-24"))
    assert (count(private), count(public)) == (before[0] + 1, before[1] + 1)
    assert git(public, "log", "-1", "--format=%s") == "zinet: move: from private\n"
    assert git(private, "log", "-1", "--format=%s") == "zinet: move: to public\n"
    in_public = set(git(public, "show", "--no-renames", "--name-only", "--format=", "HEAD").split())
    assert in_public >= {"zinet/openspec/specs/cap/spec.md", "store.registry.yaml", "README.md"} and all(
        n.startswith("zinet/") or n in {"store.registry.yaml", "README.md"} for n in in_public)
    in_private = set(git(private, "show", "--no-renames", "--name-only", "--format=", "HEAD").split())
    assert "zinet/openspec/specs/cap/spec.md" in in_private and "ARCHIVE/2026-12-24-zinet/openspec/specs/cap/spec.md" in in_private
    assert not any(n.startswith("other/") or n == "scratch.txt" for n in in_private)
    status = git(private, "status", "--porcelain")
    assert "other/openspec/specs/cap/spec.md" in status and "scratch.txt" in status       # still modified and untracked
    for bare in (bare_a, bare_b):
        assert subprocess.run(["git", "for-each-ref"], cwd=bare, capture_output=True, text=True).stdout == ""        # nothing pushed
    assert git(private, "status", "--porcelain", "--", "zinet", "ARCHIVE", "store.registry.yaml", "README.md") == ""


def test_an_ignored_archive_stays_local_and_the_move_is_committed(world, machine, monkeypatch):
    private, public, _ = world
    (private / ".gitignore").write_text("ARCHIVE/\n")
    commit_all(private, "ignore the archive")
    said = "ignored by git: stays on this machine only"
    assert any(said in line for line in move.steps(plan_for(world)))              # before ARCHIVE exists
    plan = plan_for(world)
    done = move.apply(plan)
    assert (plan.archive_dir / "openspec" / "specs" / "cap" / "spec.md").is_file()
    assert git(private, "ls-files", "--", "ARCHIVE", "zinet") == ""              # the archive is left out, the removal is committed
    assert git(private, "status", "--porcelain") == "" and git(public, "status", "--porcelain") == ""
    assert git(public, "ls-files", "--", "zinet") != ""
    assert any(said in line for line in done)


def test_a_tracked_archive_is_not_called_local(world):
    assert not any("ignored by git" in line for line in move.steps(plan_for(world)))


def test_no_commit_leaves_the_changes_staged(world, machine):
    private, public, _ = world
    heads = (head(private), head(public))
    move.apply(plan_for(world, today="2026-12-24"), commit=False)
    assert (head(private), head(public)) == heads
    staged_public = git(public, "diff", "--cached", "--name-only").split()
    assert "zinet/openspec/specs/cap/spec.md" in staged_public and "store.registry.yaml" in staged_public
    assert "ARCHIVE/2026-12-24-zinet/openspec/specs/cap/spec.md" in git(private, "diff", "--cached", "--name-only")


def test_a_forced_move_says_so_in_the_commit_message(world, machine):
    private, public, _ = world
    move.apply(plan_for(world), forced_note="Forced: the visibility check and 2 audit finding(s) were let through.")
    for root in (private, public):
        assert "Forced: the visibility check" in git(root, "log", "-1", "--format=%b")


# --- a failed move leaves both checkouts as they were ------------------------------------------------------------------------

def state_of(world, machine):
    private, public, _ = world
    return snapshot(private, public), machine.registered, {r: sorted(p.name for p in (r / "ARCHIVE").glob("*")) if (r / "ARCHIVE").exists() else None
                                                           for r in (private, public)}


def assert_unchanged_after(world, machine, expect_in_message="everything was undone"):
    before = state_of(world, machine)
    with pytest.raises(move.MoveFailed) as exc:
        move.apply(plan_for(world, today="2026-12-24"))
    assert state_of(world, machine) == before
    assert expect_in_message in exc.value.message
    return exc.value.message


def test_registration_fails_after_the_copy(world, machine):
    private, _, _ = world
    (private / "repo.locations.yaml").write_text("locations:\n  zinet: /code/zinet\n")
    commit_all(private, "locations are ignored in real life; here they are tracked")
    machine.fail("register-once")                  # the registration fails once; putting the old one back works
    message = assert_unchanged_after(world, machine)
    assert "register the id at the target" in message and "cannot register" in message


def test_unregistering_fails_first(world, machine):
    machine.fail("unregister-once")
    assert "cannot unregister" in assert_unchanged_after(world, machine)


def test_archiving_fails(world, machine):
    private, _, _ = world
    (private / "ARCHIVE").write_text("a file where the folder should be")
    commit_all(private, "block ARCHIVE")
    assert "archive the source folder" in assert_unchanged_after(world, machine)


def install_hook(root, text="exit 1"):
    hook = root / ".git" / "hooks" / "pre-commit"
    hook.write_text(f"#!/bin/sh\n{text}\n")
    hook.chmod(0o755)


def test_the_target_commit_fails(world, machine):
    install_hook(world[1])
    assert "commit in the target" in assert_unchanged_after(world, machine)


def test_the_source_commit_fails_after_the_target_committed(world, machine):
    install_hook(world[0])
    message = assert_unchanged_after(world, machine)
    assert "commit in the source" in message


def test_unrelated_staged_work_survives_a_rollback(world, machine):
    private, _, _ = world
    (private / "other" / "openspec" / "specs" / "cap" / "spec.md").write_text("# staged elsewhere\n")
    git(private, "add", "other")
    install_hook(private)
    before = git(private, "diff", "--cached", "--name-only")
    with pytest.raises(move.MoveFailed):
        move.apply(plan_for(world))
    assert git(private, "diff", "--cached", "--name-only") == before == "other/openspec/specs/cap/spec.md\n"


def test_a_failed_undo_says_what_is_left(world, machine):
    machine.fail("register")                       # the registration fails, and putting it back fails the same way
    private, _, _ = world
    plan = plan_for(world)
    with pytest.raises(move.MoveFailed) as exc:
        move.apply(plan)
    assert "NOT undone" in exc.value.message and f"openspec store register {plan.src_dir} --id zinet" in exc.value.message


# --- the command, end to end -----------------------------------------------------------------------------------------------------

def test_help_lists_every_option():
    out = CliRunner().invoke(main, ["move", "--help"]).output
    for option in ("--from", "--to", "--check", "--dry-run", "--force", "--no-commit"):
        assert option in out


def test_a_full_move_through_the_command(world, gh, machine, monkeypatch):
    private, public, _ = world
    heads = (count(private), count(public))
    result = run_move(world, monkeypatch)
    assert result.exit_code == 0, result.output
    assert "moved     : zinet (private -> public)" in result.output and "nothing was pushed" in result.output
    assert (public / "zinet" / "openspec" / "specs" / "cap" / "spec.md").is_file() and not (private / "zinet").exists()
    assert machine.registered["zinet"] == str((public / "zinet").resolve())
    assert (count(private), count(public)) == (heads[0] + 1, heads[1] + 1)
    assert git(private, "status", "--porcelain") == "" == git(public, "status", "--porcelain")


def test_move_with_no_commit_stages_only(world, gh, machine, monkeypatch):
    private, public, _ = world
    before = (head(private), head(public))
    result = run_move(world, monkeypatch, "--no-commit")
    assert result.exit_code == 0 and "staged, not committed" in result.output
    assert (head(private), head(public)) == before and git(public, "diff", "--cached", "--name-only").strip()


def test_a_blocked_move_changes_nothing_and_exits_1(world, gh, machine, monkeypatch):
    private, public, _ = world
    gh(zinet="PRIVATE")
    before = (snapshot(private, public), machine.registered)
    result = run_move(world, monkeypatch)
    assert result.exit_code == 1 and "result    : blocked" in result.output
    assert (snapshot(private, public), machine.registered) == before


def test_a_forced_move_goes_through_and_both_commits_say_so(world, gh, machine, monkeypatch):
    private, public, _ = world
    gh(zinet="PRIVATE")
    result = run_move(world, monkeypatch, "--force")
    assert result.exit_code == 0, result.output
    for root in (private, public):
        assert "Moved with --force" in git(root, "log", "-1", "--format=%b")


def test_a_failure_inside_the_command_is_reported_and_undone(world, gh, machine, monkeypatch):
    private, public, _ = world
    machine.fail("register-once")
    before = (snapshot(private, public), machine.registered)
    result = run_move(world, monkeypatch)
    assert result.exit_code == 1 and "everything was undone" in result.output
    assert (snapshot(private, public), machine.registered) == before


# --- README tables: the old tool's marker wording, and a README with no markers ----------------------------------------------------

def test_a_readme_table_with_the_old_tools_marker_wording_is_regenerated(world, machine):
    private, public, _ = world
    readme = private / "README.md"
    readme.write_text(readme.read_text().replace("by `openspec-store registry`", "by `graph-store registry`"))
    commit_all(private, "old marker wording")
    assert "graph-store registry" in readme.read_text()
    move.apply(plan_for(world), commit=False)
    text = readme.read_text()
    assert "[zinet]" not in text and "[other]" in text and "by `openspec-store registry`" in text
    assert CliRunner().invoke(main, ["registry", "--check", "--store", str(private)]).exit_code == 0


def test_a_readme_without_markers_is_reported_and_the_move_still_happens(world, machine):
    private, public, _ = world
    (private / "README.md").write_text("# no table here\n")
    commit_all(private, "no markers")
    messages = move.apply(plan_for(world), commit=False)
    assert any(m.startswith("warning:") and str(private / "README.md") in m for m in messages)
    assert (public / "zinet").is_dir() and (private / "README.md").read_text() == "# no table here\n"


def test_no_warning_when_the_tables_were_updated(world, machine):
    assert not [m for m in move.apply(plan_for(world), commit=False) if m.startswith("warning:")]
