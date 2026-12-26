import subprocess
from datetime import date

import pytest
from click.testing import CliRunner

from openspec_store import cli, locations, register, registry
from openspec_store.cli import main

CONFIG = "schema: spec-driven\n\ncontext: |\n  hello\n"


def snapshot(*roots):
    return {str(p): (p.read_bytes() if p.is_file() else None) for root in roots for p in root.rglob("*")}


@pytest.fixture
def env(tmp_path, monkeypatch):
    """A checkout with stores `demo` and `other`, the code repo of `demo`, and a fake openspec."""
    checkout, repo = tmp_path / "checkout", tmp_path / "demo-code"
    (checkout / "openspec_store" / "openspec").mkdir(parents=True)
    for store_id in ("demo", "other"):
        folder = checkout / store_id
        (folder / ".openspec-store").mkdir(parents=True)
        (folder / ".openspec-store" / "store.yaml").write_text(f"version: 1\nid: {store_id}\n")
        (folder / "openspec" / "specs" / "cap").mkdir(parents=True)
        (folder / "openspec" / "specs" / "cap" / "spec.md").write_text("spec")
        (folder / "openspec" / "changes" / "wip").mkdir(parents=True)
        (folder / "openspec" / "config.yaml").write_text(CONFIG)
    (repo / "openspec").mkdir(parents=True)
    (repo / "openspec" / "config.yaml").write_text("store: demo\n\nschema: spec-driven\n")
    stores = [{"id": i, "folder": i, "name": i, "status": "integrated"} for i in ("demo", "other")]
    registry.save(checkout, stores)
    (checkout / "README.md").write_text(f"{registry.BEGIN}\n{registry.table(stores)}\n{registry.END}\n")
    locations.record(checkout, "demo", repo)
    locations.record(checkout, "other", tmp_path)
    registered = {i: checkout / i for i in ("demo", "other")} | {"openspec-store": checkout / "openspec_store"}
    calls = []

    def fake_run(cmd, cwd):
        calls.append(cmd)
        return subprocess.CompletedProcess(cmd, 0, "ok", "")

    monkeypatch.setattr(register, "_run", fake_run)
    monkeypatch.setattr(cli, "registered_stores", lambda strict=False: registered)
    return checkout, repo, calls, registered


def run(*args):
    return CliRunner().invoke(main, ["register", *args])


def remove(store_id="demo", *args):
    return run("--id", store_id, "--remove", *args)


def archived(checkout):
    return checkout / "ARCHIVE" / f"{date.today().isoformat()}-demo"


def test_remove_archives_every_file_and_forgets_the_store(env):
    checkout, repo, calls, _ = env
    before = {p.relative_to(checkout / "demo"): p.read_bytes() for p in (checkout / "demo").rglob("*") if p.is_file()}
    other = snapshot(checkout / "other")
    result = remove()
    assert result.exit_code == 0, result.output
    assert not (checkout / "demo").exists()
    assert all((archived(checkout) / rel).read_bytes() == body for rel, body in before.items())
    assert calls == [["openspec", "store", "unregister", "demo"]]
    assert [s["id"] for s in registry.load(checkout)] == ["other"]
    assert "demo" not in (checkout / "README.md").read_text()
    assert list(locations.load(checkout)) == ["other"]
    assert snapshot(checkout / "other") == other
    entry = (archived(checkout) / "registry-entry.yaml").read_text()
    assert "id: demo" in entry and str(repo) not in entry
    assert (repo / "openspec" / "config.yaml").read_text() == CONFIG
    assert sorted(p.name for p in (repo / "openspec").iterdir()) == ["config.yaml"]


def test_not_registered_on_this_machine_is_still_removed(env):
    checkout, _, calls, registered = env
    del registered["demo"]
    assert remove().exit_code == 0
    assert archived(checkout).is_dir() and not calls


@pytest.mark.parametrize("case", ["unknown", "tooling", "elsewhere", "taken", "wrong-folder", "outside"])
def test_refusals_change_nothing(env, tmp_path, case):
    checkout, _, calls, registered = env
    store_id = {"unknown": "nope", "tooling": "openspec-store"}.get(case, "demo")
    if case == "elsewhere":
        registered["demo"] = tmp_path / "somewhere"
    if case == "taken":
        archived(checkout).mkdir(parents=True)
    if case in ("wrong-folder", "outside"):
        registry.save(checkout, [{"id": "demo", "folder": "other" if case == "wrong-folder" else ".."}])
    before = snapshot(tmp_path)
    result = remove(store_id)
    assert result.exit_code != 0, result.output
    assert snapshot(tmp_path) == before and not calls


@pytest.mark.parametrize("args", [["--remove"], ["--id", "demo", "--remove", "."], ["--id", "demo", "--remove", "--status", "x"],
                                  ["--id", "demo", "--remove", "--notes", "x"]])  # a bare `register` is valid now: it means the current folder
def test_conflicting_or_missing_arguments(env, args):
    checkout, _, calls, _ = env
    result = run(*args)
    assert result.exit_code == 2, result.output
    assert (checkout / "demo").is_dir() and not calls


def test_dry_run_shows_the_plan_and_changes_nothing(env, tmp_path):
    checkout, _, calls, _ = env
    before = snapshot(tmp_path)
    result = remove("demo", "--dry-run")
    assert result.exit_code == 0, result.output
    assert str(archived(checkout)) in result.output and "hello" in result.output
    assert snapshot(tmp_path) == before and not calls


def test_a_failed_move_registers_the_store_again(env, monkeypatch):
    checkout, _, calls, _ = env

    def boom(self, target):
        raise OSError("busy")

    monkeypatch.setattr(register.Path, "rename", boom)
    result = remove()
    assert result.exit_code != 0 and "busy" in result.output
    assert calls[-1] == ["openspec", "store", "register", str(checkout / "demo"), "--id", "demo"]
    assert len(registry.load(checkout)) == 2 and "demo" in locations.load(checkout)


def test_a_failed_step_after_the_move_is_reported(env, monkeypatch):
    checkout, repo, _, _ = env

    def boom(*args):
        raise OSError("read-only")

    monkeypatch.setattr(registry, "save", boom)
    result = remove()
    assert result.exit_code != 0 and "left to do" in result.output and "read-only" in result.output
    assert archived(checkout).is_dir() and (repo / "openspec" / "config.yaml").read_text() == CONFIG


@pytest.mark.parametrize("case, why", [("unrecorded", "no code location"), ("missing", "is missing"),
                                       ("other-store", "has no `store: demo` line"), ("no-line", "has no `store: demo` line")])
def test_config_is_left_alone_with_a_warning(env, tmp_path, case, why):
    checkout, repo, _, _ = env
    config = repo / "openspec" / "config.yaml"
    if case == "unrecorded":
        locations.forget(checkout, "demo")
    if case == "missing":
        locations.record(checkout, "demo", tmp_path / "gone")
    if case == "other-store":
        config.write_text("store: elsewhere\n")
    if case == "no-line":
        config.write_text("schema: spec-driven\n")
    before = config.read_text()
    result = remove()
    assert result.exit_code == 0 and why in result.output, result.output
    assert config.read_text() == before and archived(checkout).is_dir()


def test_an_unreachable_openspec_stops_a_removal(monkeypatch):
    def missing(*args, **kwargs):
        raise FileNotFoundError("openspec")

    monkeypatch.setattr(cli.subprocess, "run", missing)
    assert cli.registered_stores() == {}
    with pytest.raises(cli.click.ClickException):
        cli.registered_stores(strict=True)
