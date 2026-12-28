"""`setup`, `connect` and `backup`, with real git and a fake openspec."""
import json
import subprocess
from pathlib import Path

import pytest
from click.testing import CliRunner

from openspec_store import checkout as co, cli, register, registry
from openspec_store.cli import main
from openspec_store.visibility import NOT_PUBLIC, PUBLIC, UNKNOWN, Visibility

TOKEN = "s3cr3t-token"


def git(cwd, *args):
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


@pytest.fixture
def env(tmp_path, monkeypatch):
    """A home folder with a git identity, and OpenSpec's list of stores as a dict."""
    home = tmp_path / "home"
    home.mkdir()
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    monkeypatch.delenv("XDG_CONFIG_HOME", raising=False)
    (home / ".gitconfig").write_text("[user]\n\tname = T\n\temail = t@example.com\n[init]\n\tdefaultBranch = main\n")
    listed: dict[str, Path] = {}
    real = register._run

    def fake_run(cmd, cwd):
        if cmd[0] != "openspec":
            return real(cmd, cwd)
        if cmd[:3] == ["openspec", "store", "register"]:
            listed[cmd[cmd.index("--id") + 1]] = Path(cmd[3])
        return subprocess.CompletedProcess(cmd, 0, "ok", "")

    monkeypatch.setattr(register, "_run", fake_run)
    monkeypatch.setattr(cli, "registered_stores", lambda strict=False: dict(listed))
    return home, listed


def see(monkeypatch, status, reason=""):
    monkeypatch.setattr(co.backup, "__defaults__", (None, False, False, lambda url: Visibility(status, reason)))


def run(*args):
    return CliRunner().invoke(main, [str(a) for a in args])


def ok(*args):
    result = run(*args)
    assert result.exit_code == 0, result.output
    return result


def make_checkout(folder, *ids):
    folder.mkdir(parents=True)
    for i in ids:
        (folder / i / "openspec").mkdir(parents=True)
        (folder / i / "openspec" / "config.yaml").write_text("schema: spec-driven\n")
        (folder / i / ".openspec-store").mkdir()
        (folder / i / ".openspec-store" / "store.yaml").write_text(f"version: 1\nid: {i}\n")
    (folder / "ARCHIVE" / "2026-01-01-old" / "openspec").mkdir(parents=True)
    (folder / "ARCHIVE" / "2026-01-01-old" / "openspec" / "config.yaml").write_text("")
    registry.save(folder, [{"id": i} for i in ids])
    git(folder, "init", "-q")
    git(folder, "add", "-A")
    git(folder, "commit", "-qm", "one")
    return folder


# --- setup

def test_setup_makes_a_checkout_with_one_commit_in_the_default_folder(env):
    made = json.loads(ok("setup", "--json").output)
    folder = env[0] / "openspec" / "my-store"
    assert made == {"folder": str(folder), "committed": True, "problem": None, "dry_run": False}
    assert git(folder, "rev-list", "--count", "HEAD") == "1" and git(folder, "status", "--porcelain") == ""
    assert registry.load(folder) == [] and registry.BEGIN in (folder / "README.md").read_text()


def test_a_repo_can_be_registered_into_the_new_checkout(env, tmp_path):
    folder = tmp_path / "mine"
    ok("setup", folder)
    code = tmp_path / "app"
    code.mkdir()
    ok("register", code, "--store", folder)
    assert (folder / "app" / "openspec" / "specs").is_dir() and "| app | `app` |" in (folder / "README.md").read_text()
    assert (folder / "repo.locations.yaml").is_file() and "repo.locations" not in git(folder, "status", "--porcelain")


def test_setup_refuses_a_used_folder_and_accepts_an_empty_one(env, tmp_path):
    used, empty = tmp_path / "used", tmp_path / "empty"
    used.mkdir(), empty.mkdir()
    (used / "x").write_text("x")
    result = run("setup", used)
    assert result.exit_code == 1 and "not empty" in result.output and [p.name for p in used.iterdir()] == ["x"]
    ok("setup", empty)


def test_setup_keeps_the_checkout_when_the_commit_is_refused(env, tmp_path):
    (env[0] / ".gitconfig").write_text("[user]\n\tuseConfigOnly = true\n")
    made = json.loads(ok("setup", tmp_path / "mine", "--json").output)
    assert not made["committed"] and made["problem"] and registry.path(tmp_path / "mine").is_file()


def test_setup_dry_run_makes_nothing(env, tmp_path):
    assert "dry run" in ok("setup", tmp_path / "mine", "--dry-run").output and not (tmp_path / "mine").exists()


# --- connect

def test_connect_clones_a_url_and_registers_every_store_but_archived_ones(env, tmp_path):
    source = make_checkout(tmp_path / "remote" / "stores", "a", "b")
    out = json.loads(ok("connect", f"file://{source}", "--json").output)
    folder = env[0] / "openspec" / "stores"
    assert out["folder"] == str(folder) and [(s["id"], s["state"]) for s in out["stores"]] == [("a", "registered"), ("b", "registered")]
    assert env[1] == {"a": folder / "a", "b": folder / "b"}
    ok("connect", f"file://{source}")  # again: the clone is reused


def test_connect_only_some_or_none(env, tmp_path):
    folder = make_checkout(tmp_path / "stores", "a", "b")
    out = json.loads(ok("connect", folder, "--none", "--json").output)
    assert {s["state"] for s in out["stores"]} == {"available"} and not env[1]
    out = json.loads(ok("connect", folder, "--only", "b", "--json").output)
    assert [(s["id"], s["state"]) for s in out["stores"]] == [("a", "available"), ("b", "registered")] and set(env[1]) == {"b"}


