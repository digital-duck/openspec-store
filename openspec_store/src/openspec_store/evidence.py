"""Which tests cover which spec scenarios: read both sides, compare them, and write the report. Nothing is run.

A scenario has an ID at the end of its heading (`#### Scenario: Name [capability.1]`) and cites its tests in `TEST` lines
(`- **TEST** `tests/test_x.py: test_name``, or `manual: verify.md check 3`). A test names the IDs it covers in a `Covers:` line
of its docstring. Test files are parsed, never imported.
"""

from __future__ import annotations

import ast
import re
import subprocess
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

import click

from .repo import write_atomically

REPORT = "evidence.md"
_ID = re.compile(r"\s*\[([A-Za-z0-9][A-Za-z0-9_./-]*\.\d+)\]\s*$")
_SECTION = re.compile(r"^##\s+(?:(ADDED|MODIFIED|REMOVED|RENAMED)\s+)?Requirements\s*$")
_REQUIREMENT = re.compile(r"^###\s+Requirement:\s*(.*?)\s*$")
_SCENARIO = re.compile(r"^####\s+Scenario:\s*(.*?)\s*$")
_TEST_LINE = re.compile(r"^\s*[-*]\s+\*\*TEST\*\*:?\s*(.*?)\s*$")
_COVERS = re.compile(r"^\s*Covers:\s*(.*?)\s*$", re.M)
_CHANGE = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]*")
_DATED = re.compile(r"\d{4}-\d{2}-\d{2}-(.+)")


@dataclass
class Scenario:
    capability: str
    requirement: str
    name: str
    id: str | None = None
    section: str | None = None  # ADDED, MODIFIED...; None in a main spec
    citations: list[str] = field(default_factory=list)

    @property
    def label(self) -> str:
        return f"{self.capability} / {self.name}"


@dataclass
class Row:
    scenario: Scenario
    result: str  # covered | manual | gap | gone
    notes: list[str]


def parse_spec(text: str, capability: str) -> list[Scenario]:
    found: list[Scenario] = []
    section, requirement, current, fenced = None, None, None, False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            fenced = not fenced
        if fenced:
            continue
        if line.startswith("## "):
            match = _SECTION.match(line)
            section, requirement, current = (match.group(1) if match else None), None, None
        elif match := _REQUIREMENT.match(line):
            requirement, current = match.group(1), None
        elif match := _SCENARIO.match(line):
            name, ident = match.group(1), None
            if tagged := _ID.search(name):
                name, ident = name[:tagged.start()], tagged.group(1)
            current = Scenario(capability, requirement or "", " ".join(name.split()), ident, section)
            found.append(current)
        elif line.startswith("#"):
            current = None
        elif current and (match := _TEST_LINE.match(line)):
            current.citations.append(match.group(1).strip().strip("`").strip())
    return found


def read_specs(folder: Path) -> list[Scenario]:
    """Every scenario of the `spec.md` files under `folder`; the capability is the path to the file's folder."""
    out: list[Scenario] = []
    for spec in sorted(folder.rglob("spec.md")):
        out += parse_spec(spec.read_text(encoding="utf-8"), spec.parent.relative_to(folder).as_posix())
    return out


def read_tests(code: Path) -> tuple[dict[str, set[str]], list[str]]:
    """({"tests/test_x.py: name": IDs named in its docstring}, files that could not be parsed). Only files whose real place
    is under the code folder's `tests/` are read."""
    base = code / "tests"
    tests: dict[str, set[str]] = {}
    unreadable: list[str] = []
    if not base.is_dir():
        return tests, unreadable
    real = base.resolve()
    for file in sorted(base.rglob("*.py")):
        if not file.resolve().is_relative_to(real):
            continue
        name = file.relative_to(code).as_posix()
        try:
            tree = ast.parse(file.read_bytes())
        except (OSError, SyntaxError, ValueError):
            unreadable.append(name)
            continue
        _functions(tree.body, f"{name}: ", tests)
    return tests, unreadable


def _functions(body: list, prefix: str, tests: dict[str, set[str]]) -> None:
    for node in body:
        if isinstance(node, ast.ClassDef):
            _functions(node.body, f"{prefix}{node.name}::", tests)
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            ids = {i for line in _COVERS.findall(ast.get_docstring(node) or "") for i in re.split(r"[,\s]+", line.rstrip(".")) if i}
            tests[prefix + node.name] = ids


def judge(scenario: Scenario, tests: dict[str, set[str]]) -> Row:
    """Compare the two sides of one scenario."""
    if not scenario.id:
        return Row(scenario, "gap", ["no ID"])
    notes, covered, manual, problem = [], 0, 0, False
    for cited in scenario.citations:
        if cited.lower().startswith("manual:"):
            manual += 1
            notes.append(cited)
        elif cited not in tests:
            problem = True
            notes.append(f"`{cited}`: not found")
        elif scenario.id not in tests[cited]:
            problem = True
            notes.append(f"`{cited}`: its docstring does not name {scenario.id}")
        else:
            covered += 1
            notes.append(f"`{cited}`")
    for test, ids in tests.items():
        if scenario.id in ids and test not in scenario.citations:
            problem = True
            notes.append(f"`{test}` names {scenario.id}, but the scenario has no TEST line for it")
    if problem:
        return Row(scenario, "gap", notes)
    if covered:
        return Row(scenario, "covered", notes)
    if manual:
        return Row(scenario, "manual", notes)
    return Row(scenario, "gap", ["no citation"])


# --- which scenarios a report is about

