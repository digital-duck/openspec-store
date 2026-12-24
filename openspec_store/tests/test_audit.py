"""`audit.scan`: what a store's files may not contain before they are published."""

import pytest

from openspec_store import audit
from openspec_store.audit import CREDENTIAL, EMAIL, HOME_PATH, PRIVATE_REPO, Finding, scan


def store(tmp_path, files):
    root = tmp_path / "zinet"
    for name, text in files.items():
        p = root / name
        p.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(text, bytes):
            p.write_bytes(text)
        else:
            p.write_text(text)
    return root


def kinds(findings):
    return [(f.file, f.line, f.kind) for f in findings]


def test_clean_store_has_no_findings(tmp_path):
    root = store(tmp_path, {
        "openspec/specs/a/spec.md": "# a\n\nThe tool SHALL read `openspec/config.yaml` and `~/openspec/worktree`.\n",
        "openspec/decisions.yaml": "decisions:\n- id: d1\n  status: approved\n",
    })
    assert scan(root) == []


@pytest.mark.parametrize("line", [
    "-----BEGIN RSA " + "PRIVATE KEY-----",
    "-----BEGIN " + "PRIVATE KEY-----",
    "key = AKIA" + "ABCDEFGHIJKLMNOP",
    "token ghp_" + "a" * 36,
    "token github_pat_" + "A1b2" * 8,
    "ANTHROPIC_API_KEY=sk-" + "ant-api03-" + "x" * 30,
    "slack xox" + "b-1234567890-abcdefghij",
    "key AI" + "za" + "B" * 35,
    "Authorization: Bearer " + "abc.def-ghi_jkl" * 3,
])
def test_credentials_are_found_and_never_echoed(tmp_path, line):
    root = store(tmp_path, {"openspec/notes.md": f"fine\n{line}\n"})
    got = scan(root)
    assert kinds(got) == [("openspec/notes.md", 2, CREDENTIAL)]
    assert all(token not in str(got[0]) for token in ("AKIA" + "ABCDEFGHIJKLMNOP", "ghp_", "sk-" + "ant-api03"))


def test_home_paths(tmp_path):
    root = store(tmp_path, {
        "openspec/a.md": "see /home/alice/projects/x and /Users/alice/work and C:\\Users\\alice\\docs\n",
    })
    got = scan(root)
    assert [f.kind for f in got] == [HOME_PATH] * 3
    assert {f.detail for f in got} == {"/home/alice/", "/Users/alice/", "C:\\Users\\alice\\"}


def test_generic_home_paths_are_not_findings(tmp_path):
    root = store(tmp_path, {"openspec/a.md": "put it in /home/user/x, or /Users/you/x, or ~/openspec/x, or /home/<name>/x; /var/home\n"})
    assert scan(root) == []


def test_personal_email_found_but_not_ssh_noreply_or_example(tmp_path):
    root = store(tmp_path, {
        "openspec/a.md": "\n".join([
            "mail alice@corp.io",                                     # 1: a finding
            "clone git@github.com:o/r.git",                                  # 2: ssh address
            "123+me@users.noreply.github.com and noreply@anthropic.com",     # 3: noreply
            "me@example.com, x@gitlab.example.com, t@example.org",           # 4: example
            "and bob@corp.io",                                               # 5: a finding
        ]),
    })
    assert kinds(scan(root)) == [("openspec/a.md", 1, EMAIL), ("openspec/a.md", 5, EMAIL)]


def test_package_versions_are_not_emails(tmp_path):
    root = store(tmp_path, {"openspec/a.md": "npm i pi-coding-agent@0.83.0 and left-pad@1.3.0, react@18.2.0-rc.1; but bob@corp.io is one\n"})
    assert [(f.kind, f.detail) for f in scan(root)] == [(EMAIL, "bob@corp.io")]


def test_private_repo_by_url_in_any_form_and_by_id(tmp_path):
    root = store(tmp_path, {
        "openspec/a.md": "\n".join([
            "see https://github.com/digital-duck/hidden-app for more",           # 1: url
            "or git@github.com:Digital-Duck/secret-repo.git",             # 2: ssh url, other case
            "the hidden-app store",                                              # 3: id as a word
            "hidden-apps and my-hidden-app-app and vaults",                       # 4: not whole tokens
            "plain text",
        ]),
    })
    nonpublic = [("hidden-app", "https://github.com/digital-duck/hidden-app"),
                 ("secret-repo", "https://github.com/digital-duck/secret-repo"),
                 ("vault", None)]
    got = scan(root, nonpublic)
    assert [(f.line, f.kind) for f in got] == [(1, PRIVATE_REPO), (1, PRIVATE_REPO), (2, PRIVATE_REPO), (2, PRIVATE_REPO), (3, PRIVATE_REPO)]
    assert {f.line for f in got} == {1, 2, 3}


def test_without_a_nonpublic_list_names_are_not_findings(tmp_path):
    root = store(tmp_path, {"openspec/a.md": "https://github.com/digital-duck/hidden-app\n"})
    assert scan(root) == []


def test_decisions_yaml_is_scanned_like_everything_else(tmp_path):
    root = store(tmp_path, {"openspec/decisions.yaml": "decisions:\n- note: asked alice@corp.io\n"})
    assert kinds(scan(root)) == [("openspec/decisions.yaml", 2, EMAIL)]


def test_binary_oversized_and_git_files_are_skipped(tmp_path, monkeypatch):
    monkeypatch.setattr(audit, "MAX_BYTES", 100)
    root = store(tmp_path, {
        "openspec/logo.png": b"\x89PNG\0\0 /home/alice/ alice@corp.io",
        "openspec/big.md": "alice@corp.io " + "x" * 200,
        ".git/config": "email = alice@corp.io\n",
        "openspec/small.md": "ok\n",
    })
    assert scan(root) == []


def test_findings_are_sorted_and_print_as_file_line_kind(tmp_path):
    root = store(tmp_path, {
        "openspec/b.md": "/home/alice/x\n",
        "openspec/a.md": "ok\nalice@corp.io\n",
    })
    got = scan(root)
    assert [f.file for f in got] == ["openspec/a.md", "openspec/b.md"]
    assert str(got[0]) == "openspec/a.md:2: email: alice@corp.io"
    assert isinstance(got[0], Finding)


def test_normalize_url_forms_agree():
    forms = ["https://github.com/o/r", "https://github.com/o/r.git", "git@github.com:O/r.git", "ssh://git@github.com/o/r/", "HTTP://GitHub.com/o/r/"]
    assert len({audit.normalize_url(u) for u in forms}) == 1
