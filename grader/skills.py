"""How far the learner has come with each big idea of the course: Recognition, Recall, Application or Transfer (roadmap, Phase 8).

concepts.toml has the ideas (one per row of docs/CONCEPT-MAP.md) and their lessons. Nothing is stored: levels are calculated from the state file.

    Recognition   a lesson with this idea has passed (its quiz is graded)
    Recall        a review question about such a lesson was answered from memory on a later day, without a hint
    Application   the idea was used again: a lesson in which it comes back has passed, without a hint
    Transfer      Application, and the mentor signed off a project, assessment or checkpoint in which it comes back (mentor.py)

It's an estimate: a review question is about a lesson, and a lesson can have several ideas. A lesson that only passed under an old id
(state["renamed"]) doesn't count here until its new parts pass. Stdlib only.
"""
from __future__ import annotations

import textwrap
import tomllib
from dataclasses import dataclass
from pathlib import Path

from recall import Question, renames

ROOT = Path(__file__).resolve().parent.parent  # next to the grader, whichever repo is graded
LEVELS = ("Not yet", "Recognition", "Recall", "Application", "Transfer")
REMEMBERED = 2   # recall.STEPS: the first correct answer is on the same day (step 1), the next one at least a day later
SOLID = 2        # mentor.py: every row of the rubric has to be at least this for a sign-off to count


@dataclass(frozen=True)
class Skill:
    id: str
    idea: str
    level: int      # index in LEVELS
    course: str     # where it's taught first: its place in the skill tree


def _toml(name: str) -> dict:
    return tomllib.loads((ROOT / name).read_text(encoding="utf-8"))


def covered_by(target: str) -> set[str]:
    """The lessons that a sign-off is about: the course before a checkpoint, the whole course for its assessment, or that one lesson."""
    for course in _toml("curriculum.toml")["course"]:
        items = {i["id"]: i for i in course.get("item", [])}
        if course.get("checkpoint_after") == target or target in items and items[target]["title"] == "The assessment":
            return set(items)
    return {target}


def skills(state: dict, questions: list[Question]) -> list[Skill]:
    """Every idea of concepts.toml, in the order of the concept map. `questions`: recall.load_course()'s, which know what lesson they're about."""
    course_of = {i["id"]: c["id"] for c in _toml("curriculum.toml")["course"] for i in c.get("item", [])}
    passed = set(state["lessons"])
    best = {qid: review["best"] for qid, review in state["reviews"].items()}
    remembered = {q.source for q in questions if best.get(q.id, 0) >= REMEMBERED} & passed
    signed = set()
    for signoff in state["signoffs"]:
        if min(signoff["levels"].values()) >= SOLID:
            signed |= covered_by(signoff["for"])
    found = []
    new_id = renames()  # in case concepts.toml still has an old id
    for concept in _toml("concepts.toml")["concept"]:
        taught, returns = ([new_id.get(i, i) for i in concept[key]] for key in ("taught", "returns"))
        lessons = set(taught) | set(returns)
        used_again = (set(returns) & passed) - state["hints"].keys()
        if used_again and len(lessons & passed) > 1:
            level = 4 if used_again & signed else 3
        elif lessons & remembered:
            level = 2
        else:
            level = 1 if lessons & passed else 0
        found.append(Skill(concept["id"], concept["idea"], level, next((course_of[i] for i in taught if i in course_of), "")))
    return found


def lines(state: dict, questions: list[Question]) -> list[str]:
    """The ideas so far, by level, for a terminal."""
    found = [s for s in skills(state, questions) if s.level]
    if not found:
        return []
    out = [f"Ideas so far:           {len(found)}, by how far you've come with them"]
    for level in range(len(LEVELS) - 1, 0, -1):
        names = [s.idea for s in found if s.level == level]
        if names:
            out.append(textwrap.fill(f"  {LEVELS[level]:<12} {len(names):>2}   {' | '.join(names)}", 100, subsequent_indent=" " * 20, break_on_hyphens=False))
    return out
