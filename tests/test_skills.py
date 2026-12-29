"""The level of each idea, side quests, and that concepts.toml and the concept map agree."""
import sys
from datetime import date, timedelta
from pathlib import Path

import pytest

import game
import recall
import skills

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import check_lists  # noqa: E402

DAY = date(2027, 1, 4)
PORTS = recall.Question("2f#1", "2e", "Ports", "page", "?", "!")   # the row "Ports and listening programs": 2e, then 2h, 2j, ...
GOOD = {"reasoning": 2, "accuracy": 3, "safety": 2, "communication": 2}


def learner(*lessons):
    state = recall.empty_state()
    recall.record_passes(state, lessons, DAY)
    return state


def ports(state):
    return skills.LEVELS[next(s.level for s in skills.skills(state, [PORTS]) if s.id == "ports")]


def test_a_level_needs_its_evidence():
    state = learner()
    assert ports(state) == "Not yet"
    recall.record_passes(state, ["2e"], DAY)
    assert ports(state) == "Recognition"
    recall.answer(state, "2f#1", "correct", DAY)
    assert ports(state) == "Recognition"          # the same day proves nothing about tomorrow
    recall.answer(state, "2f#1", "correct", DAY + timedelta(days=1))
    assert ports(state) == "Recall"
    state["hints"] = {"2h": {"answers.txt#q1": 1}}
    recall.record_passes(state, ["2h"], DAY)
    assert ports(state) == "Recall"               # used again, but with a hint
    recall.record_passes(state, ["2j"], DAY)
    assert ports(state) == "Application"


@pytest.mark.parametrize("target, levels, expected", [
    ("2j", GOOD, "Transfer"), ("2k", GOOD, "Transfer"), ("networking", GOOD, "Transfer"),    # the project, the assessment, the checkpoint
    ("terminal", GOOD, "Application"), ("2j", GOOD | {"safety": 1}, "Application")])
def test_a_signoff_is_the_last_step(target, levels, expected):
    state = learner("2e", "2h", "2j")
    state["signoffs"].append({"for": target, "date": "2027-01-04", "levels": levels})
    assert ports(state) == expected


def test_a_signoff_alone_proves_nothing_and_later_ones_take_nothing_away():
    state = learner("2e")
    state["signoffs"].append({"for": "networking", "date": "2027-01-04", "levels": GOOD})
    assert ports(state) == "Recognition"
    recall.record_passes(state, ["2h"], DAY)
    state["signoffs"].append({"for": "networking", "date": "2027-02-04", "levels": dict.fromkeys(GOOD, 1)})
    assert ports(state) == "Transfer"


def test_lines_are_plain_and_empty_at_the_start():
    assert skills.lines(learner(), []) == []
    text = "\n".join(skills.lines(learner("0a", "0b", "0d", "0f", "1e", "1f"), []))
    assert "Application" in text and text.isascii() and max(map(len, text.splitlines())) <= 100


def test_concepts_and_the_concept_map_agree():
    assert check_lists.check_concepts(ROOT) == [], "after changing docs/CONCEPT-MAP.md, run: python3 scripts/check_lists.py --write"


# ---------------------------------------------------------------- side quests
def suggested(state):
    """Every suggestion of the next weeks: one at a time."""
    found = [game.quests(state, DAY + timedelta(weeks=n))[1] for n in range(12)]
    return {q["id"] for q in found if q}


def done(state):
    return {q["id"] for q in game.quests(state, DAY)[0]}


def test_no_quest_before_the_first_lesson_then_one_at_a_time():
    assert game.quest_lines(learner(), DAY, with_done=True) == []
    state = learner("0a")
    assert suggested(state) == {"tell-us"} and len(game.quest_lines(state, DAY)) == 1
    state["feedback"].append({"lesson": "0a"})
    assert done(state) == {"tell-us"} and suggested(state) == set()


def test_quests_count_what_really_happened():
    course0 = [f"0{c}" for c in "abcdefg"]
    state = learner(*course0, "1a", "1b", "1c")
    assert "on-my-own" in done(state)
    state["hints"] = {"0b": {"answers.txt#q1": 1}}
    assert "on-my-own" not in done(state)
    lab = {"kind": "mixed", "date": "2027-01-04", "asked": 10, "answers": {"0a": [1, 4]}, "questions": []}
    state["labs"] = [lab]
    assert "mixed-bag" not in done(state)                                       # stopped halfway
    state["labs"] = [lab | {"answers": {"0a": [1, 10]}}]
    assert "mixed-bag" in done(state)                                           # finishing counts, not the score
    recall.record_passes(state, ["F1"], DAY)
    assert "side-road" in done(state)


def test_quests_are_complete():
    assert check_lists.check_quests(ROOT) == []
    assert set(game.QUEST_KINDS) == check_lists.QUEST_KINDS


