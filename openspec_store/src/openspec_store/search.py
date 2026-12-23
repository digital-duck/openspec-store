"""Search over the store's knowledge graph: typo-tolerant fuzzy ranking, rank fusion, and the page's filters.

Keyword and semantic ranking come from `workgraph.query`; this module adds what the store page needs on top and has no
streamlit import, so it is tested on its own.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from difflib import SequenceMatcher

DURABLE_KINDS = ("capability", "requirement", "scenario")
HISTORY_KINDS = ("change", "delta", "task", "design")
RANKERS = ("keyword", "fuzzy", "semantic")
STATUSES = ("durable", "active", "archived")

FUZZY_MIN_RATIO = 0.8
FUZZY_MIN_LETTERS = 4
RRF_K = 60


@dataclass
class Hit:
    doc: object
    score: float
    ranks: dict[str, int] = field(default_factory=dict)  # ranker name -> 1-based rank


@dataclass
class SearchResult:
    hits: list[Hit]
    note: str = ""  # what produced the semantic ranking, when it ran


def _tokens(text: str) -> list[str]:
    from workgraph.query import tokens
    return tokens(text)


def fuzzy_search(docs, query: str, limit: int = 200) -> list[tuple[float, object]]:
    """Rank documents by words that nearly match the query's words (typos). Query words under 4 letters are skipped."""
    words = [w for w in dict.fromkeys(_tokens(query)) if len(w) >= FUZZY_MIN_LETTERS]
    if not words:
        return []
    doc_tokens = [set(_tokens(" ".join((d.label, d.id, d.summary)))) for d in docs]
    vocab = set().union(*doc_tokens) if doc_tokens else set()
    near: dict[str, dict[str, float]] = {}
    for w in words:
        found = {}
        for v in vocab:
            if v == w:
                found[v] = 1.0
            elif len(v) >= FUZZY_MIN_LETTERS and abs(len(v) - len(w)) <= 2:
                m = SequenceMatcher(None, w, v)
                if m.real_quick_ratio() >= FUZZY_MIN_RATIO and m.quick_ratio() >= FUZZY_MIN_RATIO:
                    r = m.ratio()
                    if r >= FUZZY_MIN_RATIO:
                        found[v] = r
        near[w] = found
    out = []
    for d, toks in zip(docs, doc_tokens):
        score = sum(max((r for v, r in near[w].items() if v in toks), default=0.0) for w in words)
        if score > 0:
            out.append((score, d))
    return sorted(out, key=lambda x: (-x[0], x[1].label))[:limit]


def fuse(rankings: dict[str, list[str]], k: int = RRF_K) -> list[tuple[str, float, dict[str, int]]]:
    """Reciprocal-rank fusion: each ranker gives 1/(k+rank) to every id it ranked. Scores of different rankers are not
    comparable, ranks are. Returns (id, score, {ranker: rank}) best first."""
    score: dict[str, float] = {}
    ranks: dict[str, dict[str, int]] = {}
    for name, ids in rankings.items():
        for rank, i in enumerate(ids, 1):
            score[i] = score.get(i, 0.0) + 1.0 / (k + rank)
            ranks.setdefault(i, {})[name] = rank
    return [(i, score[i], ranks[i]) for i in sorted(score, key=lambda i: -score[i])]


def search(docs, query: str, rankers=RANKERS, *, backend: str = "auto") -> SearchResult:
    """Run the chosen rankers over every document and fuse them."""
    from workgraph import query as q
    by_id = {d.id: d for d in docs}
    rankings: dict[str, list[str]] = {}
    note = ""
    if not query.strip():
        return SearchResult([])
    if "keyword" in rankers:
        rankings["keyword"] = [d.id for _, d in q.keyword_search(docs, query, limit=len(docs))]
    if "fuzzy" in rankers:
        rankings["fuzzy"] = [d.id for _, d in fuzzy_search(docs, query, limit=len(docs))]
    if "semantic" in rankers:
        res, _used, note = q.semantic_search(docs, query, limit=len(docs), backend=backend)
        rankings["semantic"] = [d.id for _, d in res]
    return SearchResult([Hit(by_id[i], s, r) for i, s, r in fuse(rankings)], note)


def _true(v) -> bool:
    return str(v).strip().lower() == "true"


def status_of(attrs: dict) -> str:
    """durable (a spec as it stands now), active (part of an open change) or archived (part of a finished change)."""
    if attrs.get("kind") in DURABLE_KINDS:
        return "durable"
    return "archived" if _true(attrs.get("archived")) else "active"


def _capability_of(attrs: dict) -> str:
    if attrs.get("kind") == "capability":
        return str(attrs.get("doc_id") or "")
    return str(attrs.get("capability") or "")


def filter_hits(hits, M, *, history: bool = False, repo: str | None = None, capability: str | None = None,
                status: str | None = None) -> list[Hit]:
    """Keep durable kinds (plus history kinds when `history`), then apply repo, capability and status."""
    kinds = DURABLE_KINDS + (HISTORY_KINDS if history else ())
    out = []
    for h in hits:
        a = M.nodes[h.doc.id]
        if a.get("kind") not in kinds:
            continue
        if repo and a.get("repo") != repo:
            continue
        if capability and _capability_of(a) != capability:
            continue
        if status and status_of(a) != status:
            continue
        out.append(h)
    return out


def choices(M) -> dict[str, list[str]]:
    """Values for the page's repo and capability filters."""
    repos, caps = set(), set()
    for _, a in M.nodes(data=True):
        if a.get("kind") in DURABLE_KINDS + HISTORY_KINDS:
            if a.get("repo"):
                repos.add(a["repo"])
            c = _capability_of(a)
            if c:
                caps.add(c)
    return {"repo": sorted(repos), "capability": sorted(caps)}


HIDDEN_NEIGHBOUR_KINDS = ("stage", "project", "process", "community")


def links(M, node: str) -> list[dict]:
    """Nodes linked to `node`, for the detail panel: direction, relation, id, label, kind, inferred (a guessed link, e.g.
    a test matched by its title). Structural nodes (stages, the project) are left out."""
    out = []
    edges = [("out", v, d) for _, v, d in M.out_edges(node, data=True)] + [("in", u, d) for u, _, d in M.in_edges(node, data=True)]
    for direction, other, d in edges:
        a = M.nodes[other]
        if a.get("kind") in HIDDEN_NEIGHBOUR_KINDS:
            continue
        out.append({"direction": direction, "relation": d.get("relation", ""), "id": other, "label": str(a.get("label", other)),
                    "kind": a.get("kind", ""), "inferred": d.get("confidence") == "INFERRED", "title": d.get("title", "")})
    return sorted(out, key=lambda x: (x["relation"], x["kind"], x["label"]))
