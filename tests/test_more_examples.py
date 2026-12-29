"""The "More examples" sections: each program there prints exactly the block under it."""
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from more_examples import more_examples, pairs

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "grader"))
sys.path.insert(1, str(ROOT))
import sql  # noqa: E402
import sqlrun  # noqa: E402
from lc3 import run_source  # noqa: E402

PAGES = {page.parent.name: page for page in sorted(ROOT.glob("courses/*/*/README.md")) if more_examples(page.read_text(encoding="utf-8"))}


def _run(command: list[str], folder: Path, typed: list[str]) -> str:
    done = subprocess.run(command, cwd=folder, input="".join(line + "\n" for line in typed), capture_output=True, text=True, encoding="utf-8",
                          env=os.environ | {"PYTHONIOENCODING": "utf-8"}, timeout=60)
    return done.stdout + done.stderr


def _python(code: str, folder: Path, typed: list[str]) -> str:
    for package in ("pandas", "matplotlib", "openpyxl"):
        if re.search(rf"^(import|from) {package}\b", code, re.M):
            pytest.importorskip(package)
    # input() doesn't show what's typed when it comes from a pipe, so it's echoed here, as on a real screen
    echo = "import builtins as _b\n_ask = _b.input\ndef _input(text=''):\n    answer = _ask(text)\n    print(answer)\n    return answer\n_b.input = _input\n" if typed else ""
    (folder / "_echo.py").write_text(echo + "import sys, runpy\nsys.argv = ['example.py']\nsys.path.insert(0, '.')\nrunpy.run_path('example.py', run_name='__main__')\n", encoding="utf-8")
    (folder / "example.py").write_text(code, encoding="utf-8")
    return _run([sys.executable, "-X", "utf8", "-B", "_echo.py" if typed else "example.py"], folder, typed)


def _c(code: str, folder: Path, typed: list[str]) -> str:
    if not shutil.which("gcc") or os.name == "nt":
        pytest.skip("needs gcc")
    (folder / "example.c").write_text(code, encoding="utf-8")
    built = subprocess.run(["gcc", "-std=c11", "-Wall", "-o", "example", "example.c", "-lm"], cwd=folder, capture_output=True, text=True)
    assert built.returncode == 0, built.stderr
    return _run(["./example"], folder, typed)


def _asm(code: str, folder: Path, typed: list[str]) -> str:
    return run_source(code, stdin="".join(typed)).out


def _powershell(code: str, folder: Path, typed: list[str]) -> str:
    shell = "powershell" if os.name == "nt" and shutil.which("powershell") else shutil.which("pwsh")
    if not shell:
        pytest.skip("needs PowerShell")
    (folder / "example.ps1").write_text(code, encoding="utf-8-sig")
    return _run([shell, "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", "example.ps1"], folder, typed)


def _sql(code: str, folder: Path, typed: list[str]) -> str:
    """trackG: one query on a fresh copy of the lesson's database, shown as `py sql.py` shows it."""
    script = next(iter([*folder.glob("*.db.sql"), *(ROOT / "courses/trackG-sql").glob("*.db.sql")])).read_text(encoding="utf-8")
    return sql.table(*sqlrun.run(sqlrun.open_db(script), code))


RUNNERS = {"python": _python, "c": _c, "asm": _asm, "powershell": _powershell, "sql": _sql}


@pytest.mark.parametrize("lesson", PAGES)
def test_every_example_prints_what_the_page_shows(lesson, tmp_path):
    page = PAGES[lesson]
    for number, (language, code, promised, typed) in enumerate(pairs(more_examples(page.read_text(encoding="utf-8")))):
        if language not in RUNNERS:
            continue  # commands and settings: whoever writes them tries them by hand
        folder = tmp_path / str(number)
        shutil.copytree(page.parent, folder)  # a copy with the lesson's files: some examples read or write one
        printed = [line.rstrip() for line in RUNNERS[language](code, folder, typed).strip("\n").splitlines()]
        assert printed == [line.rstrip() for line in promised.strip("\n").splitlines()], f"{lesson}, example with output number {number + 1}"


# 0a-0c wait for the first pilot (roadmap), the capstone's first and last part are about the learner's own case
WITHOUT = {"0a_operating_system", "0b_files_and_extensions", "0c_local_and_remote", "10a_assignment", "10e_report_and_talk"}


def test_every_lesson_has_the_section():
    lessons = {page.parent.name for page in ROOT.glob("courses/*/*/README.md") if "\n## Remember?" in page.read_text(encoding="utf-8")}
    missing = {name for name in lessons - set(PAGES) - WITHOUT if not name.endswith("_assessment")}
    assert not missing, "no '## More examples' in: " + ", ".join(sorted(missing))
