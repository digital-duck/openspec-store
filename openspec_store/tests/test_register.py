import subprocess

import pytest
from click.testing import CliRunner

from openspec_store import cli, register, registry
from openspec_store.cli import main


@pytest.fixture
def env(tmp_path, monkeypatch):
    """A checkout, a code repo with local specs and changes, and a fake openspec."""
    checkout = tmp_path / "checkout"
    (checkout / "openspec_store").mkdir(parents=True)
    repo = tmp_path / "Open-UI.py"
    (repo / "openspec" / "specs" / "cap-a").mkdir(parents=True)
    (repo / "openspec" / "specs" / "cap-a" / "spec.md").write_text("spec")
    (repo / "openspec" / "changes" / "archive" / "2026-01-01-old").mkdir(parents=True)
    (repo / "openspec" / "changes" / "new-one").mkdir(parents=True)
    (repo / "openspec" / "changes" / "new-one" / "proposal.md").write_text("p")
    (repo / "openspec" / "config.yaml").write_text("schema: spec-driven\n\ncontext: |\n  hello\n")
    (repo / "openspec" / "specs" / ".gitkeep").write_text("")
    subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
    subprocess.run(["git", "add", "-A"], cwd=repo, check=True)
    calls = []

    def fake_run(cmd, cwd):
        calls.append(cmd)
        if cmd[0] == "git":
            return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
        return subprocess.CompletedProcess(cmd, 0, "ok", "")

    monkeypatch.setattr(register, "_run", fake_run)
    monkeypatch.setattr(cli, "registered_stores", lambda: {"openspec-store": checkout / "openspec_store"})
    return checkout, repo, calls


def run(*args):
    return CliRunner().invoke(main, ["register", *args])


def test_default_id_is_derived_from_the_folder_name(tmp_path):
    assert register.default_id(tmp_path / "SPL.py") == "spl-py"
    assert register.default_id(tmp_path / "openspec-ui") == "openspec-ui"


def test_register_migrates_and_points_the_repo(env):
    checkout, repo, calls = env
    result = run(str(repo))
    assert result.exit_code == 0, result.output
    store = checkout / "open-ui-py"
    assert (store / ".openspec-store" / "store.yaml").read_text() == "version: 1\nid: open-ui-py\n"
    assert (store / "openspec" / "specs" / "cap-a" / "spec.md").read_text() == "spec"
    assert (store / "openspec" / "changes" / "archive" / "2026-01-01-old").is_dir()
    assert (store / "openspec" / "changes" / "new-one" / "proposal.md").is_file()
    assert "context:" in (store / "openspec" / "config.yaml").read_text()
    assert (repo / "openspec" / "config.yaml").read_text() == "store: open-ui-py\n\nschema: spec-driven\n"
    assert not (repo / "openspec" / "specs").exists()
    assert any(c[:3] == ["openspec", "store", "register"] for c in calls)


def test_id_option(env):
    checkout, repo, _ = env
    assert run(str(repo), "--id", "ui").exit_code == 0
    assert (checkout / "ui" / "openspec" / "specs" / "cap-a").is_dir()
    assert "store: ui" in (repo / "openspec" / "config.yaml").read_text()


def test_dry_run_changes_nothing(env):
    checkout, repo, calls = env
    result = run(str(repo), "--dry-run")
    assert result.exit_code == 0 and "dry run" in result.output
    assert not (checkout / "open-ui-py").exists() and (repo / "openspec" / "specs").is_dir() and not calls


def test_a_new_repo_without_openspec_gets_a_pointer(env, tmp_path):
    checkout, _, _ = env
    fresh = tmp_path / "fresh"
    fresh.mkdir()
    assert run(str(fresh)).exit_code == 0
    assert (fresh / "openspec" / "config.yaml").read_text().startswith("store: fresh")
    assert (checkout / "fresh" / "openspec" / "changes" / "archive").is_dir()


