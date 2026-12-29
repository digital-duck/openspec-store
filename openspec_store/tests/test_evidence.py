"""`openspec-store evidence`: the links between spec scenarios and tests. The store lookup is stubbed; no `openspec` runs."""
import subprocess
from pathlib import Path

import pytest
from click.testing import CliRunner

from openspec_store import cli, locations
from openspec_store.cli import main


def write(path: Path, text: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)
    return path


def spec(*scenarios: str, section: str = "", requirement: str = "R") -> str:
    head = f"## {section} Requirements" if section else "## Requirements"
    return f"# c\n\n{head}\n\n### Requirement: {requirement}\nThe system SHALL.\n\n" + "\n".join(scenarios)


def scenario(name: str, *cites: str) -> str:
    return f"#### Scenario: {name}\n- **WHEN** a\n- **THEN** b\n" + "".join(f"- **TEST** {c}\n" for c in cites)


def test_fn(name: str, covers: str | None = None) -> str:
    doc = f'    """Covers: {covers}"""\n' if covers else ""
    return f"def {name}():\n{doc}    pass\n\n\n"


test_fn.__test__ = False  # a helper, not a test


class World:
    def __init__(self, tmp_path):
        self.checkout = tmp_path / "checkout"
        self.root = self.checkout / "demo"
        self.code = tmp_path / "code"
        (self.root / "openspec" / "changes").mkdir(parents=True)
        (self.code / "tests").mkdir(parents=True)
        locations.record(self.checkout, "demo", self.code)

    def main_spec(self, text):
        return write(self.root / "openspec" / "specs" / "c" / "spec.md", text)

    def delta(self, text, change="add-x"):
        return write(self.root / "openspec" / "changes" / change / "specs" / "c" / "spec.md", text)

    def tests(self, text, name="test_a.py"):
        return write(self.code / "tests" / name, text)

    def run(self, *args, repo="demo"):
        return CliRunner().invoke(main, ["evidence", "--repo", repo, *args])

    def report(self, change="add-x") -> str:
        done = self.run("--change", change)
        assert done.exit_code == 0, done.output
        return done.output

    def row(self, text, ident_or_name) -> str:
        return next(line for line in text.splitlines() if line.startswith("|") and ident_or_name in line)


@pytest.fixture
def world(tmp_path, monkeypatch):
    w = World(tmp_path)
    monkeypatch.setattr(cli, "registered_stores", lambda: {"demo": w.root})
    return w


def test_a_new_scenario_without_an_id_is_a_gap(world):
    """Covers: test-evidence.1"""
    world.delta(spec(scenario("Fresh"), section="ADDED"))
    assert "| - | c / Fresh | gap | no ID |" in world.report()


def test_an_older_scenario_without_an_id_is_left_alone(world):
    """Covers: test-evidence.2"""
    world.main_spec(spec(scenario("Old")))
    world.delta(spec(scenario("Old"), scenario("Newer [c.1]"), scenario("Unnamed"), section="MODIFIED"))
    text = world.report()
    assert "c / Old" not in text and "c / Newer" in text and "| - | c / Unnamed | gap | no ID |" in text


def test_an_id_given_twice_names_both(world):
    """Covers: test-evidence.3"""
    world.main_spec(spec(scenario("One [c.1]")))
    world.delta(spec(scenario("Two [c.1]"), section="ADDED"))
    assert "- c.1: c / One; c / Two" in world.report()


def test_both_sides_agreeing_is_covered(world):
    """Covers: test-evidence.4"""
    world.delta(spec(scenario("A [c.1]", "`tests/test_a.py: test_one`"), scenario("B [c.2]", "`tests/test_a.py: T::test_two`"),
                     section="ADDED"))
    world.tests(test_fn("test_one", "c.1") + 'class T:\n    def test_two(self):\n        """Does.\n\n        Covers: c.2\n        """\n')
    text = world.report()
    assert "| c.1 | c / A | covered | `tests/test_a.py: test_one` |" in text
    assert "| covered | `tests/test_a.py: T::test_two` |" in world.row(text, "c.2")
    assert "2 scenarios: 2 covered, 0 manual, 0 gaps." in text


def test_a_scenario_nothing_cites_is_a_gap(world):
    """Covers: test-evidence.5"""
    world.delta(spec(scenario("A [c.1]"), section="ADDED"))
    assert "| c.1 | c / A | gap | no citation |" in world.report()


def test_one_side_only_names_what_is_missing(world):
    """Covers: test-evidence.6"""
    world.delta(spec(scenario("A [c.1]", "`tests/test_a.py: test_silent`"), scenario("B [c.2]"), section="ADDED"))
    world.tests(test_fn("test_silent") + test_fn("test_lonely", "c.2"))
    text = world.report()
    assert "gap" in world.row(text, "c.1") and "its docstring does not name c.1" in text
    assert "`tests/test_a.py: test_lonely` names c.2, but the scenario has no TEST line for it" in world.row(text, "c.2")


def test_a_cited_test_that_is_gone_is_not_found(world):
    """Covers: test-evidence.7"""
    world.delta(spec(scenario("A [c.1]", "`tests/test_a.py: test_gone`"), section="ADDED"))
    assert "`tests/test_a.py: test_gone`: not found" in world.row(world.report(), "c.1")


