"""course5, lessons 5l to 5x: the demos print what the pages show, and the guided files say the right thing before and after."""
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from more_examples import without_more_examples

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "grader"))
from helpers import SOLUTIONS  # noqa: E402

COURSE = "courses/course5-pythonFromZero"
DEMOS = ["5l_functions", "5m_return_values", "5n_dictionaries", "5o_tuples_sets", "5p_exceptions", "5q_modules", "5r_files", "5s_small_functions", "5t_debugging"]
GUIDED = DEMOS
CHECKS = "on't change anything below"


def run(root: Path, lesson: str, file: str, tmp_path: Path, stdin: str = "", **env) -> subprocess.CompletedProcess:
    """Run a file of a lesson in a copy of its folder: 5r writes files next to itself."""
    folder = tmp_path / f"{lesson}-{root.name}"
    if not folder.exists():
        shutil.copytree(root / COURSE / lesson, folder)
    # -X utf8 for the pipe on Windows, and no .pyc of an earlier version
    return subprocess.run([sys.executable, "-X", "utf8", "-B", file], cwd=folder, input=stdin, capture_output=True, text=True, encoding="utf-8",
                          env=os.environ | env, timeout=30)


def page(lesson: str) -> str:
    return without_more_examples((ROOT / COURSE / lesson / "README.md").read_text(encoding="utf-8"))


def blocks(lesson: str, section: str, language: str) -> list[str]:
    text = re.search(rf"^## {section}\n(.*?)(?=^## )", page(lesson), re.S | re.M).group(1)
    return re.findall(rf"^```{language}\n(.*?)\n```$", text, re.S | re.M)


@pytest.mark.parametrize("lesson", DEMOS)
def test_demo_prints_what_the_page_shows(lesson, tmp_path):
    done = run(ROOT, lesson, "demo.py", tmp_path)
    assert done.returncode == 0 and not done.stderr, done.stderr
    assert blocks(lesson, "Demo", "text")[0] == done.stdout.rstrip()


@pytest.mark.parametrize("lesson", GUIDED)
def test_guided(lesson, tmp_path):
    fresh, solved = run(ROOT, lesson, "guided.py", tmp_path), run(SOLUTIONS, lesson, "guided.py", tmp_path)
    assert fresh.returncode == 0 and not fresh.stderr, f"gaps mustn't crash the file: {fresh.stderr}"
    assert "All done." not in fresh.stdout and "[not yet]" in fresh.stdout
    assert solved.returncode == 0 and not solved.stderr, solved.stderr
    assert solved.stdout.rstrip().endswith("All done.") and "[not yet]" not in solved.stdout
    assert (fresh.stdout + solved.stdout).isascii()


@pytest.mark.parametrize("lesson", GUIDED)
def test_the_checks_are_the_same_in_both_repos(lesson):
    parts = [(root / COURSE / lesson / "guided.py").read_text(encoding="utf-8").split(CHECKS) for root in (ROOT, SOLUTIONS)]
    assert len(parts[0]) == len(parts[1]) == 2, f"{lesson}/guided.py needs one line with {CHECKS!r}"
    assert parts[0][1] == parts[1][1]


def test_slots_game_on_the_page(tmp_path):
    """The game in 5u was played with the reference, the seed 11 and these answers. input() shows no typed text in a pipe."""
    shown = blocks("5u_slots", "Demo", "text")[0]
    answers = re.findall(r"^Bet \(1-\d+\): (.+)$", shown, re.M)
    done = run(SOLUTIONS, "5u_slots", "slots.py", tmp_path, "\n".join(answers) + "\n", SLOTS_SEED="11")
    assert done.stdout.rstrip() == re.sub(r"(Bet \(1-\d+\): ).+\n", r"\1", shown)


def test_repl_examples_of_5s():
    sys.path.insert(0, str(ROOT / COURSE / "5s_small_functions"))
    try:
        import demo
        assert demo.parse_line("09:00 zoe out") == ("zoe", "out")
    finally:
        sys.path.pop(0)
        sys.modules.pop("demo", None)


@pytest.mark.parametrize("file", ["a3_fix_passwords.py", "b3_fix_logins.py"])
def test_the_programs_to_repair_are_broken(file, tmp_path):
    """The skeleton fails, and the reference prints what the text at the top promises."""
    broken, solved = run(ROOT, "5x_assessment", file, tmp_path), run(SOLUTIONS, "5x_assessment", file, tmp_path)
    text = (ROOT / COURSE / "5x_assessment" / file).read_text(encoding="utf-8")
    promised = re.search(r"It should print:\n\n(.*?)\n\n", text, re.S).group(1)
    assert solved.stdout.splitlines() == [line.strip() for line in promised.splitlines()]
    assert broken.stdout != solved.stdout


def test_python_examples_on_the_pages_compile():
    """Each ```python block can be typed as it stands. The one in 5v's part 3 belongs into a class, and is fine by itself too."""
    for lesson in sorted(p.name for p in (ROOT / COURSE).iterdir() if p.name[:2] in {f"5{c}" for c in "lmnopqrstuvwx"}):
        for code in re.findall(r"^```python\n(.*?)\n```$", page(lesson), re.S | re.M):
            if code.rstrip().endswith(":"):  # only the first line of a function
                code += "\n    pass"
            compile(code, lesson, "exec")
