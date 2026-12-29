"""The mixed lab, the checkpoint review, the harder daily reviews and mentor.py: the real commands on a small copy of the course."""
import json
import os
import random
import re
import subprocess
import sys
import tomllib
from datetime import date, timedelta
from pathlib import Path

import pytest

import helpers
import lab
import recall

ROOT = Path(__file__).resolve().parent.parent
TODAY = date.today()
COURSE0 = [f"0{c}" for c in "abcdefg"]
COURSE1 = [f"1{c}" for c in "abcdefgh"]
REFERENCE = """# {lesson}: answers

# q1. A question about {lesson}, for everybody?
#    a) wrong   b) right {lesson}   c) also wrong
#hint q1: The idea, part 1.
q1: b

# q2. Another question about {lesson}?
#    a) wrong again   b) right {lesson}
#hint q2: The idea, part 2.
q2: b | the second

# q3. Open notes.txt. What does it say about {lesson}? (yes / no)
#hint q3: The file.
q3: yes
"""


@pytest.fixture
def course(tmp_path):
    """course0 and course1 with their real pages, and made-up quizzes in .solutions. The assessments have the word SECRET in them."""
    (tmp_path / "grader").mkdir()
    names = ("review.py", "mentor.py", "curriculum.toml", "achievements.toml", "concepts.toml")
    for path in [ROOT / n for n in names] + [p for p in (ROOT / "grader").glob("*.py") if not p.name.startswith("test_")]:
        (tmp_path / path.relative_to(ROOT)).write_bytes(path.read_bytes())
    for page in ROOT.glob("courses/course[01]-*/*/README.md"):
        copy = tmp_path / page.relative_to(ROOT)
        copy.parent.mkdir(parents=True)
        copy.write_bytes(page.read_bytes())
        folder = tmp_path / ".solutions" / page.parent.relative_to(ROOT)
        folder.mkdir(parents=True)
        lesson = folder.name.split("_")[0]
        name, text = ("quiz_a.txt", REFERENCE.replace("everybody", "SECRET")) if "assessment" in folder.name else ("answers.txt", REFERENCE)
        (folder / name).write_text(text.replace("{lesson}", lesson), encoding="utf-8")
    return tmp_path


def play(folder, answers, *args, script="review.py", code=0):
    env = {k: v for k, v in os.environ.items() if not k.startswith("MILO_")}
    run = subprocess.run([sys.executable, folder / script, *args], input=answers, capture_output=True, text=True, encoding="utf-8", env=env)
    assert run.returncode == code and not run.stderr, run.stdout + run.stderr
    return run.stdout


def setup(folder, *lessons, **more):
    state = recall.empty_state()
    recall.record_passes(state, lessons, TODAY - timedelta(days=40))
    recall.save(recall.state_path(folder), state | more)


def saved(folder):
    return json.loads(recall.state_path(folder).read_text(encoding="utf-8"))


# ---------------------------------------------------------------- the weekly mixed lab
def test_mixed_lab_uses_every_finished_course(course):
    assert "Finish your first one" in play(course, "", "--mixed")
    setup(course, *COURSE0, *COURSE1)
    out = play(course, "zz\nb\n" + "b\n" * 9, "--mixed")
    assert "Type one of these: a, b" in out and "SECRET" not in out and "notes.txt" not in out and out.isascii()
    entry = saved(course)["labs"][0]
    assert (entry["kind"], entry["asked"], sum(total for _, total in entry["answers"].values())) == ("mixed", 10, 10)
    assert {i[0] for i in entry["answers"]} == {"0", "1"} and not {"0g", "1h"} & entry["answers"].keys()
    assert "Result: 10 of 10" in out and "worth rereading" not in out and "Side quests done" not in out
    assert "Mixed bag" in play(course, "", "--status")

    out = play(course, "?\n" + "b\n" * 9, "--mixed")
    assert "already did a mixed lab this week (10 of 10)" in out and "Result: 9 of 10" in out and "worth rereading: " in out
    assert not set(entry["questions"]) & set(saved(course)["labs"][1]["questions"])       # other questions, as long as there are any


