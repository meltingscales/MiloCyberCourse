"""Tests of the course's own tools (not of the learner's work). Run: python3 -m pytest tests"""
import json
import subprocess
import sys
import tomllib
from datetime import date, timedelta
from pathlib import Path

import pytest

from more_examples import without_more_examples

import recall

ROOT = Path(__file__).resolve().parent.parent
DAY = date(2027, 12, 30)  # the intervals cross a year end and a leap day


def question(qid="0b#1", source="0a"):
    return recall.Question(qid, source, "title", "page", "question?", "answer")


def passed(*lessons, on=DAY):
    state = recall.empty_state()
    recall.record_passes(state, lessons, on)
    return state


def due(state, today, questions=None):
    return [q.id for q in recall.due_questions(questions or [question()], {}, state, today)]


def test_nothing_before_the_lesson_passes_then_due_the_same_day():
    assert due(recall.empty_state(), DAY) == []
    assert due(passed("0a"), DAY) == ["0b#1"]


def test_correct_answers_walk_up_the_intervals():
    state, today = passed("0a"), DAY
    for expected in (1, 3, 7, 14, 30, 60, 90, 90):
        recall.answer(state, "0b#1", "correct", today)
        assert due(state, today + timedelta(days=expected - 1)) == []
        today += timedelta(days=expected)
        assert due(state, today) == ["0b#1"]


@pytest.mark.parametrize("result, step", [("correct", 5), ("partial", 3), ("assisted", 3), ("wrong", 1)])
def test_each_result_from_step_four(result, step):
    state = passed("0a")
    for _ in range(4):
        recall.answer(state, "0b#1", "correct", DAY)
    assert recall.answer(state, "0b#1", result, DAY)["step"] == step


def test_repeated_failures_stay_at_one_day_and_come_first():
    state = passed("0a")
    for _ in range(5):
        review = recall.answer(state, "0c#1", "wrong", DAY)
    recall.answer(state, "0b#1", "partial", DAY)
    assert (review["step"], review["misses"]) == (1, 5)
    assert due(state, DAY + timedelta(days=1), [question("0b#1"), question("0c#1")]) == ["0c#1", "0b#1"]


def test_a_long_break_is_capped_and_resets_nothing():
    questions = [question(f"0b#{n}") for n in range(40)]
    state = passed("0a")
    for q in questions:
        recall.answer(state, q.id, "correct", DAY)
    later = DAY + timedelta(days=200)
    assert len(due(state, later, questions)) == 40
    assert recall.left_today(state, later) == recall.DAILY
    assert recall.answer(state, "0b#0", "correct", later)["step"] == 2
    assert recall.left_today(state, later) == recall.DAILY - 1


def test_forgetting_later_keeps_the_best_step():
    state = passed("0a")
    for _ in range(6):
        recall.answer(state, "0b#1", "correct", DAY)
    review = recall.answer(state, "0b#1", "wrong", DAY)
    assert (review["step"], review["best"]) == (1, 6)


def test_lessons_that_more_builds_on_come_first():
    questions = [question("0b#1", "0a"), question("0c#1", "0b")]
    ranked = recall.due_questions(questions, {"0a": 0, "0b": 9}, passed("0a", "0b"), DAY)
    assert [q.id for q in ranked] == ["0c#1", "0b#1"]


def test_only_the_first_pass_counts():
    state = passed("0a")
    assert not recall.record_passes(state, ["0a"], DAY + timedelta(days=9))
    assert state["lessons"]["0a"]["passed"] == DAY.isoformat()


def test_save_and_load(tmp_path):
    path = recall.state_path(tmp_path)
    assert recall.load(path) == recall.empty_state()
    state = passed("0a")
    recall.answer(state, "0b#1", "wrong", DAY)
    recall.save(path, state)
    assert recall.load(path) == state
    assert [p.name for p in path.parent.iterdir()] == ["state.json"]


@pytest.mark.parametrize("content", ["", "[]", "{}", '{"schema": 99}', '{"schema": 1, "lessons": {"0a": {"passed": "soon"}}, "reviews": {}}'])
def test_a_bad_state_file_is_reported_and_kept(tmp_path, content):
    path = tmp_path / "state.json"
    path.write_text(content)
    with pytest.raises(recall.StateError):
        recall.load(path)
    assert path.read_text() == content


def test_every_remember_question_in_the_course_is_found():
    questions, dependents = recall.load_course(ROOT)
    hosts = [q.id.split("#")[0] for q in questions]
    pages = [p for p in ROOT.glob("courses/*/*/README.md") if "## Remember?" in p.read_text(encoding="utf-8")]
    assert len(set(hosts)) == len(pages)
    courses = tomllib.loads((ROOT / "curriculum.toml").read_text(encoding="utf-8"))["course"]
    for lesson, folder in [(i["id"], c["folder"]) for c in courses for i in c.get("item", [])]:
        page = recall.lesson_page(ROOT, folder, lesson)  # trackA's lesson A2a is in 2a_gates
        if page in pages:
            assert hosts.count(lesson) == without_more_examples(page.read_text(encoding="utf-8")).count("<summary>Answer</summary>"), page
    for q in questions:
        assert q.text and q.answer and "<" not in q.text.replace("<name>", ""), q
    assert dependents["0a"] > dependents["0f"]


def play(folder: Path, answers: str, *args) -> str:
    run = subprocess.run([sys.executable, folder / "review.py", *args], input=answers, capture_output=True, text=True, encoding="utf-8")
    assert run.returncode == 0 and not run.stderr, run.stdout + run.stderr
    return run.stdout


def test_review_command(tmp_path):
    """The real command on a small copy of the course, with a hint, a wrong answer and stopping halfway."""
    (tmp_path / "grader").mkdir()
    for name in ("review.py", "grader/recall.py", "grader/game.py", "grader/skills.py", "curriculum.toml", "achievements.toml", "concepts.toml"):
        (tmp_path / name).write_bytes((ROOT / name).read_bytes())
    for page in ROOT.glob("courses/course0*/0*/README.md"):
        copy = tmp_path / page.relative_to(ROOT)
        copy.parent.mkdir(parents=True)
        copy.write_bytes(page.read_bytes())
    path = recall.state_path(tmp_path)

    assert "Nothing to review yet" in play(tmp_path, "")
    state = recall.empty_state()
    recall.record_passes(state, ["0a", "0b", "0c", "0d"], date.today())
    recall.save(path, state)

    out = play(tmp_path, "my answer\ny\nh\nmy answer\ny\nno idea\nwhat?\nn\nq\n")
    assert "The rest will wait" in out and "+2 XP" in out  # only the unaided one counts
    assert sorted(r["result"] for r in recall.load(path)["reviews"].values()) == ["assisted", "correct", "wrong"]
    assert "Worth rereading" in play(tmp_path, "", "--status")

    play(tmp_path, "", "--backup", str(tmp_path / "copy.json"))
    before = json.loads(path.read_text())
    path.unlink()
    play(tmp_path, "", "--restore", str(tmp_path / "copy.json"))
    assert json.loads(path.read_text()) == before
