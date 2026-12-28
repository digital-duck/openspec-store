import json
import subprocess
from pathlib import Path

import click
import pytest
from click.testing import CliRunner

from openspec_store import cli, locations, register, registry
from openspec_store.cli import main


def git(cwd, *args):
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.com", *args], cwd=cwd, check=True, capture_output=True)


@pytest.fixture
def env(tmp_path, monkeypatch):
    """A checkout with a tooling store, a fake `openspec store register`, and a temporary home."""
    checkout = tmp_path / "checkout"
    (checkout / "openspec_store").mkdir(parents=True)
    stores = {"openspec-store": checkout / "openspec_store"}

    def fake_run(cmd, cwd):
        if cmd[0] == "git":
            return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
        if cmd[:3] == ["openspec", "store", "register"]:
            stores[cmd[-1]] = Path(cmd[3])
        return subprocess.CompletedProcess(cmd, 0, "ok", "")

    monkeypatch.setattr(register, "_run", fake_run)
    monkeypatch.setattr(cli, "registered_stores", lambda: dict(stores))
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    monkeypatch.delenv(locations.CLONE_DIR_VAR, raising=False)
    return checkout, stores


@pytest.fixture
def bare(tmp_path):
    """A bare repo to clone from, as a file:// URL."""
    work = tmp_path / "work"
    work.mkdir()
    git(work, "init", "-q")
    (work / "a.txt").write_text("a")
    git(work, "add", "-A")
    git(work, "commit", "-qm", "a")
    git(tmp_path, "clone", "-q", "--bare", str(work), "demo.git")
    return f"file://{tmp_path / 'demo.git'}"


def folder(tmp_path, name, store=None):
    repo = tmp_path / name
    (repo / "openspec").mkdir(parents=True)
    if store:
        (repo / "openspec" / "config.yaml").write_text(f"store: {store}\n\nschema: spec-driven\n")
    return repo


def run(*args):
    return CliRunner().invoke(main, list(args))


def listed():
    result = run("locations", "--json")
    assert result.exit_code == 0, result.output
    return {row["id"]: row for row in json.loads(result.output)["stores"]}


def snapshot(root):
    return {str(p): p.read_bytes() for p in sorted(root.rglob("*")) if p.is_file()}


def test_missing_file_round_trip_and_moved_folder(env, tmp_path):
    checkout, stores = env
    assert locations.load(checkout) == {}
    repo = folder(tmp_path, "demo")
    stores["demo"] = checkout / "demo"
    locations.record(checkout, "demo", repo)
    assert locations.load(checkout) == {"demo": str(repo)}
    assert listed()["demo"]["missing"] is False
    repo.rename(tmp_path / "moved")
    assert listed()["demo"] == {"id": "demo", "store": str(checkout / "demo"), "path": str(repo), "missing": True, "url": None}


@pytest.mark.parametrize("text", ["locations: [a]\n", "nonsense\n", "locations: {a: 1}\n", ":\n  -["])
def test_a_broken_file_is_not_overwritten(env, tmp_path, text):
    checkout, _ = env
    (checkout / locations.FILE).write_text(text)
    result = run("register", str(folder(tmp_path, "demo")))
    assert result.exit_code != 0 and locations.FILE in result.output
    assert (checkout / locations.FILE).read_text() == text and not (checkout / "demo").exists()


def test_register_records_the_location_outside_the_registry(env, tmp_path):
    checkout, _ = env
    repo = folder(tmp_path, "demo")
    assert run("register", str(repo)).exit_code == 0
    assert locations.load(checkout) == {"demo": str(repo)}
    assert str(tmp_path) not in (checkout / registry.FILE).read_text()


def test_an_already_registered_repo_only_gets_a_location(env, tmp_path):
    checkout, stores = env
    repo = folder(tmp_path, "openspec-ui", store="ui")          # id comes from the store: line, not the folder
    stores["ui"] = checkout / "ui"
    before = snapshot(repo)
    result = run("register", str(repo))
    assert result.exit_code == 0 and "already registered" in result.output, result.output
    assert locations.load(checkout) == {"ui": str(repo)}
    assert snapshot(repo) == before and not (checkout / "ui").exists() and not (checkout / registry.FILE).exists()


def test_a_pointer_to_an_unknown_store_is_refused(env, tmp_path):
    checkout, _ = env
    result = run("register", str(folder(tmp_path, "demo", store="nowhere")))
    assert result.exit_code != 0 and "nowhere" in result.output and not (checkout / locations.FILE).exists()


@pytest.mark.parametrize("pointer", [None, "demo"])
def test_dry_run_records_nothing(env, tmp_path, pointer):
    checkout, stores = env
    if pointer:
        stores["demo"] = checkout / "demo"
    assert run("register", str(folder(tmp_path, "demo", store=pointer)), "--dry-run").exit_code == 0
    assert not (checkout / locations.FILE).exists()


