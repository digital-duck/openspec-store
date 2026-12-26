"""The deprecated `graph-store` command."""
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest
from click.testing import CliRunner

from openspec_store import cli

SRC = str(Path(__file__).resolve().parents[1] / "src")
NOTICE = "graph-store is deprecated; use openspec-store instead.\n"


@pytest.fixture
def alias(monkeypatch, capsys):
    """Run the `graph-store` entry point in process: (exit code, stdout, stderr)."""
    def run(*args):
        monkeypatch.setattr(sys, "argv", ["graph-store", *args])
        with pytest.raises(SystemExit) as stop:
            cli.graph_store_main()
        out, err = capsys.readouterr()
        return stop.value.code, out, err
    return run


@pytest.mark.parametrize("args", [["--version"], ["locations", "--json"], ["register", "--remove"], ["no-such-command"]])
def test_the_alias_matches_openspec_store(alias, monkeypatch, tmp_path, args):
    monkeypatch.setattr(cli, "registered_stores", lambda strict=False: {"openspec-store": tmp_path / "openspec_store"})
    real = CliRunner().invoke(cli.main, args, prog_name="openspec-store")
    code, out, err = alias(*args)
    assert (code, out) == (real.exit_code, real.stdout)
    assert err == NOTICE + real.stderr


def test_help_names_the_new_command(alias):
    code, out, err = alias("--help")
    assert code == 0 and out.startswith("Usage: openspec-store") and err == NOTICE


def run_as_a_caller(tmp_path, *args):
    """The alias as a subprocess, the way openspec-ui calls it. No `openspec` on PATH, so no real stores are read."""
    env = {**os.environ, "PATH": str(tmp_path), "PYTHONPATH": SRC}
    code = "from openspec_store.cli import graph_store_main; graph_store_main()"
    return subprocess.run([sys.executable, "-c", code, *args], capture_output=True, text=True, env=env, timeout=60)


def test_a_caller_can_parse_the_json(tmp_path):
    done = run_as_a_caller(tmp_path, "locations", "--json", "--store", str(tmp_path))
    assert done.returncode == 0, done.stderr
    assert json.loads(done.stdout) == {"stores": []}


def test_a_caller_reads_the_version_from_stdout(tmp_path):
    done = run_as_a_caller(tmp_path, "--version")
    assert done.returncode == 0, done.stderr
    assert done.stdout.startswith("openspec-store, version ") and len(done.stdout.splitlines()) == 1
    assert NOTICE in done.stderr
