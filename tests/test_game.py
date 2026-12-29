"""Tests of XP, badges, the skill tree and the "My answers" page."""
import sys
import tomllib
from datetime import date
from pathlib import Path

import game
import helpers
import recall
import report
import skills

ROOT = Path(__file__).resolve().parent.parent
COURSES = tomllib.loads((ROOT / "curriculum.toml").read_text(encoding="utf-8"))["course"]


def lessons(course):
    return {i["id"] for c in COURSES if c["id"] == course for i in c["item"]}


def titles(standing):
    return {a["id"] for a in standing.badges}


def flat(branches):
    return {b.id: b for top in branches for b in [top, *flat(top.children).values()]}


def test_a_new_learner_starts_at_zero():
    now = game.standing(set(), {})
    assert (now.xp, now.level, now.badges) == (0, "Beginner", [])


def test_lessons_give_xp_and_badges_and_unknown_ids_give_nothing():
    now = game.standing({"0b", "0d", "gone"}, {})
    assert now.xp == 30 + 30
    assert titles(now) == {"first-step", "not-fooled"}
    assert "solid-ground" in titles(game.standing(lessons("course0"), {}))


def test_free_examples_give_nothing(monkeypatch):
    curriculum = {"course": [{"id": "x", "item": [{"id": "x1", "xp": 0}, {"id": "x2"}]}]}  # a lesson with xp = 0 passes untouched
    real = game._toml
    monkeypatch.setattr(game, "_toml", lambda name: curriculum if name == "curriculum.toml" else real(name))
    assert (game.standing({"x1"}, {}).xp, titles(game.standing({"x1"}, {}))) == (0, set())


def test_reviews_add_xp_by_the_best_step_ever_reached():
    review = {"best": 6}
    assert game.standing(set(), {"0b#1": review}).xp == 12
    assert "it-stuck" in titles(game.standing(set(), {f"0b#{n}": review for n in range(5)}))
    assert "it-stuck" not in titles(game.standing(set(), {f"0b#{n}": {"best": 5} for n in range(5)}))


def test_everything_done_reaches_the_top_level():
    now = game.standing({i["id"] for c in COURSES for i in c.get("item", [])}, {f"q{n}": {"best": 7} for n in range(40)})
    assert now.next_level is None and not now.to_earn
    assert game.standing_lines(now)


def test_skill_tree_opens_step_by_step():
    tree = flat(game.skill_tree(set()))
    ideas = {c["id"] for c in COURSES if game.is_idea(c)}     # planned tracks without lessons stay out
    assert set(tree) == {c["id"] for c in COURSES if c["group"] != "parked"} - ideas
    assert [tree[i].state for i in ("course0", "course1", "trackF")] == ["open", "locked", "locked"]
    assert {i for i, b in tree.items() if b.state == "planned"} == {c["id"] for c in COURSES if c["status"] == "planned"} - ideas
    tree = flat(game.skill_tree(lessons("course0") | lessons("course1")))
    assert [tree[i].state for i in ("course0", "course1", "trackF")] == ["done", "done", "open"]


def test_a_lesson_added_later_takes_nothing_away():
    added = {i["id"]: i["added_after"] for c in COURSES for i in c.get("item", []) if "added_after" in i}
    assert added["2l"] == added["2m"] == "2k" and added["3o"] == "3n"
    before = (lessons("course0") | lessons("course1") | lessons("course2") | lessons("course3")) - added.keys()  # finished before the lessons existed
    assert {"connected", "defender"} <= titles(game.standing(before, {}))
    tree = flat(game.skill_tree(before))
    assert (tree["course2"].state, tree["course3"].state, tree["course6"].state) == ("done", "done", "open")
    # somebody who hasn't passed the assessment yet needs them all, and the assessment itself doesn't ask for them
    assert "connected" not in titles(game.standing(before - {"2k"}, {})) and "connected" in titles(game.standing(lessons("course2"), {}))
    tree = flat(game.skill_tree(lessons("course0") | lessons("course1") | {"2a"}))
    assert (tree["course2"].done, tree["course2"].total) == (1, len(lessons("course2")))


def test_only_what_is_new_is_announced():
    before, now = game.standing({"0b"}, {}), game.standing({"0b", "0d"}, {})
    text = "\n".join(game.standing_lines(now, before))
    assert "+30 XP" in text and "New badge: Not fooled" in text and "New badge: First step" not in text
    assert "New" not in "\n".join(game.standing_lines(now, now))


def test_question_text_is_the_comment_above_the_answer():
    text = "# header\n\n# q1. What?\n#    a) this\nq1: a\n\n# Q2: which command?\nCLONE = 'x'\n"
    assert report.question_texts(text) == {"q1": "What?\n   a) this", "clone": "Q2: which command?"}


def test_page_escapes_answers_and_hides_untouched_lessons(tmp_path, monkeypatch):
    monkeypatch.setattr(report, "learner", lambda rel: tmp_path / rel)
    (tmp_path / "a.txt").write_text("# q1. <b>One</b>?\nq1: x\n# q2. Two?\nq2: \n", encoding="utf-8")
    monkeypatch.setitem(helpers.GRADED, "a.txt", [helpers.Answer("q1", "<script>alert(1)</script>", "wrong", "try <this>"),
                                                  helpers.Answer("q2", "", "empty")])
    monkeypatch.setitem(helpers.GRADED, "b.txt", [helpers.Answer("q1", "", "empty")])
    page = report.render([{"id": "0a", "title": "A & B", "files": ["a.txt"]}, {"id": "0b", "title": "Untouched", "files": ["b.txt"]}],
                         {"0a"}, game.standing({"0a"}, {}))
    assert "<script" not in page and "&lt;script&gt;" in page and "<b>One" not in page and "try &lt;this&gt;" in page and "A &amp; B" in page
    assert "Untouched" not in page
    assert "1 question(s) answered, 0 right" in page and "not answered yet" in page
    assert "First step" in page and "course0" in page


def test_page_shows_how_far_the_ideas_have_come():
    state = recall.empty_state()
    recall.record_passes(state, ["0b", "1d"], date(2027, 1, 4))
    page = report.render([], {"0b", "1d"}, game.standing_of(state), skills.skills(state, []))
    assert "Files, extensions and real file types: <strong>Application</strong>" in page and "Not yet" not in page
    assert "started here" not in report.render([], {"0b"}, game.standing({"0b"}, {}))  # on GitHub, where only the lessons are known
