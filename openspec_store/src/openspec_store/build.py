"""Build the store's knowledge graph with work-graph and keep it fresh.

The graph is built by the `workgraph` CLI (the `openspec` pack is picked from the folder layout), into a cache folder. Each repo has
its own store, a folder `<repo>/openspec` under the checkout, and each becomes one workgraph project named after the folder. A
checkout without such folders (the older shared tree) is read as one store. A failed build never removes the last good graph.
"""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Sequence


@dataclass
class BuildInfo:
    path: Path | None          # graph.json to search, or None when there is none yet
    built_at: float | None     # mtime of that graph
    rebuilt: bool = False
    error: str = ""            # why the latest build failed; the previous graph, if any, is still in `path`


def cache_dir() -> Path:
    base = os.environ.get("XDG_CACHE_HOME")
    return (Path(base).expanduser() if base else Path.home() / ".cache") / "openspec-store"


def graph_path(store: Path, code: Sequence[Path] = (), cache: Path | None = None) -> Path:
    """One cache folder per (store, code repos) combination."""
    key = hashlib.sha1("|".join(str(Path(p).resolve()) for p in (store, *code)).encode()).hexdigest()[:12]
    return (cache or cache_dir()) / key / "graph.json"


def store_roots(store: Path) -> list[Path]:
    """The folders to read: every `<store>/<repo>/` that holds an `openspec/` folder, else `store` itself.
    The checkout's own `openspec/` (changes to this tooling) is left out when repo stores exist, because the walk of the checkout
    would read every repo store a second time."""
    store = Path(store)
    subs = sorted(d for d in store.iterdir() if d.is_dir() and not d.name.startswith(".") and (d / "openspec").is_dir()) if store.is_dir() else []
    return subs or [store]


def project_roots(store: Path) -> dict[str, Path]:
    """Project name (the folder's name, as workgraph names it) -> folder, for reading the files behind the graph's nodes."""
    return {r.name: r for r in store_roots(store)}


def newest_store_file(store: Path) -> float:
    return max((p.stat().st_mtime for r in store_roots(store) for p in (r / "openspec").rglob("*.md")), default=0.0)


STORES_FILE = "stores.json"    # beside graph.json: the store folders it was built from


def store_names(store: Path) -> list[str]:
    return [r.name for r in store_roots(store)]


def _built_from(graph: Path) -> list[str] | None:
    try:
        return json.loads((graph.parent / STORES_FILE).read_text())
    except (OSError, ValueError):
        return None


def is_stale(store: Path, graph: Path) -> bool:
    """No graph, a store added or removed since it was built, or a store file newer than it."""
    return (not graph.is_file() or _built_from(graph) != store_names(store)
            or newest_store_file(store) > graph.stat().st_mtime)


def run_workgraph(sources: Sequence[Path], out: Path) -> None:
    """Build with the workgraph CLI; raises RuntimeError with its message on failure."""
    cmd = [sys.executable, "-m", "workgraph", "build", "-q", "-o", str(out)]
    for s in sources:
        cmd += ["--src", str(s)]
    done = subprocess.run(cmd, capture_output=True, text=True)
    if done.returncode != 0:
        raise RuntimeError((done.stderr or done.stdout).strip() or f"workgraph build exited {done.returncode}")


def ensure_graph(store: Path, code: Sequence[Path] = (), *, cache: Path | None = None, force: bool = False,
                 builder: Callable[[Sequence[Path], Path], None] = run_workgraph) -> BuildInfo:
    """Return the graph for `store`, building it first when missing or older than the store's files."""
    store = Path(store)
    graph = graph_path(store, code, cache)
    if not force and not is_stale(store, graph):
        return BuildInfo(graph, graph.stat().st_mtime)
    graph.parent.mkdir(parents=True, exist_ok=True)
    tmp = Path(tempfile.mkdtemp(prefix="build-", dir=graph.parent))
    names = store_names(store)    # before the build, so a store added during it makes the graph stale
    try:
        builder([*store_roots(store), *code], tmp)
        if not (tmp / "graph.json").is_file():
            raise RuntimeError("workgraph build finished without writing graph.json")
        os.replace(tmp / "graph.json", graph)
        (graph.parent / STORES_FILE).write_text(json.dumps(names))
        return BuildInfo(graph, time.time(), rebuilt=True)
    except (RuntimeError, OSError) as e:
        old = graph if graph.is_file() else None
        return BuildInfo(old, old.stat().st_mtime if old else None, error=str(e))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
