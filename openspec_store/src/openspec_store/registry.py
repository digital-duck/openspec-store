"""The store registry (`store.registry.yaml` in the checkout) and the README table generated from it."""

from __future__ import annotations

import re
import subprocess
from pathlib import Path

import click
import yaml

from .locations import without_credentials

FILE = "store.registry.yaml"
BEGIN = "<!-- registry:begin (generated from store.registry.yaml by `openspec-store registry`; edit the yaml, not this table) -->"
END = "<!-- registry:end -->"
HEADER = """\
# The stores in this checkout, one entry per repo. `openspec-store register` adds an entry; edit status and notes by hand.
# The table in README.md ("## Repos") is generated from this file: run `openspec-store registry` after editing it.
#   id      store id: the name in the code repo's `store:` line
#   folder  the store's folder in the checkout (the id, except for the tooling)
#   name    the repo as shown in the table; url is its web address (optional)
#   status  integrated | integrated / improved | tooling | ...
"""
FIELDS = ("id", "folder", "name", "url", "status", "notes")


def path(checkout: Path) -> Path:
    return checkout / FILE


def load(checkout: Path) -> list[dict]:
    f = path(checkout)
    data = yaml.safe_load(f.read_text()) if f.is_file() else None
    stores = (data or {}).get("stores") or []
    if not isinstance(stores, list) or any(not isinstance(s, dict) or "id" not in s for s in stores):
        raise click.ClickException(f"{f} is malformed: expected `stores:` as a list of entries with an `id`")
    return stores


def save(checkout: Path, stores: list[dict]) -> None:
    clean = [{k: s[k] for k in FIELDS if s.get(k) not in (None, "")} for s in stores]
    body = yaml.safe_dump({"stores": clean}, sort_keys=False, allow_unicode=True, width=140)
    path(checkout).write_text(HEADER + "\n" + body)


def upsert(stores: list[dict], entry: dict) -> list[dict]:
    """Add the entry, or update the one with the same id (keeping its status and notes unless given)."""
    out = [dict(s) for s in stores]
    for s in out:
        if s["id"] == entry["id"]:
            s.update({k: v for k, v in entry.items() if v})
            return out
    return out + [entry]


def remote_url(repo: Path) -> str | None:
    """The code repo's origin as a web address (git@github.com:o/r.git -> https://github.com/o/r), or None."""
    try:
        done = subprocess.run(["git", "remote", "get-url", "origin"], cwd=repo, capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.SubprocessError):
        return None
    url = without_credentials(done.stdout.strip()) if done.returncode == 0 else ""
    m = re.fullmatch(r"(?:git@|ssh://git@)([^:/]+)[:/](.+?)(?:\.git)?", url) or re.fullmatch(r"https?://([^/]+)/(.+?)(?:\.git)?", url)
    return f"https://{m.group(1)}/{m.group(2)}" if m else None


def _cell(text: str) -> str:
    return str(text).replace("|", "\\|").replace("\n", " ").strip()


def table(stores: list[dict]) -> str:
    rows = ["| Repo | Store folder / id | Status | Notes |", "|---|---|---|---|"]
    for s in stores:
        name = s.get("name") or s["id"]
        repo = f"[{_cell(name)}]({s['url']})" if s.get("url") else _cell(name)
        folder = s.get("folder") or s["id"]
        store = f"`{folder}`" if folder == s["id"] else f"`{folder}` / id `{s['id']}`"
        rows.append(f"| {repo} | {store} | {_cell(s.get('status', ''))} | {_cell(s.get('notes', ''))} |")
    return "\n".join(rows)


def update_readme(checkout: Path, stores: list[dict]) -> str:
    """Rewrite the table between the markers in README.md; return 'updated', 'unchanged' or 'no markers'."""
    readme = checkout / "README.md"
    if not readme.is_file():
        return "no README.md"
    text = readme.read_text()
    pattern = re.compile(r"<!-- registry:begin\b[^>]*-->.*?" + re.escape(END), re.S)      # any wording after `registry:begin`: the old tool's too
    if not pattern.search(text):
        return "no markers"
    new = pattern.sub(lambda _: f"{BEGIN}\n{table(stores)}\n{END}", text)
    if new == text:
        return "unchanged"
    readme.write_text(new)
    return "updated"