def test_a_check_by_a_person_is_manual(world):
    """Covers: test-evidence.8"""
    world.delta(spec(scenario("A [c.1]", "manual: verify.md check 3"), section="ADDED"))
    text = world.report()
    assert "| manual | manual: verify.md check 3 |" in world.row(text, "c.1") and "0 covered, 1 manual, 0 gaps" in text


def test_a_file_outside_the_tests_is_not_read(world):
    """Covers: test-evidence.9"""
    write(world.code / "other" / "test_x.py", test_fn("test_one", "c.1"))
    (world.code / "tests" / "link.py").symlink_to(world.code / "other" / "test_x.py")
    world.delta(spec(scenario("A [c.1]", "`other/test_x.py: test_one`", "`tests/link.py: test_one`",
                              "`tests/../other/test_x.py: test_one`"), section="ADDED"))
    row = world.row(world.report(), "c.1")
    assert row.count("not found") == 3 and "gap" in row


def test_an_id_no_spec_has_is_listed(world):
    """Covers: test-evidence.10"""
    world.delta(spec(scenario("A [c.1]"), section="ADDED"))
    world.delta(spec(scenario("Elsewhere [c.7]"), section="ADDED"), change="add-y")
    world.tests(test_fn("test_one", "c.7, c.99"))
    text = world.report()
    assert "names c.99, which no spec or open change has" in text and "names c.7" not in text


def test_a_change_with_gaps_is_written_and_succeeds(world):
    """Covers: test-evidence.11"""
    world.delta(spec(scenario("A [c.1]"), section="ADDED"))
    done = world.run("--change", "add-x")
    saved = world.root / "openspec" / "changes" / "add-x" / "evidence.md"
    assert done.exit_code == 0 and "c / A | gap" in saved.read_text() and f"wrote {saved}" in done.output


def test_all_main_specs_find_a_renamed_test_and_write_nothing(world):
    """Covers: test-evidence.12"""
    world.main_spec(spec(scenario("A [c.1]", "`tests/test_a.py: test_one`"), scenario("No ID")))
    world.tests(test_fn("test_renamed", "c.1"))
    done = world.run("--all")
    assert done.exit_code == 0 and "`tests/test_a.py: test_one`: not found" in done.output
    assert "No ID" not in done.output and not list(world.root.rglob("evidence.md"))


@pytest.mark.parametrize("args, repo, said", [
    (("--change", "nope"), "demo", "no change 'nope'"), (("--change", "../x"), "demo", "no change"),
    (("--all",), "unknown", "neither a registered store id nor a directory"), ((), "demo", "either --change")])
def test_what_cannot_be_run_says_why(world, args, repo, said):
    """Covers: test-evidence.13"""
    done = world.run(*args, repo=repo)
    assert done.exit_code != 0 and said in done.output


def test_an_archived_scenario_linked_later_is_covered(world):
    """Covers: test-evidence.14"""
    old = world.delta(spec(scenario("A"), section="ADDED"), change="archive/2026-01-02-add-x")
    world.main_spec(spec(scenario("A [c.1]", "`tests/test_a.py: test_one`")))
    world.tests(test_fn("test_one", "c.1"))
    before = old.read_text()
    text = world.report()
    assert "| c.1 | c / A | covered |" in text and old.read_text() == before
    assert (old.parents[2] / "evidence.md").is_file()


def test_an_archived_scenario_never_linked_has_no_id(world):
    """Covers: test-evidence.15"""
    world.delta(spec(scenario("A"), section="ADDED"), change="archive/2026-01-02-add-x")
    world.main_spec(spec(scenario("A")))
    assert "| - | c / A | gap | no ID |" in world.report()


def test_an_archived_scenario_since_removed_is_said_to_be_gone(world):
    """Covers: test-evidence.16"""
    world.delta(spec(scenario("A"), section="ADDED"), change="archive/2026-01-02-add-x")
    world.main_spec(spec(scenario("Something else")))
    text = world.report("2026-01-02-add-x")
    assert "| gone | no longer in the main specs |" in world.row(text, "c / A") and "1 no longer in the specs" in text


def test_a_path_is_the_code_folder_itself(world, tmp_path, monkeypatch):
    tree = tmp_path / "worktree"
    write(tree / "tests" / "test_a.py", test_fn("test_one", "c.1"))
    monkeypatch.setattr(cli.repos, "openspec_list", lambda path: {"root": {"path": str(world.root)}})
    world.delta(spec(scenario("A [c.1]", "`tests/test_a.py: test_one`"), section="ADDED"))
    done = world.run("--change", "add-x", repo=str(tree))
    assert done.exit_code == 0 and "c / A | covered" in done.output


def test_the_report_names_the_commit(world):
    subprocess.run(["git", "init", "-q", str(world.code)], check=True)
    subprocess.run(["git", "-C", str(world.code), "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "x",
                    "--allow-empty"], check=True)
    head = subprocess.run(["git", "-C", str(world.code), "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
    world.delta(spec(scenario("A [c.1]"), section="ADDED"))
    assert f"code at commit {head}" in world.report()
