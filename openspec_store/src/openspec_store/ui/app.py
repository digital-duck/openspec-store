"""Streamlit page: search the openspec-store store (started by `openspec-store ui`). Read-only."""

from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

import streamlit as st
from workgraph import query

from openspec_store import build, search

st.set_page_config(page_title="openspec-store search", layout="wide")


def cli_args() -> argparse.Namespace:
    p = argparse.ArgumentParser()
    p.add_argument("--store", type=Path, required=True)
    p.add_argument("--code", type=Path, action="append", default=[])
    return p.parse_args(sys.argv[1:])


@st.cache_resource(show_spinner="Reading the graph...")
def load(graph: str, mtime: float, store: str):
    M = query.load_graph(graph)
    roots = build.project_roots(Path(store))
    return M, query.build_docs(M, roots)


@st.cache_data(show_spinner="Searching...", max_entries=64)
def run_search(graph: str, mtime: float, text: str, rankers: tuple[str, ...]):
    _, docs = load(graph, mtime, args.store.as_posix())
    return search.search(docs, text, rankers)


def fmt_ranks(ranks: dict[str, int]) -> str:
    return " ".join(f"{k[:3]}#{v}" for k, v in ranks.items())


def detail(M, hit: search.Hit) -> None:
    a = M.nodes[hit.doc.id]
    st.subheader(hit.doc.label)
    st.caption(f"{a.get('kind')} - repo {a.get('repo', '-')} - {search.status_of(a)} - `{a.get('source_file', '')}`")
    if a.get("change"):
        st.caption(f"change `{a['change']}`" + (f", {a.get('operation')}" if a.get("operation") else ""))
    if hit.doc.summary:
        st.markdown(hit.doc.summary)
    if hit.doc.body:
        with st.expander("File excerpt"):
            st.code(hit.doc.body, language="markdown")
    rows = search.links(M, hit.doc.id)
    if not rows:
        st.caption("No linked nodes.")
    for rel in dict.fromkeys(r["relation"] for r in rows):
        st.markdown(f"**{rel}**")
        for r in (x for x in rows if x["relation"] == rel):
            arrow = "to" if r["direction"] == "out" else "from"
            tag = " _(inferred" + (f" from title \"{r['title']}\"" if r["title"] else "") + ")_" if r["inferred"] else ""
            st.markdown(f"- {arrow} {r['kind']} **{r['label']}**{tag}")


args = cli_args()
st.sidebar.title("openspec-store")
st.sidebar.caption(str(args.store))
if st.sidebar.button("Rebuild now"):
    st.session_state["force"] = True
with st.spinner("Building the graph..."):
    info = build.ensure_graph(args.store, args.code, force=st.session_state.pop("force", False))
if info.error:
    st.error(f"Build failed: {info.error}" + (" Showing the last good graph." if info.path else ""))
if info.path is None:
    st.stop()
st.sidebar.caption(f"graph built {time.strftime('%Y-%m-%d %H:%M', time.localtime(info.built_at))}" + (" (just now)" if info.rebuilt else ""))
graph, mtime = str(info.path), info.built_at
M, docs = load(graph, mtime, args.store.as_posix())

picks = search.choices(M)
st.sidebar.markdown("### Filters")
repo = st.sidebar.selectbox("Repo", ["all", *picks["repo"]])
caps = [c for c in picks["capability"] if repo == "all" or c.startswith(repo + "/")]
capability = st.sidebar.selectbox("Capability", ["all", *caps])
history = st.sidebar.toggle("Include history (changes, deltas, tasks, designs)", value=False)
status = st.sidebar.selectbox("Status", ["all", *search.STATUSES])
st.sidebar.markdown("### Rankers")
rankers = tuple(r for r in search.RANKERS if st.sidebar.checkbox(r, value=True, key=f"r_{r}"))

text = st.text_input("Search", placeholder="e.g. what happens when the yaml is broken", label_visibility="collapsed")
if text.strip() and rankers:
    res = run_search(graph, mtime, text, rankers)
    hits, note = res.hits, res.note
    if note:
        st.caption(f"semantic: {note}")
else:
    hits, note = [search.Hit(d, 0.0, {}) for d in sorted(docs, key=lambda d: (d.project, d.label))], ""
    if not text.strip():
        st.caption("No query: browsing everything that matches the filters.")
    else:
        st.warning("Turn on at least one ranker.")
hits = search.filter_hits(hits, M, history=history, repo=None if repo == "all" else repo,
                          capability=None if capability == "all" else capability, status=None if status == "all" else status)

c = {k: sum(1 for _, a in M.nodes(data=True) if a.get("kind") == k) for k in search.DURABLE_KINDS}
st.caption(f"{len(hits)} results - store has {c['capability']} capabilities, {c['requirement']} requirements, {c['scenario']} scenarios")

shown = hits[:100]
left, right = st.columns([3, 2])
with left:
    table = [{"kind": h.doc.kind, "repo": M.nodes[h.doc.id].get("repo", ""), "name": h.doc.label,
              "status": search.status_of(M.nodes[h.doc.id]), "ranks": fmt_ranks(h.ranks)} for h in shown]
    sel = st.dataframe(table, hide_index=True, width="stretch", on_select="rerun", selection_mode="single-row", key="table")
    if len(hits) > len(shown):
        st.caption(f"Showing the first {len(shown)}; narrow the filters to see the rest.")
with right:
    rows = sel.selection.rows if sel and sel.selection else []
    if rows:
        detail(M, shown[rows[0]])
    else:
        st.caption("Select a result to read it.")
