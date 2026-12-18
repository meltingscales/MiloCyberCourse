import base64
import os
import re
import struct
import subprocess
import urllib.error
import urllib.request

import pytest

from helpers import ROOT, check_quiz, learner

C = "course900-git"
WHOAMI = "courses/course900-git/0a_hello_git/whoami.txt"
GIT_QUIZ = "courses/course900-git/0a_hello_git/git_quiz.py"
KEY = "courses/course900-git/0b_ssh/my_key.pub"
SSH_QUIZ = "courses/course900-git/0b_ssh/ssh_quiz.py"


def read_whoami() -> dict:
    fields = {}
    for line in learner(WHOAMI).read_text(encoding="utf-8").splitlines():
        if ":" in line and not line.lstrip().startswith("#"):
            key, _, value = line.partition(":")
            fields[key.strip()] = value.strip()
    return fields


@pytest.mark.item(C, "p0a", "whoami.txt filled + committed", files=[WHOAMI])
def test_p0a_whoami():
    fields = read_whoami()
    user = fields.get("github_username", "")
    assert user and "FILLMEIN" not in user, "fill in github_username"
    assert re.fullmatch(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})", user), f"'{user}' is not a valid GitHub username"
    assert fields.get("favorite_ohmygit_level") and "FILLMEIN" not in fields["favorite_ohmygit_level"], \
        "tell us your favorite Oh My Git! level"
    owner = os.environ.get("GITHUB_REPOSITORY_OWNER")
    if owner:
        assert owner.lower() == user.lower(), f"github_username is '{user}' but this fork belongs to '{owner}'"
    committed = subprocess.run(
        ["git", "show", f"HEAD:{WHOAMI}"], cwd=ROOT, capture_output=True, text=True
    )
    assert committed.returncode == 0, "whoami.txt is not committed yet: git add + git commit it"
    assert "FILLMEIN" not in committed.stdout, "your filled-in whoami.txt is not committed yet"


@pytest.mark.item(C, "p0a", "git quiz", files=[GIT_QUIZ])
def test_p0a_git_quiz(note):
    note(f"{check_quiz(GIT_QUIZ)} questions correct")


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


@pytest.mark.item(C, "p0b", "public key is valid", files=[KEY])
def test_p0b_key_format(note):
    key_type, _ = parse_public_key(learner(KEY).read_text(encoding="utf-8"))
    note(key_type)


@pytest.mark.item(C, "p0b", "public key is on your GitHub", files=[KEY, WHOAMI])
def test_p0b_key_on_github():
    _, blob = parse_public_key(learner(KEY).read_text(encoding="utf-8"))
    user = read_whoami().get("github_username", "")
    assert user and "FILLMEIN" not in user, "fill in github_username in 0a_hello_git/whoami.txt first"
    try:
        with urllib.request.urlopen(f"https://github.com/{user}.keys", timeout=15) as resp:
            keys = resp.read().decode()
    except (urllib.error.URLError, TimeoutError) as exc:
        pytest.skip(f"could not reach github.com: {exc}")
    assert blob in keys, f"that key is not registered on github.com/{user} (Settings -> SSH and GPG keys)"


@pytest.mark.item(C, "p0b", "ssh quiz", files=[SSH_QUIZ])
def test_p0b_ssh_quiz(note):
    note(f"{check_quiz(SSH_QUIZ)} questions correct")