# ---------------------------------------------------------------- scripts/check_lists.py
CURRICULUM = """
[[course]]
id = "course0"
folder = "course0-first"
status = "ready"
[[course.item]]
id = "0a"
[[course.item]]
id = "0b"

[[course]]
id = "trackZ"
folder = "trackZ-last"
status = "{status}"
[[course.item]]
id = "Z1"
[[course.item]]
id = "Z2a"
was = ["p4c"]
[[course.item]]
id = "Z2b"
"""
LIST = "- \u2705 **[course0-first](course0-first/README.md)**: text\n\n## Tracks\n\n### {mark} [trackZ-last](trackZ-last/README.md)\n\nText\n\n{items}\n- Go on\n\n### \U0001f6a7 ideas\n- docker\n"


@pytest.fixture
def course(tmp_path):
    def make(status="ready", mark="\u2705", items="- **Z1.** one\n- \u2705 Z2a [two](x)\n- **Z2b.** \u2705 three", own="Z1 Z2a Z2b"):
        for folder, text in (("course0-first", "| 0a | [x](0a_x/README.md)\n| 0b |"), ("trackZ-last", own)):
            (tmp_path / "courses" / folder).mkdir(parents=True, exist_ok=True)
            (tmp_path / "courses" / folder / "README.md").write_text(text, encoding="utf-8")
        (tmp_path / "curriculum.toml").write_text(CURRICULUM.format(status=status), encoding="utf-8")
        (tmp_path / "courses/README.md").write_text(LIST.format(mark=mark, items=items), encoding="utf-8")
        return "\n".join(check_lists.check_course_list(tmp_path))
    return make


def test_a_correct_course_list_has_no_problems(course):
    assert course() == ""
    assert course(status="planned", mark="\U0001f6a7", items="Text only", own="") == ""


@pytest.mark.parametrize("change, problem", [
    ({"status": "planned"}, "trackZ-last is planned"),
    ({"items": "- **Z1.** one"}, "doesn't list Z2a, Z2b"),
    ({"items": "- **Z1.** one\n- **Z2a.** two\n- **Z2b.** three\n- **p4c.** old"}, "lists p4c, which doesn't exist"),
    ({"items": "- **Z1.** one\n- **Z2a.** two\n- **Z2b.** three\n- **0a.** strange"}, "lists 0a, which is in course0-first now"),
    ({"items": "- **Z1.** one\n- \U0001f6a7 Z2a two\n- **Z2b.** three"}, "Z2a should be marked"),
    ({"own": "Z1 and Z2a"}, "trackZ-last/README.md doesn't mention Z2b"),
])
def test_a_list_that_fell_behind_is_caught(course, change, problem):
    assert problem in course(**change)


def test_missing_and_stale_courses(course, tmp_path):
    course()
    text = (tmp_path / "courses/README.md").read_text(encoding="utf-8")
    (tmp_path / "courses/README.md").write_text(text.replace("course0-first]", "course9-gone]"), encoding="utf-8")
    problems = "\n".join(check_lists.check_course_list(tmp_path))
    assert "lists course9-gone" in problems and "doesn't list course0-first" in problems


def test_reading_the_concept_map():
    course_of = {"0b": "course0", "Z1": "trackZ", "Z2a": "trackZ", "Z2b": "trackZ", "E4": "trackE", "E5": "trackE", "E6": "trackE"}
    items = list(course_of)
    read = lambda cell: check_lists.lessons_in(cell, items, course_of, {"p4c": "Z2a"})  # noqa: E731
    assert read("0b (`Z1.exe`, see Z1), E4\u2013E6 (keys), p4c") == ["0b", "E4", "E5", "E6", "Z2a"]
    assert read("every trackZ script; [stuck](../Z1.md)") == ["Z1", "Z2a", "Z2b"]
    assert read("Z2 (both), E4 to E5, E5, course9") == ["Z2a", "Z2b", "E4", "E5"]


def test_writing_concepts_keeps_the_ids(tmp_path):
    (tmp_path / "docs").mkdir()
    (tmp_path / "curriculum.toml").write_text(CURRICULUM.format(status="ready"), encoding="utf-8")
    row = "| **{}** | 0b | Z1 | \u2013 |"
    page = "# Map\n\n## The threads\n\n| Idea | First | Again | Planned |\n|---|---|---|---|\n{}\n\n## Next\n"
    old, new = row.format("Files, folders and types"), row.format('Files, folders and "links" (new)')
    (tmp_path / "docs/CONCEPT-MAP.md").write_text(page.format(old), encoding="utf-8")
    (tmp_path / "concepts.toml").write_text('[[concept]]\nid = "files"\nidea = "Files, folders and types"\ntaught = ["0a"]\nreturns = []\n', encoding="utf-8")
    assert "differ for: Files" in check_lists.check_concepts(tmp_path)[0]
    (tmp_path / "docs/CONCEPT-MAP.md").write_text(page.format(old + "\n" + new), encoding="utf-8")
    check_lists.write_concepts(tmp_path)
    assert check_lists.check_concepts(tmp_path) == []
    assert [c["id"] for c in check_lists._toml(tmp_path, "concepts.toml")["concept"]] == ["files", "files-folders-and"]
