"""Look through a store's text files for what should not be made public (`openspec-store move` into a public checkout).

Four kinds of finding: credentials, absolute home-folder paths, personal emails, and references to another store's code repo that is
not public. The scan is plain pattern matching, so it finds patterns, not meaning: read the store before the first move into a public checkout.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

CREDENTIAL = "credential"
HOME_PATH = "home-path"
EMAIL = "email"
PRIVATE_REPO = "private-repo"

MAX_BYTES = 2_000_000          # a larger file is not a spec or a note; it is skipped, not read
SNIFF = 8192                   # a NUL byte in the first bytes means binary

_CREDENTIALS = [
    ("private key header", re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----")),
    ("AWS access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("GitHub token", re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{20,})")),
    ("API key (sk-)", re.compile(r"\bsk-[A-Za-z0-9][A-Za-z0-9_-]{19,}")),
    ("Slack token", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}")),
    ("Google API key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("bearer token", re.compile(r"\bBearer\s+[A-Za-z0-9._~+/-]{20,}=*")),
]
_HOME = re.compile(r"(?<![\w.])(?:/home|/Users)/([A-Za-z0-9._-]+)/|[A-Za-z]:\\Users\\([A-Za-z0-9._-]+)\\")
_HOME_PLACEHOLDERS = {"user", "username", "you", "me", "name", "example", "someone", "yourname", "your-name"}
_EMAIL = re.compile(r"(?<![\w.+-])([A-Za-z0-9._%+-]+)@([A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+)")
_EMAIL_LOCAL_OK = {"git", "noreply", "no-reply"}        # `git@github.com:o/r` is an ssh address, not a person


@dataclass(frozen=True)
class Finding:
    file: str            # relative to the scanned folder
    line: int            # 1-based
    kind: str
    detail: str

    def __str__(self) -> str:
        return f"{self.file}:{self.line}: {self.kind}: {self.detail}"


def normalize_url(url: str) -> str:
    """A web address without scheme, `.git`, trailing slash or case, so https and ssh forms of one repo compare equal."""
    u = url.strip().lower()
    u = re.sub(r"^(?:ssh://)?git@([^:/]+)[:/]", r"\1/", u)
    u = re.sub(r"^https?://", "", u)
    return re.sub(r"(?:\.git)?/*$", "", u)


def _email_ok(local: str, domain: str) -> bool:
    d = domain.lower()
    labels = d.split(".")
    if not re.fullmatch(r"[a-z]{2,}", labels[-1]):               # `pkg@0.83.0` is a package version, not an address
        return True
    return (local.lower() in _EMAIL_LOCAL_OK or "noreply" in d or "noreply" in local.lower()
            or "example" in labels or labels[-1] in {"example", "invalid", "test", "localhost"})


def _text(path: Path) -> str | None:
    try:
        if path.stat().st_size > MAX_BYTES:
            return None
        data = path.read_bytes()
    except OSError:
        return None
    if b"\0" in data[:SNIFF]:
        return None
    return data.decode("utf-8", errors="replace")


def _private_matchers(nonpublic: Iterable[tuple[str, str | None]]) -> list[tuple[str, re.Pattern[str]]]:
    """A pattern per non-public store: its code repo's address, and its id as a whole token (so `vault` does not match `vaults`)."""
    out: list[tuple[str, re.Pattern[str]]] = []
    for store_id, url in nonpublic:
        if url:
            host, _, rest = normalize_url(url).partition("/")          # host/owner/repo: written `host/...` or `host:...` (ssh)
            out.append((f"{store_id} ({url})", re.compile(rf"{re.escape(host)}[:/]{re.escape(rest)}(?:\.git)?(?![A-Za-z0-9_-])", re.I)))
        out.append((store_id, re.compile(rf"(?<![A-Za-z0-9_-]){re.escape(store_id)}(?![A-Za-z0-9_-])")))
    return out


def scan(folder: Path, nonpublic: Iterable[tuple[str, str | None]] = ()) -> list[Finding]:
    """Findings in every text file under `folder`, sorted by file and line.

    `nonpublic` is (store id, code repo url) for each other store whose code repo is not public. Binary files, files over 2 MB and
    anything under a `.git` folder are skipped.
    """
    folder = Path(folder)
    matchers = _private_matchers(nonpublic)
    found: list[Finding] = []
    for path in sorted(p for p in folder.rglob("*") if p.is_file() and ".git" not in p.relative_to(folder).parts):
        text = _text(path)
        if text is None:
            continue
        rel = path.relative_to(folder).as_posix()
        for n, line in enumerate(text.splitlines(), 1):
            found += _scan_line(rel, n, line, matchers)
    return sorted(found, key=lambda f: (f.file, f.line, f.kind, f.detail))


def _scan_line(rel: str, n: int, line: str, matchers: list[tuple[str, re.Pattern[str]]]) -> list[Finding]:
    out: list[Finding] = []
    for label, rx in _CREDENTIALS:
        if rx.search(line):
            out.append(Finding(rel, n, CREDENTIAL, label))             # the value is never repeated in the report
    for m in _HOME.finditer(line):
        name = (m.group(1) or m.group(2) or "").lower()
        if name not in _HOME_PLACEHOLDERS:
            out.append(Finding(rel, n, HOME_PATH, m.group(0)))
    for m in _EMAIL.finditer(line):
        if not _email_ok(m.group(1), m.group(2)):
            out.append(Finding(rel, n, EMAIL, m.group(0)))
    for label, rx in matchers:
        if rx.search(line):
            out.append(Finding(rel, n, PRIVATE_REPO, label))
    return out
