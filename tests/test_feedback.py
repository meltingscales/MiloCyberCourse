"""Tests of feedback.py: the real command, on a small copy of the course."""
import subprocess
import sys
from datetime import date
from pathlib import Path

import pytest

import recall

ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture
def course(tmp_path):
    (tmp_path / "grader").mkdir()
    for name in ("feedback.py", "grader/recall.py", "curriculum.toml"):
        (tmp_path / name).write_bytes((ROOT / name).read_bytes())
    return tmp_path


def play(folder, answers, *args, code=0):
    run = subprocess.run([sys.executable, folder / "feedback.py", *args], input=answers, capture_output=True, text=True, encoding="utf-8")
    assert run.returncode == code and not run.stderr, run.stdout + run.stderr
    return run.stdout


def saved(folder):
    return recall.load(recall.state_path(folder)).get("feedback", [])


def test_all_six_answers_are_saved_and_exported_and_reviews_are_kept(course):
    path = recall.state_path(course)
    state = recall.empty_state()
    recall.record_passes(state, ["0a"], date.today())
    recall.save(path, state)
    out = play(course, "2\n3\n4, 1 4\nstep 2\na picture\n9\n2\n", "0A")  # 9 isn't an option, so it asks again
    assert "Type a number from 1 to 4." in out and "Thank you" in out
    assert saved(course)[0]["lesson"] == "0a"
    assert saved(course)[0]["answers"] == {
        "clarity": "unclear", "difficulty": "challenging but manageable", "challenges": ["words I didn't know", "unclear instructions"],
        "stuck": "step 2", "help": "a picture", "independent": "yes, with hints"}
    assert recall.load(path)["lessons"] == state["lessons"]
    text = play(course, "", "--export")
    assert "0a: " in text and "Where did you get stuck? step 2" in text and "words I didn't know; unclear instructions" in text


def test_skipping_everything_saves_nothing(course):
    assert "Nothing to save" in play(course, "\n" * 6, "0a")
    assert saved(course) == []
    assert "No feedback yet" in play(course, "", "--export")


def test_stopping_early_keeps_the_answers_so_far(course):
    play(course, "5\nq\n", "0b")
    play(course, "1\n", "0b")  # the input just ends, like closing the terminal
    assert [e["answers"] for e in saved(course)] == [{"clarity": "very clear"}, {"clarity": "very confusing"}]


def test_unknown_lesson_and_damaged_file(course):
    assert "no lesson called" in play(course, "", "zz", code=1)
    path = recall.state_path(course)
    path.parent.mkdir()
    path.write_text("{broken")
    assert "can't be read" in play(course, "", "0a", code=1)
    assert path.read_text() == "{broken"
