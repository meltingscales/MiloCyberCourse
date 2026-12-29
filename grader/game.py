"""XP, levels, badges and the skill tree. Everything is calculated from passed lessons and review history, never stored.

The rules are in achievements.toml (levels, badges) and curriculum.toml (lessons, what each course needs).
Shown by the grader (conftest.py, progress.py), review.py and the "My answers" page (report.py).
"""
from __future__ import annotations

import tomllib
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent  # next to the grader, whichever repo is graded
MONTH_STEP = 6     # recall.STEPS: a question gets here by being remembered after a 30-day gap
XP_PER_STEP = 2    # per step a review question has ever reached with a correct, unaided answer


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


def standing(passed: set[str], reviews: dict[str, dict]) -> Standing:
    rules = _toml("achievements.toml")
    courses = _toml("curriculum.toml")["course"]
    items = {i["id"]: i for c in courses for i in c.get("item", [])}
    passed = passed & items.keys()
    finished = passed | {c["id"] for c in courses if c.get("item") and passed.issuperset(required_items(c, passed))}
    best = [r["best"] for r in reviews.values()]
    lesson_xp = {i: items[i].get("xp", items[i].get("minutes", [0, 30])[1]) for i in passed}
    xp = sum(lesson_xp.values()) + XP_PER_STEP * sum(best)

    def earned(a: dict) -> bool:
        if "needs" in a:
            return set(a["needs"]) <= finished
        if "lessons" in a:
            return sum(points > 0 for points in lesson_xp.values()) >= a["lessons"]
        return sum(b >= MONTH_STEP for b in best) >= a["remembered"]

    reached = [lv for lv in rules["level"] if lv["xp"] <= xp]
    ahead = [lv for lv in rules["level"] if lv["xp"] > xp]
    return Standing(xp, reached[-1]["name"], reached[-1]["xp"], ahead[0]["name"] if ahead else None, ahead[0]["xp"] if ahead else xp,
                    [a for a in rules["achievement"] if earned(a)], [a for a in rules["achievement"] if not earned(a)])


def skill_tree(passed: set[str]) -> list[Branch]:
    """The beginner path in order; each optional track hangs under the course it opens after. Parked courses aren't part of it."""
    courses = [c for c in _toml("curriculum.toml")["course"] if c["group"] != "parked"]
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
