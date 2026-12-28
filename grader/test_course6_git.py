"""course6-git: answers.txt files, plus the learner's GitHub name (6i) and public SSH key (6k).

The practice repositories aren't in this repo, so the grader can't see them: the course's git_lab.py checks them on the learner's PC and gives a
code for answers.txt. tests/test_git_lab.py checks that program.
"""
import base64
import os
import re
import struct
import subprocess
import urllib.error
import urllib.request

import pytest

from helpers import ROOT, check_answers, check_assessment, either, learner

C = "course6-git"
P = f"courses/{C}"
WHOAMI = f"{P}/6i_github/whoami.txt"
KEY = f"{P}/6k_ssh_keys/my_key.pub"


@pytest.mark.item(C, "6a", "reading a history", files=[f"{P}/6a_history/answers.txt"])
def test_6a_answers(note):
    note(f"{check_answers(f'{P}/6a_history/answers.txt')} answers correct")


@pytest.mark.item(C, "6b", "commits with buttons", files=[f"{P}/6b_commits/answers.txt"])
def test_6b_answers(note):
    note(f"{check_answers(f'{P}/6b_commits/answers.txt')} answers correct")


@pytest.mark.item(C, "6c", "commits by typing", files=[f"{P}/6c_command_line/answers.txt"])
def test_6c_answers(note):
    note(f"{check_answers(f'{P}/6c_command_line/answers.txt')} answers correct")


@pytest.mark.item(C, "6d", "reading a diff", files=[f"{P}/6d_diff/answers.txt"])
def test_6d_answers(note):
    note(f"{check_answers(f'{P}/6d_diff/answers.txt')} answers correct")


@pytest.mark.item(C, "6e", "undoing things", files=[f"{P}/6e_undo/answers.txt"])
def test_6e_answers(note):
    note(f"{check_answers(f'{P}/6e_undo/answers.txt')} answers correct")


@pytest.mark.item(C, "6f", "branches and merging", files=[f"{P}/6f_branches/answers.txt"])
def test_6f_answers(note):
    note(f"{check_answers(f'{P}/6f_branches/answers.txt')} answers correct")


@pytest.mark.item(C, "6g", "merge conflicts", files=[f"{P}/6g_conflicts/answers.txt"])
def test_6g_answers(note):
    note(f"{check_answers(f'{P}/6g_conflicts/answers.txt')} answers correct")


@pytest.mark.item(C, "6h", "working with a server", files=[f"{P}/6h_remotes/answers.txt"])
def test_6h_answers(note):
    note(f"{check_answers(f'{P}/6h_remotes/answers.txt')} answers correct")


@pytest.mark.item(C, "6i", "forks and pull requests", files=[f"{P}/6i_github/answers.txt"])
def test_6i_answers(note):
    note(f"{check_answers(f'{P}/6i_github/answers.txt')} answers correct")


@pytest.mark.item(C, "6j", "secrets and .gitignore", files=[f"{P}/6j_secrets/answers.txt"])
def test_6j_answers(note):
    note(f"{check_answers(f'{P}/6j_secrets/answers.txt')} answers correct")


@pytest.mark.item(C, "6k", "SSH keys", files=[f"{P}/6k_ssh_keys/answers.txt"])
def test_6k_answers(note):
    note(f"{check_answers(f'{P}/6k_ssh_keys/answers.txt')} answers correct")


@pytest.mark.item(C, "6l", "project: an investigation", files=[f"{P}/6l_project/answers.txt"])
def test_6l_answers(note):
    note(f"{check_answers(f'{P}/6l_project/answers.txt')} answers correct")


def read_whoami() -> dict:
    fields = {}
    for line in learner(WHOAMI).read_text(encoding="utf-8").splitlines():
        if ":" in line and not line.lstrip().startswith("#"):
            key, _, value = line.partition(":")
            fields[key.strip()] = value.strip()
    return fields


@pytest.mark.item(C, "6i", "your name, committed", files=[WHOAMI])
def test_6i_whoami():
    fields = read_whoami()
    user = fields.get("github_username", "")
    assert user and "FILLMEIN" not in user, "fill in github_username"
    assert re.fullmatch(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})", user), f"'{user}' is not a valid GitHub username"
    owner = os.environ.get("GITHUB_REPOSITORY_OWNER")
    if owner:
        assert owner.lower() == user.lower(), f"github_username is '{user}' but this fork belongs to '{owner}'"
    committed = subprocess.run(
        ["git", "show", f"HEAD:{WHOAMI}"], cwd=ROOT, capture_output=True, text=True
    )
    assert committed.returncode == 0, "whoami.txt is not committed yet: git add + git commit it"
    assert "FILLMEIN" not in committed.stdout, "your filled-in whoami.txt is not committed yet"


def parse_public_key(text: str):
    assert "PRIVATE KEY" not in text, (
        "!!! that is a PRIVATE key. Delete it from git history, remove it from GitHub, and make a new key !!!"
    )
    lines = [l.strip() for l in text.splitlines() if l.strip() and not l.startswith("#")]
    assert len(lines) == 1, "my_key.pub should contain exactly one line: your public key"
    match = re.fullmatch(r"(ssh-ed25519|ssh-rsa|ecdsa-sha2-nistp\d+|sk-ssh-ed25519@openssh\.com)\s+([A-Za-z0-9+/=]+)(\s+.*)?", lines[0])
    assert match, "doesn't look like a public key: it should start with ssh-ed25519 AAAA..."
    key_type, blob = match.group(1), match.group(2)
    raw = base64.b64decode(blob)
    (length,) = struct.unpack(">I", raw[:4])
    assert raw[4:4 + length].decode() == key_type, "key data doesn't match its type; copy the whole line again"
    return key_type, blob


@pytest.mark.item(C, "6k", "public key is valid", files=[KEY])
def test_6k_key_format(note):
    key_type, _ = parse_public_key(learner(KEY).read_text(encoding="utf-8"))
    note(key_type)


@pytest.mark.item(C, "6k", "public key is on your GitHub", files=[KEY, WHOAMI])
def test_6k_key_on_github():
    _, blob = parse_public_key(learner(KEY).read_text(encoding="utf-8"))
    user = read_whoami().get("github_username", "")
    assert user and "FILLMEIN" not in user, "fill in github_username in 6i_github/whoami.txt first"
    try:
        with urllib.request.urlopen(f"https://github.com/{user}.keys", timeout=15) as resp:
            keys = resp.read().decode()
    except (urllib.error.URLError, TimeoutError) as exc:
        pytest.skip(f"could not reach github.com: {exc}")
    assert blob in keys, f"that key is not registered on github.com/{user} (Settings -> SSH and GPG keys)"


@pytest.mark.item(C, "6m", "assessment", files=[f"{P}/6m_assessment/quiz_a.txt"], retake=[f"{P}/6m_assessment/quiz_b.txt"])
def test_6m_quiz(note):
    either(note, check_assessment, f"{P}/6m_assessment/quiz_a.txt", f"{P}/6m_assessment/quiz_b.txt")


@pytest.mark.item(C, "6m", "assessment", files=[f"{P}/6m_assessment/case_a.txt"], retake=[f"{P}/6m_assessment/case_b.txt"])
def test_6m_case(note):
    either(note, check_assessment, f"{P}/6m_assessment/case_a.txt", f"{P}/6m_assessment/case_b.txt")