def test_second_run_only_records_the_location(env):
    checkout, repo, _ = env
    assert run(str(repo)).exit_code == 0
    pointer = (repo / "openspec" / "config.yaml").read_text()
    again = run(str(repo))
    assert again.exit_code == 0 and "already registered" in again.output, again.output
    assert (repo / "openspec" / "config.yaml").read_text() == pointer


def test_id_registered_elsewhere_is_refused(env, monkeypatch, tmp_path):
    checkout, repo, _ = env
    monkeypatch.setattr(cli, "registered_stores", lambda: {"openspec-store": checkout / "openspec_store", "ui": tmp_path / "other"})
    result = run(str(repo), "--id", "ui")
    assert result.exit_code != 0 and "already registered" in result.output


def test_name_clash_aborts_before_changing_anything(env):
    checkout, repo, _ = env
    (checkout / "x" / "openspec" / "specs" / "cap-a").mkdir(parents=True)
    (checkout / "x" / "openspec" / "config.yaml").write_text("schema: spec-driven\n")
    result = run(str(repo), "--id", "x")
    assert result.exit_code != 0 and "already exists" in result.output
    assert (repo / "openspec" / "specs" / "cap-a").is_dir()


def test_bad_id(env):
    assert run(str(env[1]), "--id", "Bad_Id").exit_code != 0


def test_register_writes_the_registry_and_the_readme_table(env):
    from openspec_store import registry
    checkout, repo, _ = env
    (checkout / "README.md").write_text(f"## Repos\n\n{registry.BEGIN}\n{registry.END}\n")
    assert run(str(repo), "--id", "ui", "--notes", "a | b").exit_code == 0
    stores = registry.load(checkout)
    assert [s["id"] for s in stores] == ["ui"] and stores[0]["status"] == "integrated" and stores[0]["name"] == "Open-UI.py"
    readme = (checkout / "README.md").read_text()
    assert "| Open-UI.py | `ui` | integrated | a \\| b |" in readme


def test_registry_command_regenerates_and_checks(env):
    from openspec_store import registry
    checkout, _, _ = env
    (checkout / "README.md").write_text(f"{registry.BEGIN}\nold\n{registry.END}\n")
    registry.save(checkout, [{"id": "openspec-store", "folder": "openspec_store", "name": "this repo", "status": "tooling"}])
    runner = CliRunner()
    assert runner.invoke(main, ["registry", "--store", str(checkout), "--check"]).exit_code == 1
    assert runner.invoke(main, ["registry", "--store", str(checkout)]).exit_code == 0
    assert "`openspec_store` / id `openspec-store`" in (checkout / "README.md").read_text()
    assert runner.invoke(main, ["registry", "--store", str(checkout), "--check"]).exit_code == 0


def test_upsert_keeps_existing_status_and_notes():
    from openspec_store import registry
    out = registry.upsert([{"id": "a", "status": "improved", "notes": "n"}], {"id": "a", "status": "", "url": "u"})
    assert out == [{"id": "a", "status": "improved", "notes": "n", "url": "u"}]


def test_tracked_gitkeep_files_do_not_break_the_migration(env):
    """`git rm` of a folder's last tracked file removes the folder too."""
    checkout, repo, _ = env
    subprocess.run(["git", "add", "-A"], cwd=repo, check=True)
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "x"], cwd=repo, check=True)
    result = run(str(repo), "--store", str(checkout))
    assert result.exit_code == 0, result.output + repr(result.exception)
    assert "location: recorded" in result.output and not (repo / "openspec" / "specs").exists()


def test_a_new_entry_without_notes_shows_an_empty_cell_not_none(env):
    checkout, repo, _ = env
    (checkout / "README.md").write_text(f"# x\n\n{registry.BEGIN}\nold\n{registry.END}\n")
    assert run(str(repo)).exit_code == 0
    row = [line for line in (checkout / "README.md").read_text().splitlines() if "open-ui-py" in line][0]
    assert "None" not in row and row.endswith("| integrated |  |")
    assert "notes" not in registry.load(checkout)[0]
    assert CliRunner().invoke(main, ["registry", "--check", "--store", str(checkout)]).exit_code == 0