def test_stopping_halfway_keeps_what_was_answered(course):
    setup(course, *COURSE0)
    assert "Nothing to save" in play(course, "q\n", "--mixed")
    assert saved(course)["labs"] == []
    assert "Result: 2 of 2 (stopped before question 3 of 10)" in play(course, "b\nb\n", "--mixed")  # the input ends: like Ctrl+C
    assert saved(course)["labs"][0]["asked"] == 10


def test_nothing_is_asked_without_the_solutions_folder(course):
    setup(course, *COURSE0)
    (course / ".solutions").rename(course / "elsewhere")
    assert "SETUP: the reference solutions folder is missing" in play(course, "", "--mixed", code=1)
    assert "SETUP" in play(course, "", "--checkpoint", "terminal", code=1)
    assert saved(course)["labs"] == []


# ---------------------------------------------------------------- before a checkpoint
def test_checkpoint_review_mixes_the_courses_before_it(course):
    assert "networking" in play(course, "", "--checkpoint")
    assert "no checkpoint called" in play(course, "", "--checkpoint", "nowhere", code=1)
    assert "nothing to review" in play(course, "", "--checkpoint", "setup")
    assert "None of the lessons" in play(course, "", "--checkpoint", "terminal")
    setup(course, *COURSE0, "1a", "1b", "1c")
    out = play(course, "b\n" * 10, "--checkpoint", "TERMINAL")
    assert "course1 isn't finished yet: 5 lesson(s) to go" in out and "Result: 10 of 10" in out and "SECRET" not in out
    assert re.search(r"course0 +5 of 5\n +course1 +5 of 5", out)
    entry = saved(course)["labs"][0]
    assert (entry["kind"], entry["checkpoint"]) == ("checkpoint", "terminal")
    assert "Checkpoint review: 10 of 10 right" in play(course, "q\n", "terminal", script="mentor.py")
    assert "(checkpoint terminal)" in play(course, "", "--status")


# ---------------------------------------------------------------- the daily review gets harder
def test_the_stage_goes_up_with_the_step_and_down_after_a_mistake():
    state = recall.empty_state()
    assert recall.stage(None) == "recall"
    stages = [recall.stage(recall.answer(state, "0b#1", "correct", TODAY)) for _ in range(7)]
    assert stages == ["recall", "recall", "explain", "explain", "quiz", "quiz", "quiz"]
    assert recall.stage(recall.answer(state, "0b#1", "wrong", TODAY)) == "recall"


def only_one_due(folder, review):
    """0b#1, a question about 0a, is due; the other questions about 0a aren't."""
    later = (TODAY + timedelta(days=9)).isoformat()
    setup(folder, "0a", reviews={q.id: review if q.id == "0b#1" else review | {"due": later} for q in recall.load_course(ROOT)[0] if q.source == "0a"})


@pytest.mark.parametrize("step, answers, words, result", [
    (2, "x\ny\n", "Did you have it?", "correct"),
    (3, "x\ny\n", "explain it to a colleague", "correct"),
    (5, "b\n", "Right!", "correct"),
    (5, "a\n", "Not this time. The answer: b) right 0a", "wrong"),
    (5, "h\nb\n", 'Reread "The idea"', "assisted")])
def test_each_kind_of_review(course, step, answers, words, result):
    old = {"step": step, "best": step, "due": TODAY.isoformat(), "last": "2026-01-01", "result": "correct", "misses": 0}
    only_one_due(course, old)
    out = play(course, answers)
    assert words in out and saved(course)["reviews"]["0b#1"]["result"] == result


def test_without_the_solutions_the_hardest_review_is_explaining(course):
    (course / ".solutions").rename(course / "elsewhere")
    old = {"step": 6, "best": 6, "due": "2026-01-01", "last": "2026-01-01", "result": "correct", "misses": 0}
    only_one_due(course, old)
    out = play(course, "x\ny\n")
    assert "explain it to a colleague" in out and saved(course)["reviews"]["0b#1"]["step"] == 7


# ---------------------------------------------------------------- which questions are used
def question(text, answer="b"):
    return lab.hints.Open(Path("quiz.txt"), "q1", "empty", text, answer, "")


@pytest.mark.parametrize("text, alone", [
    ("What does DNS do?\n   a) x   b) y", True),
    ("Private or public: 172.20.1.4", True),
    ("What does cd .. do?", False),                                    # no choices, so it can't be checked fairly
    ("Read certificates.txt. What is wrong?\n a) x   b) y", False),
    ("Certificate 2?\n a) x   b) y", False),
    ("So is mail 3 safe?\n a) x   b) y", False),
    ("What would have stopped this commit?\n a) x   b) y", False)])
