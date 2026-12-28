"""`py check.py 0b --hint`: one more hint each time, the answer only after "yes", and it works for every question in the course."""
import json
import re
import shutil
from pathlib import Path

import pytest

import helpers
import hints

COURSE = Path(__file__).resolve().parent.parent
LESSON = "courses/course0-computerFoundations/0b_files_and_extensions"
REFERENCE = """# q1. How many files are there?
#hint q1: Count files only.
q1: 6 | six

# q2. To Windows, is it a document or a program? (document / program)
#hint q2: The idea, part 2: look at the end.
q2: program

# q3. Which app opens it?
#  a) Excel   b) Photos   c) a music player   d) a browser
#hint q3: The idea, part 1.
q3: a
"""


@pytest.fixture
def lesson(tmp_path, monkeypatch):
    """A small learner's folder and solutions folder with lesson 0b in it. Returns the learner's lesson folder."""
    root, solutions = tmp_path / "course", tmp_path / "solutions"
    for base in (root, solutions):
        (base / LESSON).mkdir(parents=True)
    shutil.copy(COURSE / LESSON / "README.md", root / LESSON)
    (solutions / LESSON / "answers.txt").write_text(REFERENCE, encoding="utf-8")
    (root / LESSON / "answers.txt").write_text(re.sub(r"#hint.*\n", "", re.sub(r"^(q\d): .*", r"\1: FILLMEIN", REFERENCE, flags=re.M)), encoding="utf-8")
    for module in (helpers, hints):
        monkeypatch.setattr(module, "ROOT", root)
        monkeypatch.setattr(module, "SOLUTIONS", solutions)
    monkeypatch.setattr("sys.stdout.reconfigure", lambda **_: None, raising=False)
    return root / LESSON


def fill(folder, **answers):
    path = folder / "answers.txt"
    text = path.read_text(encoding="utf-8")
    for key, value in answers.items():
        text = re.sub(rf"^{key}: .*", f"{key}: {value}", text, flags=re.M)
    path.write_text(text, encoding="utf-8")


def ask(capsys, monkeypatch, *args, typed=""):
    monkeypatch.setattr("builtins.input", lambda _: typed)
    assert hints.main(list(args)) == 0
    return capsys.readouterr().out


def test_layers_come_one_at_a_time(lesson, capsys, monkeypatch):
    first = ask(capsys, monkeypatch, "0b", "q3")
    assert "Hint 1 of 4" in first and "Hint 2" not in first
    second = ask(capsys, monkeypatch, "0b", "q3")
    assert "This is the part you need" in second and "**" not in second and "Hint 3" not in second
    third = ask(capsys, monkeypatch, "0b", "q3")
    assert "a) Excel" in third.split("Hint 3")[1] and len(re.findall(r"^  [a-d]\)", third.split("Hint 3")[1], re.M)) == 2
    assert "The answer:" not in ask(capsys, monkeypatch, "0b", "q3", typed="")
    assert "The answer: a) Excel" in ask(capsys, monkeypatch, "0b", "q3", typed="yes")
    state = json.loads((lesson.parents[2] / ".milo/state.json").read_text(encoding="utf-8"))
    assert state["hints"] == {"0b": {"answers.txt#q3": 4}}


def test_wrong_answers_come_first_and_right_ones_are_skipped(lesson, capsys, monkeypatch):
    fill(lesson, q1="6", q3="b")
    assert ask(capsys, monkeypatch, "0b").startswith("0b, q3")
    fill(lesson, q3="a")
    assert ask(capsys, monkeypatch, "0b").startswith("0b, q2 in answers.txt (no answer yet)")
    fill(lesson, q2="program")
    assert "No hint needed" in ask(capsys, monkeypatch, "0b")


def test_wrong_input_is_explained(lesson, capsys):
    for args, words in ([], "one lesson at a time"), (["9z"], "no hints for"), (["0b", "q9"], "no question"):
        assert hints.main(args) == 1
        assert words in capsys.readouterr().out


def test_a_damaged_state_file_is_left_alone(lesson, capsys):
    state = lesson.parents[2] / ".milo/state.json"
    state.parent.mkdir()
    state.write_text("{broken", encoding="utf-8")
    assert hints.main(["0b"]) == 1
    assert state.read_text(encoding="utf-8") == "{broken"


def test_an_assessment_never_gives_the_answer(lesson, capsys, monkeypatch):
    for base in (lesson, hints.SOLUTIONS / LESSON):
        (base / "answers.txt").rename(base / "quiz_a.txt")
    for _ in range(4):
        out = ask(capsys, monkeypatch, "0b", "q3", typed="yes")
    assert "Hint 2 of 2" in out and "Hint 3" not in out and "do version B" in out


def test_what_now_names_the_page_section(lesson):
    lines = hints.next_steps([{"id": "0b", "status": "FAIL"}, {"id": "0a", "status": "TODO"}])
    assert any("Common mistakes" in line and "0b_files" in line for line in lines) and any("--hint" in line for line in lines)
    assert hints.next_steps([{"id": "0b", "status": "PASS"}]) == []


@pytest.mark.skipif(helpers.SOLUTIONS is None, reason="needs the solutions repo")
def test_every_question_in_the_course_has_usable_hints():
    pages, checked = hints.lesson_pages(), 0
    for lesson, page in pages.items():
        for path in hints._question_files(page.parent):
            answers, nudges = helpers.read_answers(hints.SOLUTIONS / path.relative_to(hints.ROOT))
            texts = hints.question_texts(helpers.read_text_any(path))
            for key, accepted in answers.items():
                q = hints.Open(path, key, "empty", texts.get(key, key), accepted.split("|")[0].strip(), nudges.get(key, ""))
                where = f"{lesson} {path.name} {key}"
                assert q.nudge and "read \"" in hints.layer(q, 2, lesson, pages), where
                piece = hints.layer(q, 3, lesson, pages)
                assert "one of these two" not in piece or len(piece.splitlines()) == 3, f"{where}: {piece}"
                assert q.accepted in hints.layer(q, 4, lesson, pages), where
                if re.match(r"[a-h]$", q.accepted) and "letter" not in q.question:  # ("Write its letter": the choices are in another file)
                    assert hints.choices(q), f"{where}: the choices aren't recognized"
                checked += 1
    assert checked > 700