def open_changes(root: Path) -> list[Path]:
    folder = root / "openspec" / "changes"
    return sorted(p for p in folder.iterdir() if p.is_dir() and p.name != "archive") if folder.is_dir() else []


def find_change(root: Path, name: str) -> tuple[Path, bool]:
    """(the change's folder, whether it is archived). An archived change goes by its name or its dated folder name."""
    if _CHANGE.fullmatch(name):
        changes = root / "openspec" / "changes"
        if name != "archive" and (changes / name).is_dir():
            return changes / name, False
        archive = changes / "archive"
        if archive.is_dir():
            found = sorted(p for p in archive.iterdir() if p.is_dir() and
                           (p.name == name or ((m := _DATED.fullmatch(p.name)) and m.group(1) == name)))
            if found:
                return found[-1], True
    raise click.ClickException(f"no change {name!r} in {root}")


def of_open_change(delta: list[Scenario], main: list[Scenario]) -> list[Scenario]:
    """Those the change adds, and any that has an ID. A scenario that was there before without one is left alone."""
    before = {(s.capability, s.requirement, s.name) for s in main}
    return [s for s in delta if s.section in ("ADDED", "MODIFIED")
            and (s.id or s.section == "ADDED" or (s.capability, s.requirement, s.name) not in before)]


def of_archived_change(delta: list[Scenario], main: list[Scenario], tests: dict[str, set[str]]) -> list[Row]:
    """Each scenario of the delta specs as the main specs have it now."""
    rows = []
    for old in (s for s in delta if s.section in ("ADDED", "MODIFIED")):
        here = [s for s in main if s.capability == old.capability]
        now = (next((s for s in here if old.id and s.id == old.id), None)
               or next((s for s in here if (s.requirement, s.name) == (old.requirement, old.name)), None))
        rows.append(judge(now, tests) if now else Row(old, "gone", ["no longer in the main specs"]))
    return rows


def duplicates(scenarios: list[Scenario]) -> dict[str, list[str]]:
    """{ID: the scenarios that share it}. A delta repeating a main scenario is the same scenario."""
    by_id: dict[str, set[tuple[str, str]]] = {}
    for s in scenarios:
        if s.id:
            by_id.setdefault(s.id, set()).add((s.capability, s.name))
    return {i: sorted(f"{c} / {n}" for c, n in found) for i, found in by_id.items() if len(found) > 1}


# --- the report

def commit_of(code: Path) -> str:
    def git(*args: str) -> str:
        return subprocess.run(["git", "-C", str(code), *args], capture_output=True, text=True, timeout=30, check=True).stdout.strip()

    try:
        head = git("rev-parse", "--short", "HEAD")
        return f"{head}, with uncommitted changes" if git("status", "--porcelain", "--", ".") else head
    except (OSError, subprocess.SubprocessError):
        return "unknown (not a git checkout)"


def _cell(text: str) -> str:
    return text.replace("|", "\\|")


def render(title: str, repo: str, commit: str, rows: list[Row], shared: dict[str, list[str]],
           unknown: list[tuple[str, str]], unreadable: list[str]) -> str:
    count = {kind: sum(r.result == kind for r in rows) for kind in ("covered", "manual", "gap", "gone")}
    summary = f"{len(rows)} scenarios: {count['covered']} covered, {count['manual']} manual, {count['gap']} gaps"
    if count["gone"]:
        summary += f", {count['gone']} no longer in the specs"
    lines = [f"# Test evidence: {title}", "",
             f"Repo `{repo}`, {date.today().isoformat()}, code at commit {commit}.", "",
             "Links only: no test was run, and a citation does not prove that a test checks its scenario. Sample them.", "",
             summary + ".", ""]
    if rows:
        lines += ["| ID | Scenario | Result | Evidence and problems |", "|---|---|---|---|"]
        lines += [f"| {r.scenario.id or '-'} | {_cell(r.scenario.label)} | {r.result} | {_cell('; '.join(r.notes))} |" for r in rows]
    if shared:
        lines += ["", "## Duplicate IDs", ""] + [f"- {i}: {'; '.join(found)}" for i, found in sorted(shared.items())]
    if unknown:
        lines += ["", "## Unknown IDs", ""] + [f"- `{test}` names {i}, which no spec or open change has" for test, i in unknown]
    if unreadable:
        lines += ["", "## Test files that could not be read", ""] + [f"- `{name}`" for name in unreadable]
    return "\n".join(lines) + "\n"


def report(root: Path, code: Path, repo: str, change: str | None) -> tuple[str, Path | None]:
    """(the report, where it was written). With no change: all main specs, and nothing is written."""
    main = read_specs(root / "openspec" / "specs")
    deltas = [s for folder in open_changes(root) for s in read_specs(folder / "specs")]
    tests, unreadable = read_tests(code)
    target = None
    if change is None:
        rows = [judge(s, tests) for s in main if s.id]
        in_scope = None
    else:
        folder, archived = find_change(root, change)
        delta = read_specs(folder / "specs")
        rows = (of_archived_change(delta, main, tests) if archived
                else [judge(s, tests) for s in of_open_change(delta, main)])
        in_scope = {r.scenario.id for r in rows}
        target = folder / REPORT
    shared = {i: found for i, found in duplicates(main + deltas).items() if in_scope is None or i in in_scope}
    known = {s.id for s in main + deltas if s.id}
    unknown = sorted((test, i) for test, ids in tests.items() for i in ids - known)
    text = render(change or "all main specs", repo, commit_of(code), rows, shared, unknown, unreadable)
    if target:
        write_atomically(target, text)
    return text, target
