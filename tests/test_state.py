"""The state file: older versions, lessons that got a new id, and that nothing is lost on the way."""
import json
from datetime import date

import pytest

import game
import recall
import skills

NEW = {"p1a": "5b", "p1b": "5p", "p1e": "5p"}
OLD_FILE = {
    "schema": 1,
    "lessons": {"0a": {"passed": "2026-12-01"}, "p1a": {"passed": "2026-12-02"}, "p1b": {"passed": "2026-12-03"}, "p1e": {"passed": "2026-12-04"}},
    "reviews": {"p1a#1": {"step": 3, "best": 4, "due": "2026-12-20", "last": "2026-12-13", "result": "correct", "misses": 1},
                "p1b#1": {"step": 1, "best": 3, "due": "2026-12-20", "last": "2026-12-19", "result": "wrong", "misses": 2},
                "p1e#1": {"step": 5, "best": 5, "due": "2027-01-20", "last": "2026-12-18", "result": "correct", "misses": 0}},
    "hints": {"p1b": {"quiz.txt#q1": 2}, "p1e": {"quiz.txt#q1": 3, "quiz.txt#q2": 1}},
    "feedback": [{"lesson": "p1a", "date": "2026-12-02", "version": "", "answers": {"clarity": "clear"}}],
}
CURRICULUM = """
[[course]]
id = "course5"
{old}
  [[course.item]]
  id = "5b"
  was = ["p1a"]
  minutes = [10, 40]
  [[course.item]]
  id = "5p"
  was = ["p1b", "p1e"]
  minutes = [10, 50]
"""


@pytest.fixture
def moved(tmp_path, monkeypatch):
    """A state file of schema 1, in a course where p1a, p1b and p1e have become 5b and 5p."""
    (tmp_path / "curriculum.toml").write_text(CURRICULUM.format(old=""), encoding="utf-8")
    (tmp_path / "achievements.toml").write_bytes((game.ROOT / "achievements.toml").read_bytes())
    monkeypatch.setattr(recall, "CURRICULUM", tmp_path / "curriculum.toml")
    monkeypatch.setattr(game, "ROOT", tmp_path)
    path = recall.state_path(tmp_path)
    path.parent.mkdir()
    path.write_text(json.dumps(OLD_FILE), encoding="utf-8")
    return path


def test_everything_moves_to_the_new_id(moved):
    state = recall.load(moved)
    assert state["schema"] == recall.SCHEMA and state.keys() == recall.empty_state().keys()
    assert set(state["lessons"]) == {"0a"} and state["renamed"] == {i: OLD_FILE["lessons"][i] for i in NEW}
    assert state["reviews"]["5b#1"] == OLD_FILE["reviews"]["p1a#1"]
    # two histories of one question: the newest answer counts for the schedule, the best step and the misses are kept
    merged = state["reviews"]["5p#1"]
    assert (merged["step"], merged["result"], merged["best"], merged["misses"], merged["merged"]) == (1, "wrong", 5, 2, 3)
    assert state["hints"] == {"5p": {"quiz.txt#q1": 3, "quiz.txt#q2": 1}}
    assert (state["feedback"][0]["lesson"], state["feedback"][0]["was"]) == ("5b", "p1a")


def test_an_old_pass_keeps_its_xp_but_the_new_lesson_is_still_open(moved):
    state = recall.load(moved)
    assert recall.done_before(state) == {"5b": ["p1a"], "5p": ["p1b", "p1e"]}
    assert game.done_before(state)["5p"] == "5p (then p1b and p1e)"
    now = game.standing_of(state).xp
    assert now == 3 * 30 + 2 * (4 + 3 + 5)                       # what it was before the move
    recall.record_passes(state, ["5b"], date(2027, 1, 1))
    assert game.standing_of(state).xp == now + 10                # 5b gives 40, and 30 of it was there already
    recall.record_passes(state, ["5p"], date(2027, 1, 1))
    assert game.standing_of(state).xp == now + 10                # p1b and p1e together gave more than 5p does
    assert recall.done_before(state) == {}


