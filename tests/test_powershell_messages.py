"""What course0 and course1 say that PowerShell does with everyday commands, tried in a real PowerShell."""
import os
import shutil
import subprocess

import pytest

SHELL = shutil.which("powershell") or shutil.which("pwsh")
pytestmark = pytest.mark.skipif(not SHELL, reason="needs PowerShell")


def shell(command: str, folder) -> str:
    done = subprocess.run([SHELL, "-NoProfile", "-Command", command], cwd=folder, capture_output=True, text=True, errors="replace", timeout=60)
    return " ".join((done.stdout + done.stderr).split())


@pytest.mark.parametrize(("command", "says"), [
    ("echo good morning", "good morning"),
    ("(echo good morning).Count", "2"),                                    # 1a: two arguments, two lines
    ('(@(echo "good morning")).Count', "1"),
    ("Get -Date", "The term 'Get' is not recognized"),
    ("cd nowhere", "because it does not exist"),                           # 0f, 1b
    ("cd Old letters", "positional parameter"),                           # 1b: a name with a space
    (r".\report.cmd", r"The term '.\report.cmd' is not recognized"),       # 1f
])
def test_messages(command, says, tmp_path):
    (tmp_path / "Old letters").mkdir()
    assert says in shell(command, tmp_path)


def test_copy_to_a_folder_that_is_not_there(tmp_path):
    """1d: without the \\ at the end, a file gets the folder's name; with it, there's an error and no file."""
    (tmp_path / "list.txt").write_text("milk")
    shell("Copy-Item list.txt archive", tmp_path)
    assert (tmp_path / "archive").read_text() == "milk"
    said = shell(f"Copy-Item list.txt archive2{os.sep}", tmp_path)
    assert said and not (tmp_path / "archive2").exists()
