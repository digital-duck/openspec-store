"""`visibility.lookup`: public, not public, or unknown, from a fake `gh` on PATH."""

import os
import stat

import pytest

from openspec_store.visibility import NOT_PUBLIC, PUBLIC, UNKNOWN, Lookups, lookup


@pytest.fixture
def gh(tmp_path, monkeypatch):
    """Install a fake `gh` that prints `body`, exits `code`, and logs each call; returns a function to set them."""
    bindir = tmp_path / "bin"
    bindir.mkdir()
    log = tmp_path / "gh.log"
    monkeypatch.setenv("PATH", str(bindir) + os.pathsep + "/usr/bin" + os.pathsep + "/bin")

    def install(body='{"visibility":"PUBLIC"}', code=0, err=""):
        script = bindir / "gh"
        script.write_text(f"#!/bin/sh\necho \"$@\" >> '{log}'\nprintf '%s' '{body}'\nprintf '%s' '{err}' >&2\nexit {code}\n")
        script.chmod(script.stat().st_mode | stat.S_IEXEC)
        return log

    return install


def calls(log):
    return log.read_text().splitlines() if log.exists() else []


def test_public(gh):
    log = gh('{"visibility":"PUBLIC"}')
    got = lookup("https://github.com/o/r")
    assert got.status == PUBLIC and got.public
    assert calls(log) == ["repo view https://github.com/o/r --json visibility"]


@pytest.mark.parametrize("value", ["PRIVATE", "INTERNAL", "private"])
def test_private_and_internal_are_not_public(gh, value):
    gh('{"visibility":"%s"}' % value)
    got = lookup("https://github.com/o/r")
    assert got.status == NOT_PUBLIC and not got.public and value.lower() in got.reason


def test_no_url_is_unknown_and_does_not_call_gh(gh):
    log = gh()
    for empty in (None, ""):
        got = lookup(empty)
        assert got.status == UNKNOWN and "no url" in got.reason
    assert calls(log) == []


def test_lookup_failure_is_unknown_with_the_reason(gh):
    gh(body="", code=1, err="HTTP 404: Not Found (https://api.github.com/repos/o/r)")
    got = lookup("https://github.com/o/r")
    assert got.status == UNKNOWN and not got.public and "404" in got.reason


def test_unreadable_answer_is_unknown(gh):
    gh(body="not json")
    assert lookup("https://github.com/o/r").status == UNKNOWN
    gh(body='{"other":1}')
    assert lookup("https://github.com/o/r").status == UNKNOWN


def test_no_gh_is_unknown(tmp_path, monkeypatch):
    monkeypatch.setenv("PATH", str(tmp_path))                # an empty folder
    got = lookup("https://github.com/o/r")
    assert got.status == UNKNOWN and "not installed" in got.reason


def test_a_run_looks_each_repo_up_once(gh):
    log = gh()
    ask = Lookups()
    forms = ["https://github.com/o/r", "git@github.com:o/r.git", "https://github.com/O/r/"]
    assert [ask(u).status for u in forms] == [PUBLIC] * 3
    assert len(calls(log)) == 1
    assert ask("https://github.com/o/other").status == PUBLIC
    assert len(calls(log)) == 2


def test_missing_urls_are_unknown_every_time(gh):
    ask = Lookups()
    assert ask(None).status == UNKNOWN and ask("").status == UNKNOWN


def test_prefetch_looks_each_repo_up_once_and_later_calls_read_the_cache(gh):
    log = gh()
    ask = Lookups()
    ask.prefetch(["https://github.com/o/a", "git@github.com:o/a.git", "https://github.com/o/b", None, ""])
    assert len(calls(log)) == 2
    assert ask("https://github.com/o/a").public and ask("https://github.com/o/b").public
    assert len(calls(log)) == 2
