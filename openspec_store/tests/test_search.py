"""Search core: fuzzy, fusion and filters. Pure functions; builds small graphs by hand, no streamlit or workgraph build."""
import networkx as nx
import pytest

pytest.importorskip("workgraph")
from workgraph.query import Doc, build_docs  # noqa: E402

from openspec_store import search  # noqa: E402


def doc(i, label, kind="requirement", summary=""):
    return Doc(i, label, kind, "repo", "store", ["spec"], "openspec/specs/x/spec.md", summary)


def graph():
    M = nx.MultiDiGraph()
    rows = [
        ("cap-gap", "gap-analysis", "capability", dict(repo="work-graph", doc_id="work-graph/gap-analysis"), "Finds gaps in the graph."),
        ("req-gap", "Gaps are reported", "requirement", dict(repo="work-graph", capability="work-graph/gap-analysis"), "The tool SHALL report every gap."),
        ("sc-yaml", "Malformed YAML", "scenario", dict(repo="zinet", capability="zinet/graph-loading"), "WHEN the file is not parseable THEN an error names it."),
        ("delta-1", "Gaps are reported", "delta", dict(repo="work-graph", capability="work-graph/gap-analysis", change="work-graph__x", archived="False"), "The tool SHALL report gaps."),
        ("delta-2", "Old gaps rule", "delta", dict(repo="work-graph", capability="work-graph/gap-analysis", change="2026-01-01-work-graph__y", archived="True"), "gaps"),
        ("task-1", "1.1 write gaps", "task", dict(repo="work-graph", change="work-graph__x", archived="False"), "1.1 write gaps"),
        ("chg-1", "work-graph__x", "change", dict(repo="work-graph", archived="False"), "Why."),
    ]
    for i, label, kind, attrs, summary in rows:
        M.add_node(i, label=label, kind=kind, domain="repo", project="store", stages=["spec"], source_file="s.md", summary=summary, **attrs)
    return M


# --- fuzzy

def test_fuzzy_finds_a_typo():
    docs = [doc("a", "Capability gaps"), doc("b", "Unrelated clock")]
    hits = search.fuzzy_search(docs, "capabilty gaps")
    assert [d.id for _, d in hits][0] == "a"
    assert "b" not in [d.id for _, d in hits]


def test_fuzzy_ignores_short_words():
    docs = [doc("a", "the cat sat")]
    assert search.fuzzy_search(docs, "cot") == []


def test_fuzzy_threshold_rejects_distant_words():
    docs = [doc("a", "Greeting uses the name")]
    assert search.fuzzy_search(docs, "grapefruit") == []


def test_fuzzy_exact_beats_typo():
    docs = [doc("typo", "capabilty"), doc("exact", "capability")]
    assert [d.id for _, d in search.fuzzy_search(docs, "capability")][0] == "exact"


# --- fusion

def test_fuse_agreement_outranks_a_single_ranker():
    fused = search.fuse({"keyword": ["a", "b", "c"], "fuzzy": ["b", "a"], "semantic": ["c", "b"]})
    assert [i for i, _, _ in fused][0] == "b"
    assert dict(fused[0][2])["keyword"] == 2 or fused[0][2]["keyword"] == 2


def test_fuse_records_per_ranker_ranks():
    fused = dict((i, r) for i, _, r in search.fuse({"keyword": ["a"], "fuzzy": ["b", "a"]}))
    assert fused["a"] == {"keyword": 1, "fuzzy": 2} and fused["b"] == {"fuzzy": 1}


def test_search_switched_off_ranker_contributes_nothing():
    docs = [doc("a", "gap report"), doc("b", "unrelated")]
    res = search.search(docs, "gap", rankers=("keyword",))
    assert res.hits and all(set(h.ranks) == {"keyword"} for h in res.hits)


def test_search_semantic_falls_back_and_says_so(monkeypatch):
    docs = [doc("a", "Malformed YAML", summary="file is not parseable"), doc("b", "Clock")]
    res = search.search(docs, "yaml broken", rankers=("semantic",), backend="tfidf")
    assert res.hits[0].doc.id == "a"
    assert "TF-IDF" in res.note


# --- filters

def ids(hits):
    return {h.doc.id for h in hits}


def all_hits(M):
    return [search.Hit(d, 1.0, {}) for d in build_docs(M)]


def test_default_shows_only_durable_kinds():
    M = graph()
    assert ids(search.filter_hits(all_hits(M), M)) == {"cap-gap", "req-gap", "sc-yaml"}


def test_history_adds_changes_deltas_tasks():
    M = graph()
    got = ids(search.filter_hits(all_hits(M), M, history=True))
    assert {"delta-1", "delta-2", "task-1", "chg-1"} <= got


def test_filter_by_repo():
    M = graph()
    assert ids(search.filter_hits(all_hits(M), M, repo="zinet")) == {"sc-yaml"}


def test_filter_by_capability():
    M = graph()
    got = ids(search.filter_hits(all_hits(M), M, capability="work-graph/gap-analysis"))
    assert got == {"cap-gap", "req-gap"}


def test_filter_by_status_with_history():
    M = graph()
    assert ids(search.filter_hits(all_hits(M), M, history=True, status="active")) == {"delta-1", "task-1", "chg-1"}
    assert ids(search.filter_hits(all_hits(M), M, history=True, status="archived")) == {"delta-2"}
    assert ids(search.filter_hits(all_hits(M), M, history=True, status="durable")) == {"cap-gap", "req-gap", "sc-yaml"}


def test_status_of():
    M = graph()
    assert [search.status_of(M.nodes[n]) for n in ("req-gap", "delta-1", "delta-2")] == ["durable", "active", "archived"]


def test_choices_lists_repos_and_capabilities():
    M = graph()
    assert search.choices(M)["repo"] == ["work-graph", "zinet"]
    assert search.choices(M)["capability"] == ["work-graph/gap-analysis", "zinet/graph-loading"]


def test_links_mark_inferred_and_skip_structure():
    M = graph()
    M.add_node("test-1", label="tests/test_gaps.py", kind="file", domain="repo", project="store", stages=["test"])
    M.add_node("stage-1", label="Spec", kind="stage", domain="process")
    M.add_edge("test-1", "sc-yaml", relation="verifies", confidence="INFERRED", title="malformed yaml")
    M.add_edge("sc-yaml", "stage-1", relation="in_stage", confidence="EXTRACTED")
    M.add_edge("delta-1", "req-gap", relation="modifies", confidence="EXTRACTED")
    got = search.links(M, "sc-yaml")
    assert [(l["relation"], l["kind"], l["inferred"]) for l in got] == [("verifies", "file", True)]
    assert got[0]["direction"] == "in" and got[0]["title"] == "malformed yaml"
    assert search.links(M, "req-gap")[0]["id"] == "delta-1"
