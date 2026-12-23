import pytest
from click.testing import CliRunner

from openspec_store import cli
from openspec_store.cli import main


@pytest.fixture
def run():
    runner = CliRunner()
    return lambda *args: runner.invoke(main, list(args))


@pytest.fixture
def skills(tmp_path):
    return tmp_path / "skills"


@pytest.fixture
def fake_store(tmp_path, monkeypatch):
    """A registered store checkout holding its own copy of the skill."""
    store = tmp_path / "store"
    (store / "skills" / "openspec-store").mkdir(parents=True)
    (store / "skills" / "openspec-store" / "SKILL.md").write_text(cli.skill_source().joinpath("SKILL.md").read_text())
    monkeypatch.setattr(cli, "registered_store", lambda: store)
    return store


@pytest.fixture
def no_store(monkeypatch):
    monkeypatch.setattr(cli, "registered_store", lambda: None)


def test_the_package_finds_the_skill():
    assert "name: openspec-store" in cli.skill_source().joinpath("SKILL.md").read_text()


def test_version(run):
    result = run("--version")
    assert result.exit_code == 0 and "openspec-store" in result.output


def test_without_a_store_the_skill_is_copied(run, skills, no_store):
    result = run("install-skill", "--skills-dir", str(skills))
    assert result.exit_code == 0, result.output
    installed = skills / "openspec-store"
    assert installed.is_dir() and not installed.is_symlink()
    assert (installed / "SKILL.md").read_text() == cli.skill_source().joinpath("SKILL.md").read_text()


def test_with_a_store_the_skill_is_linked_into_it(run, skills, fake_store):
    result = run("install-skill", "--skills-dir", str(skills))
    assert result.exit_code == 0, result.output
    installed = skills / "openspec-store"
    assert installed.is_symlink() and installed.resolve() == (fake_store / "skills" / "openspec-store").resolve()


@pytest.mark.parametrize("mode", ["auto", "link", "copy"])
def test_installing_twice_is_a_no_op(run, skills, fake_store, mode):
    assert run("install-skill", "--skills-dir", str(skills), "--mode", mode).exit_code == 0
    again = run("install-skill", "--skills-dir", str(skills), "--mode", mode)
    assert again.exit_code == 0 and "already installed" in again.output


def test_link_mode_needs_a_registered_store(run, skills, no_store):
    result = run("install-skill", "--skills-dir", str(skills), "--mode", "link")
    assert result.exit_code != 0 and "register" in result.output and not (skills / "openspec-store").exists()


def test_an_existing_different_skill_is_not_replaced_without_force(run, skills, no_store):
    (skills / "openspec-store").mkdir(parents=True)
    (skills / "openspec-store" / "SKILL.md").write_text("my own version")
    result = run("install-skill", "--skills-dir", str(skills))
    assert result.exit_code != 0 and "--force" in result.output
    assert (skills / "openspec-store" / "SKILL.md").read_text() == "my own version"


def test_force_replaces_a_directory_with_a_link(run, skills, fake_store):
    (skills / "openspec-store").mkdir(parents=True)
    (skills / "openspec-store" / "SKILL.md").write_text("old")
    assert run("install-skill", "--skills-dir", str(skills), "--force").exit_code == 0
    assert (skills / "openspec-store").is_symlink()


def test_force_replaces_a_broken_link(run, skills, no_store, tmp_path):
    skills.mkdir()
    (skills / "openspec-store").symlink_to(tmp_path / "gone", target_is_directory=True)
    assert run("install-skill", "--skills-dir", str(skills)).exit_code != 0
    assert run("install-skill", "--skills-dir", str(skills), "--force").exit_code == 0
    assert (skills / "openspec-store" / "SKILL.md").is_file()


def test_dry_run_changes_nothing(run, skills, fake_store):
    result = run("install-skill", "--skills-dir", str(skills), "--dry-run")
    assert result.exit_code == 0 and "would create" in result.output and not skills.exists()


def test_the_claude_config_dir_is_honoured(run, tmp_path, monkeypatch, no_store):
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path / "cfg"))
    assert run("install-skill").exit_code == 0
    assert (tmp_path / "cfg" / "skills" / "openspec-store" / "SKILL.md").is_file()


def test_status_ok_when_everything_is_in_place(run, skills, fake_store, monkeypatch):
    monkeypatch.setattr(cli, "openspec_version", lambda: "2.3.0")
    assert run("install-skill", "--skills-dir", str(skills)).exit_code == 0
    result = run("status", "--skills-dir", str(skills))
    assert result.exit_code == 0 and "linked, current" in result.output and "2.3.0" in result.output


@pytest.mark.parametrize("missing", ["openspec", "store", "skill"])
def test_status_fails_when_something_is_missing(run, skills, fake_store, monkeypatch, missing):
    monkeypatch.setattr(cli, "openspec_version", lambda: None if missing == "openspec" else "2.3.0")
    if missing == "store":
        monkeypatch.setattr(cli, "registered_store", lambda: None)
    if missing != "skill":
        assert run("install-skill", "--skills-dir", str(skills), "--mode", "copy").exit_code == 0
    result = run("status", "--skills-dir", str(skills))
    assert result.exit_code == 1


def test_status_flags_an_outdated_copy(run, skills, fake_store, monkeypatch):
    monkeypatch.setattr(cli, "openspec_version", lambda: "2.3.0")
    (skills / "openspec-store").mkdir(parents=True)
    (skills / "openspec-store" / "SKILL.md").write_text("stale")
    result = run("status", "--skills-dir", str(skills))
    assert result.exit_code == 1 and "outdated" in result.output


def test_ui_without_extras_says_how_to_install(run, monkeypatch, tmp_path):
    monkeypatch.setattr(cli, "missing_ui_modules", lambda: ["streamlit"])
    result = run("ui", "--store", str(tmp_path))
    assert result.exit_code != 0
    assert "pip install 'openspec-store[ui]'" in result.output and "Traceback" not in result.output


def test_ui_needs_a_store(run, monkeypatch, no_store):
    monkeypatch.setattr(cli, "missing_ui_modules", lambda: [])
    result = run("ui")
    assert result.exit_code != 0 and "no openspec-store checkout" in result.output


def test_ui_launches_streamlit_on_the_store(run, monkeypatch, tmp_path):
    seen = {}
    monkeypatch.setattr(cli, "missing_ui_modules", lambda: [])
    monkeypatch.setattr(cli.subprocess, "call", lambda cmd: seen.setdefault("cmd", cmd) and 0)
    result = run("ui", "--store", str(tmp_path), "--port", "9000")
    assert result.exit_code == 0
    assert "streamlit" in seen["cmd"] and "9000" in seen["cmd"] and str(tmp_path) in seen["cmd"]
