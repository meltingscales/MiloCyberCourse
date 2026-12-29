"""course9: each demo.py runs, and the pages show its real output. The guided.py files are solved in the solutions repo and open here.

    python -m pytest tests/test_data_demos.py
"""
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from more_examples import without_more_examples

ROOT = Path(__file__).resolve().parents[1]
COURSE = ROOT / "courses" / "course9-dataAutomation"
SOLUTIONS = Path(os.environ.get("MILO_SOLUTIONS") or ROOT.parent / "MiloCyberCourse-solutions") / "courses" / "course9-dataAutomation"
DEMOS = sorted(p.parent.name for p in COURSE.glob("9*/demo.py"))
GUIDED = sorted(p.parent.name for p in COURSE.glob("9*/guided.py"))


def run(folder: Path, *args) -> str:
    done = subprocess.run([sys.executable, *args], cwd=folder, capture_output=True, text=True, encoding="utf-8",
                          env=dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONDONTWRITEBYTECODE="1"), timeout=120)
    assert done.returncode == 0, done.stderr[-800:]
    return done.stdout


def test_every_lesson_has_a_demo():
    assert DEMOS == sorted(p.name for p in COURSE.glob("9?_*") if p.name != "9o_assessment")


@pytest.mark.parametrize("lesson", DEMOS)
def test_the_page_shows_the_real_output(lesson, tmp_path):
    if lesson in ("9g_pandas", "9h_charts", "9i_excel"):
        for package in {"9g_pandas": ["pandas"], "9h_charts": ["matplotlib"], "9i_excel": ["openpyxl"]}[lesson]:
            pytest.importorskip(package)
    folder = tmp_path / lesson  # a copy: some demos write files next to themselves
    shutil.copytree(COURSE / lesson, folder)
    page = without_more_examples((COURSE / lesson / "README.md").read_text(encoding="utf-8"))
    blocks = [block.strip("\n") for block in re.findall(r"```text\n(.*?)```", page, re.S)]
    assert blocks, "the page shows no output"
    outputs = [run(folder, "demo.py")]
    if lesson == "9k_my_data":
        outputs.append(run(folder, "demo.py", "Gale"))
    for block in blocks:
        assert any(block in "\n".join(line.rstrip() for line in out.splitlines()) for out in outputs), f"{lesson}: this block isn't in the output:\n{block[:300]}"


@pytest.mark.parametrize("lesson", GUIDED)
def test_guided_practice(lesson, tmp_path):
    if lesson == "9g_pandas":
        pytest.importorskip("pandas")
    lines = run(COURSE / lesson, "guided.py").splitlines()
    assert lines and all(line.startswith("todo ") for line in lines), f"{lesson}: nothing should be done yet: {lines}"
    if not SOLUTIONS.exists():
        pytest.skip("no solutions repo")
    folder = tmp_path / lesson
    shutil.copytree(COURSE / lesson, folder)
    shutil.copy(SOLUTIONS / lesson / "guided.py", folder)
    lines = run(folder, "guided.py").splitlines()
    assert lines and all(line.startswith("ok ") for line in lines), f"{lesson}: {lines}"


def test_the_words_of_the_pages_are_ascii_in_programs():
    """A Windows terminal can stop at a tick or an arrow, so the programs of the course print ASCII only."""
    for path in COURSE.rglob("*.py"):
        assert path.read_text(encoding="utf-8").isascii(), path
