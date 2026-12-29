"""Whether a code repo is public, asked of `gh` (`openspec-store move` only moves the store of a public repo into a public checkout)."""

from __future__ import annotations

import json
import subprocess
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from typing import Iterable

from .audit import normalize_url

PUBLIC = "public"
NOT_PUBLIC = "not-public"          # private or internal
UNKNOWN = "unknown"                # no url, no `gh`, or the lookup failed: never read as public

TIMEOUT = 30


@dataclass(frozen=True)
class Visibility:
    status: str
    reason: str = ""

    @property
    def public(self) -> bool:
        return self.status == PUBLIC


def lookup(url: str | None) -> Visibility:
    """Ask `gh repo view <url> --json visibility`. Anything but a clear PUBLIC is not public."""
    if not url:
        return Visibility(UNKNOWN, "the registry entry has no url")
    try:
        done = subprocess.run(["gh", "repo", "view", url, "--json", "visibility"], capture_output=True, text=True, timeout=TIMEOUT)
    except FileNotFoundError:
        return Visibility(UNKNOWN, "`gh` is not installed")
    except (OSError, subprocess.SubprocessError) as e:
        return Visibility(UNKNOWN, f"`gh` failed: {e}")
    if done.returncode != 0:
        why = (done.stderr.strip() or done.stdout.strip() or f"exit code {done.returncode}").splitlines()[0]
        return Visibility(UNKNOWN, f"`gh repo view` failed: {why}")
    try:
        value = str(json.loads(done.stdout)["visibility"]).strip().upper()
    except (ValueError, KeyError, TypeError):
        return Visibility(UNKNOWN, "`gh repo view` gave no visibility")
    return Visibility(PUBLIC) if value == "PUBLIC" else Visibility(NOT_PUBLIC, f"the repo is {value.lower()}")


class Lookups:
    """One lookup per repo per run, whatever form of its address is asked for."""

    def __init__(self) -> None:
        self._seen: dict[str, Visibility] = {}

    def prefetch(self, urls: Iterable[str | None], workers: int = 8) -> None:
        """Look the repos up in parallel (one lookup each), so later calls only read the cache."""
        todo: dict[str, str] = {}
        for url in urls:
            if url and normalize_url(url) not in self._seen:
                todo.setdefault(normalize_url(url), url)
        with ThreadPoolExecutor(max_workers=workers) as pool:
            for key, found in zip(todo, pool.map(lookup, todo.values())):
                self._seen[key] = found

    def __call__(self, url: str | None) -> Visibility:
        if not url:
            return lookup(url)
        key = normalize_url(url)
        if key not in self._seen:
            self._seen[key] = lookup(url)
        return self._seen[key]