def test_connect_refuses_an_unknown_id_before_registering_any(env, tmp_path):
    folder = make_checkout(tmp_path / "stores", "a")
    result = run("connect", folder, "--only", "a", "--only", "zz")
    assert result.exit_code == 1 and "zz" in result.output and not env[1]


def test_connect_leaves_an_id_registered_elsewhere(env, tmp_path):
    folder = make_checkout(tmp_path / "stores", "a", "b")
    env[1]["a"] = tmp_path / "other" / "a"
    out = json.loads(ok("connect", folder, "--json").output)
    assert out["stores"][0]["state"] == "skipped" and str(tmp_path / "other" / "a") in out["stores"][0]["reason"]
    assert env[1] == {"a": tmp_path / "other" / "a", "b": folder / "b"}


def test_connect_takes_the_id_from_the_registry_or_the_folder_name(env, tmp_path):
    folder = make_checkout(tmp_path / "stores", "a")
    for name in ("open_x", "plain_y"):
        (folder / name / "openspec").mkdir(parents=True)
    registry.save(folder, [{"id": "ex", "folder": "open_x"}])
    assert [f.id for f in co.stores_in(folder)] == ["a", "ex", "plain-y"]


def test_connect_refuses_a_folder_that_is_no_checkout(env, tmp_path):
    (tmp_path / "src").mkdir()
    assert "not a store checkout" in run("connect", tmp_path).output and not env[1]


def test_connect_dry_run(env, tmp_path):
    source = make_checkout(tmp_path / "remote" / "stores", "a")
    assert "would clone" in ok("connect", f"file://{source}", "--dry-run").output
    assert "would be registered" in ok("connect", source, "--dry-run").output
    assert not (env[0] / "openspec").exists() and not env[1]


# --- backup

@pytest.fixture
def mine(env, tmp_path, monkeypatch):
    see(monkeypatch, NOT_PUBLIC, "the repo is private")
    folder, bare = tmp_path / "mine", tmp_path / "bare.git"
    ok("setup", folder)
    git(tmp_path, "init", "-q", "--bare", str(bare))
    return folder, bare


def read(folder, *args):
    return json.loads(ok("backup", "--store", folder, "--json", *args).output)


def test_backup_reads_without_changing(mine):
    folder, bare = mine
    now = read(folder)
    assert (now["remote"], now["unpushed"], now["backed_up"], now["visibility"]) == (None, 1, False, None)
    (folder / "new file.md").write_text("x")
    assert read(folder)["uncommitted"] == ["new file.md"] and git(folder, "rev-list", "--count", "HEAD") == "1"


def test_backup_commits_and_pushes_when_asked(mine):
    folder, bare = mine
    (folder / "new.md").write_text("x")
    now = read(folder, "--remote", f"file://{bare}", "--push")
    assert now["backed_up"] and now["visibility"] == NOT_PUBLIC
    assert git(bare, "rev-parse", "main") == git(folder, "rev-parse", "HEAD") and "new.md" in git(bare, "ls-tree", "--name-only", "main")
    (folder / "new.md").write_text("y")
    assert not read(folder)["backed_up"]


def test_backup_without_a_remote_cannot_push(mine):
    assert "no remote" in run("backup", "--store", mine[0], "--push").output


@pytest.mark.parametrize("status, said", [(PUBLIC, "is public"), (UNKNOWN, "`gh` is not installed")])
def test_a_repo_not_known_to_be_private_needs_a_yes(mine, monkeypatch, status, said):
    folder, bare = mine
    see(monkeypatch, status, "`gh` is not installed" if status == UNKNOWN else "")
    (folder / "new.md").write_text("x")
    result = run("backup", "--store", folder, "--remote", f"file://{bare}", "--push")
    assert result.exit_code == 1 and said in result.output
    assert read(folder)["remote"] is None and git(folder, "rev-list", "--count", "HEAD") == "1" and not git(bare, "branch")
    assert read(folder, "--remote", f"file://{bare}", "--push", "--allow-public")["backed_up"]


def test_a_different_remote_is_not_replaced(mine):
    folder, bare = mine
    read(folder, "--remote", f"file://{bare}")
    result = run("backup", "--store", folder, "--remote", "https://example.com/o/r")
    assert result.exit_code == 1 and "already has the remote" in result.output and read(folder)["remote"] == f"file://{bare}"


def test_a_remote_with_other_commits_is_not_forced(mine, tmp_path):
    folder, bare = mine
    other = make_checkout(tmp_path / "other", "a")
    git(other, "push", "-q", str(bare), "HEAD:main")
    before = git(bare, "rev-parse", "main")
    result = run("backup", "--store", folder, "--remote", f"file://{bare}", "--push")
    assert result.exit_code == 1 and "git push failed" in result.output and git(bare, "rev-parse", "main") == before


# --- secrets

@pytest.mark.parametrize("url", [f"https://{TOKEN}@example.com/o/r.git", f"https://me:{TOKEN}@example.com/o/r.git", f"ssh://git:{TOKEN}@example.com/o/r.git"])
def test_a_url_with_a_secret_is_refused_and_not_repeated(mine, monkeypatch, url):
    ran = []
    real = subprocess.run
    monkeypatch.setattr(subprocess, "run", lambda cmd, **kw: ran.append(cmd) or real(cmd, **kw))
    for args in (("connect", url), ("connect", url, "--dry-run"), ("backup", "--store", mine[0], "--remote", url, "--push")):
        result = run(*args)
        assert result.exit_code == 1 and "leave it out" in result.output and TOKEN not in result.output
    assert TOKEN not in str(ran)


def test_an_ssh_user_is_not_a_secret():
    for url in ("git@github.com:o/r.git", "ssh://git@github.com/o/r.git", "https://github.com/o/r"):
        assert co.check_url(url) == url
