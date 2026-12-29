"""XP, levels, badges, side quests and the skill tree. Everything is calculated from the learner's state file (recall.py), never stored.

The rules are in achievements.toml (levels, badges, quests) and curriculum.toml (lessons, what each course needs).
Shown by the grader (conftest.py, progress.py), review.py and the "My answers" page (report.py).
"""
from __future__ import annotations

import tomllib
from dataclasses import dataclass
from datetime import date
from pathlib import Path

import recall

ROOT = Path(__file__).resolve().parent.parent  # next to the grader, whichever repo is graded
MONTH_STEP = 6     # recall.STEPS: a question gets here by being remembered after a 30-day gap
DEFAULT_XP = 30    # a lesson without `minutes`, and a lesson that passed under an old id (its own entry in curriculum.toml is gone)
OLD_XP = {"p4a": 0}  # ... except this one: a finished example that passed untouched
XP_PER_STEP = 2    # per step a review question has ever reached with a correct, unaided answer
QUEST_KINDS = ("labs", "feedback", "without_hints", "optional", "track_lessons")


@dataclass(frozen=True)
class Standing:
    xp: int
    level: str
    level_xp: int               # where this level starts
    next_level: str | None
    next_xp: int
    badges: list[dict]          # earned
    to_earn: list[dict]


@dataclass(frozen=True)
class Branch:
    """One course in the skill tree."""
    id: str
    title: str
    state: str                  # "done", "open", "locked" or "planned"
    done: int
    total: int
    needs: list[str]            # courses to finish first
    children: list[Branch]      # optional tracks that open after this course


def _toml(name: str) -> dict:
    return tomllib.loads((ROOT / name).read_text(encoding="utf-8"))


def required_items(course: dict, passed: set[str]) -> list[str]:
    """The lessons that finish a course. One that was added later (`added_after`: the assessment's id) doesn't count for who passed that
    assessment, so a new lesson never takes a badge away or closes a course again."""
    return [i["id"] for i in course.get("item", []) if not i.get("optional") and i.get("added_after") not in passed]


def standing(passed: set[str], reviews: dict[str, dict], renamed=()) -> Standing:
    """`renamed`: old ids of lessons that passed before they moved (state["renamed"]). Their XP stays, but a lesson counts only once."""
    rules = _toml("achievements.toml")
    courses = _toml("curriculum.toml")["course"]
    items = {i["id"]: i for c in courses for i in c.get("item", [])}
    passed = passed & items.keys()
    finished = passed | finished_courses(passed)
    best = [r["best"] for r in reviews.values()]
    lesson_xp = {i: items[i].get("xp", items[i].get("minutes", [0, DEFAULT_XP])[1]) for i in passed}
    new_id = {old: i["id"] for i in items.values() for old in i.get("was", [])}
    old_xp: dict[str, list[int]] = {}
    for old in renamed:
        old_xp.setdefault(new_id.get(old, old), []).append(OLD_XP.get(old, DEFAULT_XP))
    both = lesson_xp.keys() | old_xp.keys()  # for each lesson, whichever gave more: the old version or the new one
    xp = sum(max(lesson_xp.get(i, 0), sum(old_xp.get(i, []))) for i in both) + XP_PER_STEP * sum(r["best"] + r.get("merged", 0) for r in reviews.values())
    lessons = sum(max(lesson_xp.get(i, 0) > 0, sum(x > 0 for x in old_xp.get(i, []))) for i in both)

    def earned(a: dict) -> bool:
        if "needs" in a:
            return set(a["needs"]) <= finished
        if "lessons" in a:
            return lessons >= a["lessons"]
        return sum(b >= MONTH_STEP for b in best) >= a["remembered"]

    reached = [lv for lv in rules["level"] if lv["xp"] <= xp]
    ahead = [lv for lv in rules["level"] if lv["xp"] > xp]
    return Standing(xp, reached[-1]["name"], reached[-1]["xp"], ahead[0]["name"] if ahead else None, ahead[0]["xp"] if ahead else xp,
                    [a for a in rules["achievement"] if earned(a)], [a for a in rules["achievement"] if not earned(a)])


def standing_of(state: dict) -> Standing:
    return standing(set(state["lessons"]), state["reviews"], state["renamed"])


def done_before(state: dict) -> dict[str, str]:
    """{lesson: "5p (then p1b and p1e)"}: passed under an old id, while its new version isn't done yet. Examples that passed untouched don't count."""
    return {new: f"{new} (then {' and '.join(sorted(old))})" for new, old in recall.done_before(state).items() if any(OLD_XP.get(o, 1) for o in old)}


