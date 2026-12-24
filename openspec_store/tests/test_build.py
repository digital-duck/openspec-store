import os
import time

import pytest

from openspec_store import build

MINI = __import__("pathlib").Path(__file__).parent / "fixtures" / "mini_store"


def copy_store(tmp_path):
    import shutil
    dest = tmp_path / "store"
    shutil.copytree(MINI, dest)
    return dest


def fake(ok=True):
    calls = []

    def builder(sources, out):
        calls.append(list(sources))
        if not ok:
            raise RuntimeError("boom: bad yaml")
        (out / "graph.json").write_text("{}")
    builder.calls = calls
    return builder


def test_builds_when_missing_then_reuses(tmp_path):
    store, cache, b = copy_store(tmp_path), tmp_path / "c", fake()
    first = build.ensure_graph(store, cache=cache, builder=b)
    assert first.rebuilt and first.path.is_file() and not first.error
    again = build.ensure_graph(store, cache=cache, builder=b)
    assert not again.rebuilt and len(b.calls) == 1


def test_rebuilds_when_a_store_file_is_newer(tmp_path):
    store, cache, b = copy_store(tmp_path), tmp_path / "c", fake()
    info = build.ensure_graph(store, cache=cache, builder=b)
    spec = next(store.rglob("greeting/spec.md"))
    os.utime(spec, (time.time() + 60, time.time() + 60))
    assert build.is_stale(store, info.path)
    assert build.ensure_graph(store, cache=cache, builder=b).rebuilt and len(b.calls) == 2


def test_failed_build_keeps_the_last_good_graph(tmp_path):
    store, cache = copy_store(tmp_path), tmp_path / "c"
    good = build.ensure_graph(store, cache=cache, builder=fake())
    bad = build.ensure_graph(store, cache=cache, force=True, builder=fake(ok=False))
    assert "boom" in bad.error and bad.path == good.path and bad.path.read_text() == "{}"


def test_failed_first_build_has_no_graph(tmp_path):
    info = build.ensure_graph(copy_store(tmp_path), cache=tmp_path / "c", builder=fake(ok=False))
    assert info.path is None and "boom" in info.error


def test_code_repos_are_extra_sources_and_own_a_cache(tmp_path):
    store, code, b = copy_store(tmp_path), tmp_path / "code", fake()
    code.mkdir()
    build.ensure_graph(store, [code], cache=tmp_path / "c", builder=b)
    assert b.calls[0] == [store, code]
    assert build.graph_path(store, [code], tmp_path / "c") != build.graph_path(store, (), tmp_path / "c")


def test_real_workgraph_build_of_the_mini_store(tmp_path):
    pytest.importorskip("workgraph")
    info = build.ensure_graph(copy_store(tmp_path), cache=tmp_path / "c")
    assert not info.error, info.error
    from workgraph import query
    kinds = {d.get("kind") for _, d in query.load_graph(info.path).nodes(data=True)}
    assert {"capability", "requirement", "scenario", "change", "delta"} <= kinds


def per_repo_store(tmp_path):
    """A checkout with one store per repo: `<repo>/openspec/...`, plus its own `openspec/` for tooling changes."""
    import shutil
    root = tmp_path / "gs"
    for repo, cap in (("alpha", "greeting"), ("beta", "clock")):
        shutil.copytree(MINI / "openspec" / "specs" / repo / cap, root / repo / "openspec" / "specs" / cap)
        (root / repo / ".openspec-store").mkdir()
        (root / repo / ".openspec-store" / "store.yaml").write_text(f"version: 1\nid: {repo}\n")
    (root / "openspec" / "changes" / "openspec-store__x").mkdir(parents=True)
    (root / "openspec" / "changes" / "openspec-store__x" / "proposal.md").write_text("## Why\nx\n")
    return root


def test_each_repo_store_is_one_source(tmp_path):
    root, b = per_repo_store(tmp_path), fake()
    build.ensure_graph(root, cache=tmp_path / "c", builder=b)
    assert b.calls[0] == [root / "alpha", root / "beta"]
    assert list(build.project_roots(root)) == ["alpha", "beta"]


def test_a_file_in_a_repo_store_makes_the_graph_stale(tmp_path):
    root, b = per_repo_store(tmp_path), fake()
    info = build.ensure_graph(root, cache=tmp_path / "c", builder=b)
    spec = next(root.rglob("clock/spec.md"))
    os.utime(spec, (time.time() + 60, time.time() + 60))
    assert build.is_stale(root, info.path)


def test_real_workgraph_build_of_per_repo_stores(tmp_path):
    pytest.importorskip("workgraph")
    info = build.ensure_graph(per_repo_store(tmp_path), cache=tmp_path / "c")
    assert not info.error, info.error
    from workgraph import query
    caps = {d["doc_id"]: d.get("repo") for _, d in query.load_graph(info.path).nodes(data=True) if d.get("kind") == "capability"}
    assert caps == {"alpha/greeting": "alpha", "beta/clock": "beta"}


@pytest.mark.parametrize("change", ["removed", "added"])
def test_a_removed_or_added_store_makes_the_graph_stale(tmp_path, change):
    root, b = per_repo_store(tmp_path), fake()
    info = build.ensure_graph(root, cache=tmp_path / "c", builder=b)
    assert not build.is_stale(root, info.path)
    if change == "removed":
        (root / "ARCHIVE").mkdir()
        (root / "beta").rename(root / "ARCHIVE" / "2026-01-01-beta")    # no file gets newer
    else:
        (root / "gamma" / "openspec").mkdir(parents=True)
    assert build.is_stale(root, info.path)
    assert build.ensure_graph(root, cache=tmp_path / "c", builder=b).rebuilt
    assert b.calls[-1] == [root / n for n in (["alpha"] if change == "removed" else ["alpha", "beta", "gamma"])]
    assert not build.is_stale(root, info.path)