def test_listing_covers_the_tooling_and_unrecorded_stores_and_writes_nothing(env, tmp_path):
    checkout, stores = env
    stores["demo"] = checkout / "demo"
    registry.save(checkout, [{"id": "demo", "url": "https://github.com/o/demo"}])
    before = snapshot(checkout)
    rows = listed()
    assert rows["openspec-store"]["path"] == str(checkout / "openspec_store") and not rows["openspec-store"]["missing"]
    assert rows["demo"]["path"] is None and rows["demo"]["url"] == "https://github.com/o/demo" and not rows["demo"]["missing"]
    text = run("locations")
    assert text.exit_code == 0 and "no location" in text.output
    assert snapshot(checkout) == before


def test_url_is_cloned_into_the_default_folder_and_reused(env, tmp_path, bare):
    checkout, _ = env
    target = tmp_path / "home" / "openspec" / "worktree" / "demo"
    assert run("register", bare).exit_code == 0
    assert (target / "a.txt").is_file() and locations.load(checkout) == {"demo": str(target)}
    (target / "local.txt").write_text("kept")
    again = run("register", bare)
    assert again.exit_code == 0 and (target / "local.txt").read_text() == "kept", again.output


def test_url_is_cloned_into_the_set_folder(env, tmp_path, bare, monkeypatch):
    checkout, _ = env
    monkeypatch.setenv(locations.CLONE_DIR_VAR, str(tmp_path / "elsewhere"))
    assert run("register", bare).exit_code == 0
    assert locations.load(checkout) == {"demo": str(tmp_path / "elsewhere" / "demo")}


def test_url_dry_run_clones_nothing(env, tmp_path, bare):
    checkout, _ = env
    result = run("register", bare, "--dry-run")
    assert result.exit_code == 0 and "would clone" in result.output
    assert not (tmp_path / "home").exists() and not (checkout / locations.FILE).exists()


@pytest.mark.parametrize("kind", ["folder", "other-clone", "file"])
def test_a_taken_target_changes_nothing(env, tmp_path, bare, kind):
    checkout, _ = env
    target = tmp_path / "home" / "openspec" / "worktree" / "demo"
    target.parent.mkdir(parents=True)
    if kind == "file":
        target.write_text("x")
    else:
        target.mkdir()
        (target / "mine.txt").write_text("x")
        if kind == "other-clone":
            git(target, "init", "-q")
            git(target, "remote", "add", "origin", "https://example.com/other/demo.git")
    before = snapshot(tmp_path / "home")
    result = run("register", bare)
    assert result.exit_code != 0 and "not a clone" in result.output
    assert snapshot(tmp_path / "home") == before and not (checkout / "demo").exists()


def test_failed_clone_registers_nothing(env, tmp_path):
    checkout, stores = env
    result = run("register", f"file://{tmp_path / 'absent.git'}")
    assert result.exit_code != 0 and "failed" in result.output
    assert list(stores) == ["openspec-store"] and not (checkout / "absent").exists() and not (checkout / locations.FILE).exists()
    assert not (tmp_path / "home" / "openspec" / "worktree" / "absent").exists()


@pytest.mark.parametrize("url, clean", [
    ("https://user:tok@github.com/o/r.git", "https://github.com/o/r.git"),
    ("https://tok@github.com/o/r", "https://github.com/o/r"),
    ("ssh://git:pw@host/o/r.git", "ssh://git@host/o/r.git"),
    ("ssh://git@host/o/r.git", "ssh://git@host/o/r.git"),
    ("git@github.com:o/r.git", "git@github.com:o/r.git"),
])
def test_credentials_are_dropped(url, clean):
    assert locations.without_credentials(url) == clean
    assert locations.is_url(url)


def test_credentials_reach_no_file_and_no_output(env, tmp_path, bare, monkeypatch):
    """git is given the full URL; the clone's origin, the registry and the output are not."""
    checkout, _ = env
    secret = "https://user:s3cret@example.com/o/demo.git"
    real = subprocess.run
    seen = []

    def fake(cmd, *args, **kwargs):
        if cmd[:2] == ["git", "clone"]:
            seen.append(cmd[3])
            done = real(["git", "clone", "-q", "--", bare, cmd[4]], capture_output=True)
            real(["git", "remote", "set-url", "origin", cmd[3]], cwd=cmd[4], check=True)
            return done
        return real(cmd, *args, **kwargs)

    monkeypatch.setattr(subprocess, "run", fake)
    result = run("register", secret)
    assert result.exit_code == 0, result.output
    target = tmp_path / "home" / "openspec" / "worktree" / "demo"
    assert seen == [secret] and "s3cret" not in result.output
    for f in [target / ".git" / "config", checkout / registry.FILE, checkout / locations.FILE]:
        assert "s3cret" not in f.read_text(), f
    assert registry.load(checkout)[0]["url"] == "https://example.com/o/demo"


