"""course1's assessment: the two offices can be solved with the path and color in the reference answers, and the pages show what they should."""
import re
import subprocess
import sys
from pathlib import Path

import pytest

COURSES = Path(__file__).resolve().parent.parent / "courses"
CASE = COURSES / "course1-terminal/1h_assessment"


def run(folder: str, program: str, *args):
    return subprocess.run([sys.executable, program, *args], cwd=CASE / folder, capture_output=True, text=True, encoding="utf-8")


@pytest.mark.parametrize("office, room, program, right, old, word", [("office-a", "vault", "../tools/open_safe.py", "blue", "green", "harvest"),
                                                                     ("office-b", "cellar", "../scripts/open_box.py", "silver", "gold", "pebble")])
def test_office(office, room, program, right, old, word):
    assert run(f"{office}/{room}", program, "--color", right).stdout.strip() == f"The code word is: {word}"
    assert word not in run(f"{office}/{room}", program, "--color", old).stdout      # last year's color gives another word
    assert "current folder" in run(f"{office}/{Path(program).parent.name}", Path(program).name, "--color", right).stderr
    assert "two arguments" in run(f"{office}/{room}", program).stderr
    assert not any(word in file.read_text(encoding="utf-8") for file in (CASE / office).rglob("*.*"))


def test_every_glossary_word_has_related_words():
    text = (COURSES / "course0-computerFoundations/GLOSSARY.md").read_text(encoding="utf-8")
    for entry in re.split(r"^### ", text, flags=re.M)[1:]:
        assert "*See also:*" in entry, entry.splitlines()[0]
