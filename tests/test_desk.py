"""course7's offline tool works, and its practice files are what the lessons say."""
import csv
import importlib.util
import re
import subprocess
import sys
from pathlib import Path

import pytest

FOLDER = Path(__file__).resolve().parent.parent / "courses/course7-practicalSecurity"
spec = importlib.util.spec_from_file_location("desk", FOLDER / "desk.py")
desk = importlib.util.module_from_spec(spec)
spec.loader.exec_module(desk)


def run(*args, code=0):
    result = subprocess.run([sys.executable, FOLDER / "desk.py", *args], cwd=FOLDER, capture_output=True, text=True, encoding="utf-8", errors="replace")
    assert result.returncode == code and not result.stderr, result.stdout + result.stderr
    return result.stdout


@pytest.mark.parametrize("link, host, owner", [
    ("https://www.coastbank.example/login", "www.coastbank.example", "coastbank.example"),
    ("https://coastbank.example.account-check.example/x", "coastbank.example.account-check.example", "account-check.example"),
    ("https://coastbank.example@203.0.113.9/login", "203.0.113.9", "(none: this is an IP address)"),
    ("https://coastbank.example@bad.example/login", "bad.example", "bad.example"),
    ("hxxps://bad[.]example:8443/x", "bad.example", "bad.example"),
    ("http://[2001:db8::1]/", "2001:db8::1", "(none: this is an IP address)"),
])
def test_links(link, host, owner):
    parts = desk.take_apart(link)
    assert parts["host"] == host and parts["last two parts"] == owner


def test_link_details():
    assert desk.take_apart("https://a.example:8443/")["port"] == "8443"
    assert "https://b.example/start" in run("link", "https://a.example/go?to=https%3A%2F%2Fb.example%2Fstart")
    assert "\u0430" in desk.take_apart("https://xn--costbank-26g.example/")["host, as shown"]


@pytest.mark.parametrize("args, words", [(["link", "hello"], "whole link"), (["link", "https://a.example:port/"], "can't read"), (["guess", "8", "x"], "whole numbers"),
                                         (["hashes", "nothing"], "no folder"), (["link", "a", "b"], "needs 1 value")])
def test_wrong_input_is_explained(args, words):
    assert words in run(*args, code=1)


def test_commands_in_the_lessons_work():
    commands = {line for file in FOLDER.glob("*/README.md") for line in re.findall(r"^py desk\.py +(.*)$", file.read_text(encoding="utf-8"), re.M)}
    assert len(commands) >= 7
    for line in commands:
        run(*[a.strip('"').replace("\\", "/") for a in re.findall(r'"[^"]*"|[^\s"]+', line)])


def test_only_the_planted_files_differ():
    """Also on Windows: Git must not change the line endings of these files, or every hash would differ."""
    lesson = FOLDER / "7e_did_it_change"
    before = {tuple(line.split("  ")) for line in (lesson / "baseline.txt").read_text(encoding="utf-8").splitlines()}
    now = {(digest, name) for name, digest in desk.hashes(lesson / "website")}
    assert {name for _, name in before ^ now} == {"pay.html", "robots.txt", "help.php"}


def test_the_login_log_matches_the_lesson():
    file = FOLDER / "7g_login_log/logins.csv"
    text = file.read_text(encoding="utf-8")
    rows = list(csv.DictReader(text.splitlines()))
    assert f"{len(rows)} lines" in (FOLDER / "7g_login_log/README.md").read_text(encoding="utf-8")
    failed = [row for row in rows if row["result"] == "failed"]
    assert len(failed) == sum("failed" in line for line in text.splitlines())  # Select-String "failed" counts the same as the filter