def quests(state: dict, today: date) -> tuple[list[dict], dict | None]:
    """The side quests that are done, and one that could be next. A quest gives no XP, so nothing is lost by leaving it.
    The suggestion changes every week, so that one you don't feel like doesn't stay in the way."""
    courses = _toml("curriculum.toml")["course"]
    passed = set(state["lessons"])
    finished = passed | finished_courses(passed)
    counts = {
        "labs": sum(sum(total for _, total in lab["answers"].values()) >= lab["asked"] for lab in state["labs"] if lab["kind"] == "mixed"),
        "feedback": len({e["lesson"] for e in state["feedback"]}),
        "without_hints": len(passed - state["hints"].keys()),
        "optional": sum(i["id"] in passed for c in courses for i in c.get("item", []) if i.get("optional")),
        "track_lessons": sum(i["id"] in passed for c in courses if c["group"] == "track" for i in c.get("item", [])),
    }
    done, open_ = [], []
    for quest in _toml("achievements.toml")["quest"]:
        kind = next(k for k in QUEST_KINDS if k in quest)
        if counts[kind] >= quest[kind]:
            done.append(quest)
        elif set(quest.get("after", [])) <= finished:
            open_.append(quest | {"count": counts[kind], "goal": quest[kind]})
    return done, open_[today.toordinal() // 7 % len(open_)] if open_ else None


def quest_lines(state: dict, today: date, with_done: bool = False) -> list[str]:
    done, quest = quests(state, today)
    lines = [f"Side quests done:       {', '.join(q['title'] for q in done)}"] if done and with_done else []
    if quest:
        so_far = f" ({quest['count']} of {quest['goal']})" if quest["goal"] > 1 else ""
        lines.append(f"Side quest, if you like: {quest['title']} - {quest['text']}{so_far}")
    return lines


def finished_courses(passed: set[str]) -> set[str]:
    """Courses of which every lesson has passed, optional ones aside."""
    return {c["id"] for c in _toml("curriculum.toml")["course"] if c.get("item") and passed.issuperset(required_items(c, passed))}


def is_idea(course: dict) -> bool:
    """A track that's planned and has no lessons yet. It's in courses/README.md, but not in the skill tree or the website's sidebar."""
    return course["group"] == "track" and course["status"] == "planned" and not course.get("item")


def skill_tree(passed: set[str]) -> list[Branch]:
    """The beginner path in order; each optional track hangs under the course it opens after. Parked courses aren't part of it, and neither are ideas."""
    courses = [c for c in _toml("curriculum.toml")["course"] if c["group"] != "parked" and not is_idea(c)]
    required = {c["id"]: required_items(c, passed) for c in courses}
    done = {cid for cid, ids in required.items() if ids and passed.issuperset(ids)}
    tracks = [c for c in courses if c["group"] == "track"]

    def branch(course: dict) -> Branch:
        cid, needs = course["id"], [r for r in course.get("requires", []) if r in required]
        if course["status"] == "planned":
            state = "planned"
        elif cid in done:
            state = "done"
        else:
            state = "open" if done.issuperset(needs) else "locked"
        children = [branch(t) for t in tracks if t.get("requires", [])[-1:] == [cid]]
        return Branch(cid, course["title"], state, len(passed & set(required[cid])), len(required[cid]), needs, children)

    return [branch(c) for c in courses if c["group"] == "core"]


def bar(done: int, total: int, width: int = 12) -> str:
    """Plain characters, because an old Windows terminal can't show block characters."""
    filled = min(width, width * done // total) if total else 0
    return "#" * filled + "." * (width - filled)


def standing_lines(now: Standing, before: Standing | None = None) -> list[str]:
    lines = []
    if before and now.xp > before.xp:
        lines.append(f"+{now.xp - before.xp} XP" + (f"   New level: {now.level}!" if now.level != before.level else ""))
    if before:
        old = {a["id"] for a in before.badges}
        lines += [f"New badge: {a['title']} - {a['text']}" for a in now.badges if a["id"] not in old]
    span = f"{bar(now.xp - now.level_xp, now.next_xp - now.level_xp, 20)}  {now.next_xp - now.xp} XP to {now.next_level}" if now.next_level else ""
    lines.append(f"{now.level}  {now.xp} XP  {span}".rstrip())
    total = len(now.badges) + len(now.to_earn)
    lines.append(f"Badges {len(now.badges)}/{total}" + (": " + ", ".join(a["title"] for a in now.badges) if now.badges else "")
                 + (f"   Next: {now.to_earn[0]['title']} ({now.to_earn[0]['text']})" if now.to_earn else ""))
    return lines