def test_an_origin_with_a_token_does_not_reach_the_registry(env, tmp_path):
    checkout, _ = env
    repo = folder(tmp_path, "demo")
    git(repo, "init", "-q")
    git(repo, "remote", "add", "origin", "https://s3cret@github.com/o/demo.git")
    result = run("register", str(repo))
    assert result.exit_code == 0 and "s3cret" not in (checkout / registry.FILE).read_text(), result.output


@pytest.mark.parametrize("a, b", [
    ("https://github.com/o/r", "git@github.com:o/r.git"),
    ("https://github.com/o/r.git", "ssh://git@github.com/o/r"),
    ("https://user:tok@github.com/o/r/", "git@github.com:o/r.git"),
    ("ssh://git@github.com:22/o/r.git", "https://GitHub.com/o/r"),
    ("git@github.com:o/r.git", "git@github.com:o/r"),
    ("https://gitlab.example.com/group/sub/r.git", "git@gitlab.example.com:group/sub/r.git"),
])
def test_the_forms_of_one_repo_url_are_the_same_repo(a, b):
    assert locations._same(a, b) and locations._same(b, a)


@pytest.mark.parametrize("a, b", [
    ("https://github.com/o/r", "git@github.com:o/other.git"),
    ("https://github.com/o/r", "git@github.com:p/r.git"),
    ("https://github.com/o/r", "git@gitlab.com:o/r.git"),
    ("https://github.com/o/r", "https://github.com/O/r"),
    ("https://github.com/o/r", ""),
    ("", ""),
])
def test_different_repos_are_not_the_same(a, b):
    assert not locations._same(a, b)


def test_a_clone_made_over_https_is_found_when_registered_by_its_ssh_url(tmp_path, monkeypatch):
    base = tmp_path / "wt"
    monkeypatch.setenv(locations.CLONE_DIR_VAR, str(base))
    target = base / "demo"
    target.mkdir(parents=True)
    subprocess.run(["git", "init", "-q", str(target)], check=True)
    subprocess.run(["git", "remote", "add", "origin", "https://github.com/o/demo"], cwd=target, check=True)
    assert locations.already_cloned("git@github.com:o/demo.git", target)
    with pytest.raises(click.ClickException, match="not a clone of"):
        locations.already_cloned("git@github.com:o/other.git", target)


def test_register_without_a_repo_uses_the_current_folder(env, tmp_path, monkeypatch):
    checkout, _ = env
    repo = folder(tmp_path, "demo")
    monkeypatch.chdir(repo)
    result = run("register")
    assert result.exit_code == 0, result.output
    assert f"repo  : {repo.resolve()}" in result.output and "store : demo" in result.output
    assert locations.load(checkout) == {"demo": str(repo.resolve())}


def test_register_without_a_repo_and_with_id_names_that_store(env, tmp_path, monkeypatch):
    checkout, _ = env
    monkeypatch.chdir(folder(tmp_path, "SPL.py"))
    assert run("register", "--id", "mine").exit_code == 0
    assert list(locations.load(checkout)) == ["mine"]


def test_no_repo_means_exactly_the_current_folder(env, tmp_path, monkeypatch):
    repo = folder(tmp_path, "demo")
    monkeypatch.chdir(repo)
    assert run("register", "--dry-run").output == run("register", str(repo), "--dry-run").output


def test_an_already_registered_repo_is_recorded_where_its_store_is(tmp_path, monkeypatch):
    from openspec_store import cli
    a, b, code = tmp_path / "a", tmp_path / "b", tmp_path / "app"
    for folder in (a / "openspec_store", b / "app" / "openspec", code / "openspec"):
        folder.mkdir(parents=True)
    (b / "app" / "openspec" / "config.yaml").write_text("schema: spec-driven\n")
    (code / "openspec" / "config.yaml").write_text("store: app\n")
    monkeypatch.setattr(cli, "registered_stores", lambda strict=False: {"openspec-store": a / "openspec_store", "app": b / "app"})
    run = lambda *args: CliRunner().invoke(cli.main, ["register", str(code), *args])
    refused = run("--store", str(a))
    assert refused.exit_code == 1 and str(b) in refused.output
    assert run().exit_code == 0
    assert locations.load(b) == {"app": str(code)} and locations.load(a) == {}
    assert run("--store", str(b)).exit_code == 0