def test_the_level_of_an_idea_survives_an_old_id_in_concepts_toml(moved, tmp_path, monkeypatch):
    (tmp_path / "concepts.toml").write_text('[[concept]]\nid = "lists"\nidea = "Lists"\ntaught = ["p1b"]\nreturns = ["p1a", "gone"]\n', encoding="utf-8")
    monkeypatch.setattr(skills, "ROOT", tmp_path)
    state = recall.load(moved)
    assert skills.skills(state, []) == [skills.Skill("lists", "Lists", 0, "course5")]   # an old pass isn't a pass of the new lesson
    recall.record_passes(state, ["5b", "5p"], date(2027, 1, 1))
    assert skills.skills(state, [])[0].level == 3


def test_old_reviews_go_on(moved):
    state = recall.load(moved)
    questions = [recall.Question("5b#1", "5b", "t", "p", "q", "a"), recall.Question("5b#2", "5b", "t", "p", "q", "a")]
    assert [q.id for q in recall.due_questions(questions, {}, state, date(2026, 12, 20))] == ["5b#1"]  # the new question waits for the pass
    assert recall.answer(state, "5p#1", "correct", date(2026, 12, 20))["merged"] == 3


def test_loading_writes_nothing_and_saving_keeps_the_old_file(moved):
    before = moved.read_bytes()
    state = recall.load(moved)
    assert moved.read_bytes() == before
    recall.save(moved, state)
    assert (moved.parent / "state-schema1.json").read_bytes() == before
    assert recall.load(moved) == state                           # doing it again changes nothing
    recall.save(moved, state)
    assert (moved.parent / "state-schema1.json").read_bytes() == before


def test_an_id_that_still_exists_has_not_moved(moved):
    recall.CURRICULUM.write_text(CURRICULUM.format(old='[[course.item]]\nid = "p1a"\n'), encoding="utf-8")
    state = recall.load(moved)
    assert "p1a" in state["lessons"] and "p1a#1" in state["reviews"] and set(state["renamed"]) == {"p1b", "p1e"}


def test_old_and_new_both_passed(moved):
    both = OLD_FILE | {"lessons": OLD_FILE["lessons"] | {"5b": {"passed": "2026-12-20"}},
                       "reviews": {"p1a#1": OLD_FILE["reviews"]["p1a#1"], "5b#1": OLD_FILE["reviews"]["p1e#1"]}}
    moved.write_text(json.dumps(both), encoding="utf-8")
    state = recall.load(moved)
    assert state["lessons"]["5b"] == {"passed": "2026-12-20"} and state["renamed"]["p1a"] == {"passed": "2026-12-02"}
    assert (state["reviews"]["5b#1"]["step"], state["reviews"]["5b#1"]["best"]) == (5, 5)
    assert "5b" not in recall.done_before(state)


def test_labs_and_signoffs_move_too(moved):
    state = recall.empty_state()
    state["labs"] = [{"kind": "mixed", "date": "2027-01-01", "asked": 3, "answers": {"p1b": [1, 1], "p1e": [0, 2]}, "questions": []}]
    state["signoffs"] = [{"for": "p1a", "date": "2027-01-01", "levels": {"reasoning": 2}}]
    recall.save(moved, state)
    state = recall.load(moved)
    assert state["labs"][0]["answers"] == {"5p": [1, 3]} and state["signoffs"][0]["for"] == "5b"


@pytest.mark.parametrize("damage", [{"labs": [{"kind": "mixed"}]}, {"signoffs": [{"for": "0a", "date": "2027-01-01", "levels": {"safety": "high"}}]},
                                    {"renamed": {"p1a": {}}}, {"schema": 0}, {"schema": "new"}])
def test_damage_is_reported_and_the_file_is_left_alone(moved, damage):
    moved.write_text(json.dumps(recall.empty_state() | damage), encoding="utf-8")
    before = moved.read_bytes()
    with pytest.raises(recall.StateError):
        recall.load(moved)
    assert moved.read_bytes() == before
