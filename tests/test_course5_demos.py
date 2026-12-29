"""course5, first half: what a page shows is what Python prints, the guided labs work, and the grader's messages help."""
import doctest
import re
import subprocess
import sys
from pathlib import Path

import pytest

from more_examples import without_more_examples

import hints
from helpers import SOLUTIONS, read_text_any
from report import question_texts
from screen import compare, play

COURSE = Path(__file__).resolve().parents[1] / "courses/course5-pythonFromZero"
LESSONS = sorted(p.name for p in COURSE.iterdir() if p.is_dir() and "5a" <= p.name[:2] <= "5k")
TYPED = {"5e": ["Ada", "ACME"], "5f": ["500", "12.5"], "5k": ["red"]}   # what somebody types while guided.py runs


def fences(folder):
    """The page's code blocks as (language, text, typed), where typed comes from a comment  <!-- typed: a | b -->  above it."""
    typed = []
    text = without_more_examples((COURSE / folder / "README.md").read_text(encoding="utf-8"))
    for found in re.finditer(r"<!-- typed: (.*?) -->|^```(\w*)\n(.*?)^```$", text, re.M | re.S):
        if found[1] is not None:
            typed = found[1].split(" | ")
        else:
            yield found[2], found[3], typed


def test_all_lessons_are_here():
    assert [name[:2] for name in LESSONS] == ["5" + letter for letter in "abcdefghijk"]


@pytest.mark.parametrize("folder", LESSONS)
def test_the_page_shows_what_python_prints(folder, tmp_path):
    code, typed, shown, demo = None, [], 0, False
    for language, text, answers in fences(folder):
        if language == "python" and ">>>" in text:
            test = doctest.DocTestParser().get_doctest(text, {}, folder, folder, 0)
            result = doctest.DocTestRunner(optionflags=doctest.ELLIPSIS, verbose=False).run(test)
            assert result.failed == 0 and result.attempted, text
        elif language == "python":
            code, typed = text, []
            demo = demo or text == (COURSE / folder / "demo.py").read_text(encoding="utf-8")
        elif language == "text":
            file = tmp_path / "shown.py"
            file.write_text(code, encoding="utf-8")
            seen = play(file, answers)
            assert not seen.problem and seen.screen == text, code
            shown += 1
        else:
            continue
    assert demo, "the page doesn't show demo.py as it is"
    assert shown >= 3


def run_guided(root, folder):
    typed = "".join(line + "\n" for line in TYPED.get(folder[:2], []))
    return subprocess.run([sys.executable, "guided.py"], cwd=root / "courses/course5-pythonFromZero" / folder, input=typed,
                          capture_output=True, text=True, encoding="utf-8", timeout=30)


@pytest.mark.parametrize("folder", LESSONS)
def test_guided(folder):
    if "FILLMEIN" in (COURSE / folder / "guided.py").read_text(encoding="utf-8"):
        fresh = run_guided(COURSE.parents[1], folder)
        assert fresh.returncode == 0 and not fresh.stderr, fresh.stderr
        assert "[not yet] step 1" in fresh.stdout and "[ok]" not in fresh.stdout and "All done." not in fresh.stdout
    if SOLUTIONS is None:
        pytest.skip("the finished version is in the solutions repo")
    solved = run_guided(SOLUTIONS, folder)
    assert solved.stdout.endswith("All done.\n") and not solved.stderr, solved.stdout + solved.stderr


def test_everything_that_is_printed_is_ascii():
    for file in COURSE.glob("5[a-k]_*/*.py"):
        assert file.read_text(encoding="utf-8").isascii(), file


def test_what_does_this_print_has_no_choices():
    """The hints would take a (...) in a program for choices."""
    asked = 0
    for folder in LESSONS:
        path = COURSE / folder / "quiz.txt"
        for key, question in question_texts(read_text_any(path)).items():
            if "What does this print?" in question and SOLUTIONS:
                answer = hints.read_answers(SOLUTIONS / path.relative_to(COURSE.parents[1]))[0][key].split("|")[0].strip()
                assert hints.choices(hints.Open(path, key, "empty", question, answer, "")) == {}, question
                asked += 1
    assert asked > 25 or SOLUTIONS is None


# ---------- grader/screen.py ----------
def seen(tmp_path, code, typed=(), values=None, **how):
    file = tmp_path / "exercise.py"
    file.write_text(code, encoding="utf-8")
    return play(file, typed, values, **how)


def test_questions_are_told_apart_from_output(tmp_path):
    result = seen(tmp_path, 'name = input("Name? ")\nprint("Hello,", name)\n', ["Kim"])
    assert (result.screen, result.lines, result.problem) == ("Name? Kim\nHello, Kim\n", ["Hello, Kim"], "")


@pytest.mark.parametrize("code,typed,values,words", [
    ("x = 1\n\nprint(y)\n", [], {}, "in line 3: NameError"),
    ("print('a)\n", [], {}, "in line 1: SyntaxError"),
    ("while True:\n    print('again and again')\n", [], {}, "a loop that never stops"),
    ("input()\ninput()\n", ["a"], {}, "it should ask 1 time here"),
    ("print(3)\n", [], {"limit": 5}, "the line that gives limit its value is gone"),
])
def test_problems_are_explained(tmp_path, code, typed, values, words):
    assert words in seen(tmp_path, code, typed, values).problem


def test_a_silent_endless_loop_is_stopped(tmp_path):
    assert "never stops" in seen(tmp_path, "while True:\n    pass\n", timeout=1).problem


def test_values_are_changed_only_once(tmp_path):
    assert seen(tmp_path, "n = 1\nprint(n)\nn = n + 1\nprint(n)\n", values={"n": 40}).lines == ["40", "41"]


@pytest.mark.parametrize("got,words", [
    ([], "prints nothing"), (["One", "two"], "Almost"), (["one", "", "two"], "line 2 should be 'two'"), (["one"], "line 2 is missing"),
    (["one", "two", "three?"], "extra line"), (["one", "two"], ""),
])
def test_the_first_difference(got, words):
    assert words in compare(["one", "two"], got) and bool(words) == bool(compare(["one", "two"], got))