def test_only_questions_that_stand_alone(text, alone):
    assert lab.stands_alone("0a", question(text, "private" if "Private" in text else "b")) == alone


def test_pick_spreads_over_courses_and_lessons_and_prefers_new_questions():
    def quizzes(lesson, count):
        return [lab.Quiz(lesson, lab.hints.Open(Path("quiz.txt"), f"q{n}", "empty", "?", "b", ""), frozenset("b")) for n in range(count)]
    pools = {"course0": quizzes("0a", 9) + quizzes("0b", 1), "course1": quizzes("1a", 2)}
    chosen = lab.pick(pools, 6, random.Random(1), set())
    lessons = [q.lesson for q in chosen]
    assert len(chosen) == len({q.id for q in chosen}) == 6 and lessons.count("1a") == 2 and lessons.count("0b") == 1
    seen = {q.id for q in quizzes("0a", 5)}
    assert not seen & {q.id for q in lab.pick(pools, 6, random.Random(1), seen)}
    assert len(lab.pick(pools, 99, random.Random(1), seen)) == 12


@pytest.mark.skipif(helpers.SOLUTIONS is None, reason="needs the solutions repo")
def test_the_real_courses_have_enough_questions():
    courses = tomllib.loads((ROOT / "curriculum.toml").read_text(encoding="utf-8"))["course"]
    pages = lab.hints.lesson_pages()
    found = lab.questions_of(pages)
    for quiz in (q for questions in found.values() for q in questions):
        assert not lab.hints.ASSESSMENT.search(quiz.open.file.name) and "#hint" not in quiz.open.question, quiz.id
        assert quiz.right(quiz.open.accepted) and quiz.open.accepted.lower() in [c.lower() for c in lab.hints.choices(quiz.open)], quiz.id
    for course in courses:
        if course["group"] == "core" and course["status"] == "ready":
            ids = [i["id"] for i in course["item"]]
            assert sum(len(found.get(i, [])) for i in ids) >= 5, f"{course['id']}: too few questions that make sense on their own"


# ---------------------------------------------------------------- mentor.py
def test_sign_off_and_export(course):
    setup(course, *COURSE0, *COURSE1, hints={"1c": {"answers.txt#q1": 2}},
          feedback=[{"lesson": "1f", "date": "2026-12-01", "version": "", "answers": {"stuck": "what PATH is"}}])
    assert "Nothing is signed off" in play(course, "", "--export", script="mentor.py")
    out = play(course, "2\n9\n3\n2\n1\nMore about PATH\n", "Terminal", script="mentor.py")
    assert "Lessons passed:    8 of 8" in out and "Hints used in:     1c" in out and "1f: what PATH is" in out
    assert "Type 1, 2 or 3." in out and "Worth another round later: communication" in out and out.isascii()
    signed = saved(course)["signoffs"][0]
    assert signed == {"for": "terminal", "date": TODAY.isoformat(), "note": "More about PATH",
                      "levels": {"reasoning": 2, "accuracy": 3, "safety": 2, "communication": 1}}
    out = play(course, "", "--export", script="mentor.py")
    assert "honor system" in out and "accuracy       3 of 3   right, and checked by themselves" in out and "note: More about PATH" in out
    assert f"signed off {TODAY}" in play(course, "", script="mentor.py")


def test_stopping_a_sign_off_saves_nothing(course):
    setup(course, "0a")
    assert "Nothing was saved" in play(course, "2\nq\n", "terminal", script="mentor.py")
    assert "Nothing was saved" in play(course, "2\n", "1a", script="mentor.py")
    assert "no checkpoint or lesson" in play(course, "", "9zz", script="mentor.py", code=1)
    assert saved(course)["signoffs"] == []


def test_the_mentor_guide_covers_every_checkpoint():
    guide = (ROOT / "docs/MENTOR-GUIDE.md").read_text(encoding="utf-8")
    for checkpoint in tomllib.loads((ROOT / "curriculum.toml").read_text(encoding="utf-8"))["checkpoint"]:
        assert f"`{checkpoint['id']}`" in guide, checkpoint["id"]
