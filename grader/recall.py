"""Spaced review: which "Remember?" questions are due, and the learner's state file. `py review.py` is the front end.

The questions are the ones in the lessons' "## Remember?" sections, so there is nothing extra to write for a new lesson.
A question joins the review when the lesson it asks about ("From 0b: ...") has passed the grader; conftest.py records that.
A correct answer moves a question to a longer interval (STEPS), a shaky one to a shorter one, a wrong one back to a day.
A question also gets harder with its step (stage()): first recall, then explain it with an example of your own, then a quiz question about that lesson.

State: <course folder>/.milo/state.json (gitignored, personal):
    {"schema": 2,
     "lessons": {"0a": {"passed": "2026-12-27"}},
     "reviews": {"0b#1": {"step": 2, "due": "2026-12-30", "last": "2026-12-27", "best": 2, "result": "correct", "misses": 0}},
     "renamed": {"p1a": {"passed": "2026-12-27"}},             lessons passed under an id that no longer exists (see rename)
     "hints": {"0b": {"answers.txt#q2": 3}},                   how far the learner went (hints.py)
     "feedback": [{"lesson": "0a", "date": "2026-12-27", "version": "abc1234", "answers": {"clarity": "clear"}}],
     "labs": [{"kind": "mixed", "date": ..., "asked": 10, "answers": {"0b": [1, 2]}, "questions": [...]}],     right and total per lesson (lab.py)
     "signoffs": [{"for": "networking", "date": ..., "levels": {"reasoning": 2, ...}, "note": "..."}]}         (mentor.py)
load() brings an older file up to date, one schema number at a time, and moves what was saved under old lesson ids to the new ones.
Nothing is written until the next save(), which first keeps a copy of a file with an older schema (state-schema1.json).
"0b#1" is question 1 of the Remember? section in lesson 0b. Add new questions at the end of a section, so the numbers stay put.
Stdlib only.
"""
from __future__ import annotations

import html
import json
import os
import re
import shutil
import tomllib
from dataclasses import dataclass
from datetime import date, timedelta
from pathlib import Path

SCHEMA = 2
CURRICULUM = Path(__file__).resolve().parent.parent / "curriculum.toml"  # next to the grader, whichever repo is graded
STEPS = [0, 1, 3, 7, 14, 30, 60, 90]  # days until the next review; a new question starts at step 0 (the same day)
DAILY = 7                             # questions per day, so a long break never turns into a mountain
EXPLAIN_FROM, QUIZ_FROM = 3, 5        # from these steps on, a review asks for more (after a gap of 7 and of 30 days)
RESULTS = ("correct", "partial", "assisted", "wrong")


class StateError(Exception):
    """The state file can't be used. The message says what to do; the file is never overwritten."""


@dataclass(frozen=True)
class Question:
    id: str       # 0b#1
    source: str   # the lesson the question is about: 0a
    title: str    # that lesson's title
    readme: str   # that lesson's page, to reread
    text: str
    answer: str


# ---------------------------------------------------------------- state file
def state_path(root: Path) -> Path:
    return root / ".milo" / "state.json"


def empty_state() -> dict:
    return {"schema": SCHEMA, "lessons": {}, "reviews": {}, "renamed": {}, "hints": {}, "feedback": [], "labs": [], "signoffs": []}


def _from_1(state: dict) -> None:
    """Schema 2 always has every section; schema 1 only had the ones in use."""
    for section, empty in empty_state().items():
        state.setdefault(section, empty)


UPGRADES = {1: _from_1}  # {schema: what brings a file of that schema to the next one}


def renames() -> dict[str, str]:
    """{old lesson id: new one}, from `was` in curriculum.toml. An old id that is still a lesson of its own hasn't moved yet."""
    courses = tomllib.loads(CURRICULUM.read_text(encoding="utf-8"))["course"]
    items = [i for c in courses for i in c.get("item", [])]
    current = {i["id"] for i in items}
    return {old: i["id"] for i in items for old in i.get("was", []) if old not in current}


def _merge_reviews(a: dict, b: dict) -> dict:
    """One history of two: the newest answer decides what's next, the best step stays, and the other one's XP is kept as `merged`."""
    older, newer = sorted((a, b), key=lambda r: r["last"])
    return newer | {"best": max(a["best"], b["best"]), "misses": a["misses"] + b["misses"],
                    "merged": min(a["best"], b["best"]) + a.get("merged", 0) + b.get("merged", 0)}


def rename(state: dict, new_ids: dict[str, str]) -> None:
    """Move everything saved under an old lesson id to its new id. Safe to repeat.

    An old pass is NOT a pass of the new lesson, which has more parts (a quiz, usually). It moves to "renamed": its XP stays (game.py),
    its reviews go on, and the lesson shows as "done before" until its new parts pass too.
    """
    for old, new in new_ids.items():
        if old in state["lessons"]:
            state["renamed"].setdefault(old, state["lessons"].pop(old))
        for qid in [q for q in state["reviews"] if q.partition("#")[0] == old]:
            target, review = f"{new}#{qid.partition('#')[2]}", state["reviews"].pop(qid)
            state["reviews"][target] = _merge_reviews(state["reviews"][target], review) if target in state["reviews"] else review
        for question, layer in state["hints"].pop(old, {}).items():
            used = state["hints"].setdefault(new, {})
            used[question] = max(layer, used.get(question, 0))
    for entry in state["feedback"]:
        if entry["lesson"] in new_ids:
            entry["was"], entry["lesson"] = entry["lesson"], new_ids[entry["lesson"]]  # the text it's about was the old one
    for signoff in state["signoffs"]:
        signoff["for"] = new_ids.get(signoff["for"], signoff["for"])
    for lab in state["labs"]:
        for old in lab["answers"].keys() & new_ids.keys():
            (right, total), (r, t) = lab["answers"].pop(old), lab["answers"].get(new_ids[old], (0, 0))
            lab["answers"][new_ids[old]] = [right + r, total + t]


def done_before(state: dict) -> dict[str, list[str]]:
    """{lesson: its old ids that passed}, for lessons whose new version hasn't passed yet."""
    found: dict[str, list[str]] = {}
    for old, new in renames().items():
        if old in state["renamed"] and new not in state["lessons"]:
            found.setdefault(new, []).append(old)
    return found


def load(path: Path) -> dict:
    if not path.exists():
        return empty_state()
    try:
        state = json.loads(path.read_text(encoding="utf-8"))
        if state["schema"] > SCHEMA:
            raise StateError(f"{path} was written by a newer version of the course. Get the latest updates (guide/GETTING-UPDATES.md).")
        while state["schema"] < SCHEMA:
            UPGRADES[state["schema"]](state)
            state["schema"] += 1
        for lesson in [*state["lessons"].values(), *state["renamed"].values()]:
            date.fromisoformat(lesson["passed"])
        for review in state["reviews"].values():
            date.fromisoformat(review["due"]), date.fromisoformat(review["last"])
            if review["step"] not in range(len(STEPS)) or review["best"] not in range(len(STEPS)):
                raise ValueError("bad review")
            if review["misses"] < 0 or review["result"] not in RESULTS:
                raise ValueError("bad review")
        for entry in [*state["labs"], *state["signoffs"]]:
            date.fromisoformat(entry["date"])
        if any(not isinstance(level, int) for s in state["signoffs"] for level in s["levels"].values()):
            raise ValueError("bad sign-off")
        rename(state, renames())
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as err:
        raise StateError(f"{path} can't be read ({err}). Show it to your mentor, or rename it to start fresh.") from err
    return state


def save(path: Path, state: dict) -> None:
    """Write a temporary file first, then swap it in: a crash halfway can't destroy the old one."""
    path.parent.mkdir(exist_ok=True)
    try:
        old = json.loads(path.read_text(encoding="utf-8"))["schema"]
        if old < state["schema"]:
            shutil.copy(path, path.with_name(f"state-schema{old}.json"))
    except (OSError, ValueError, KeyError, TypeError):
        pass  # there's no older file to keep
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(state, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    os.replace(temp, path)


def record_passes(state: dict, lesson_ids, today: date) -> bool:
    """Remember the first day each lesson passed. True when something is new."""
    new = [i for i in lesson_ids if i not in state["lessons"]]
    for i in new:
        state["lessons"][i] = {"passed": today.isoformat()}
    return bool(new)


# ---------------------------------------------------------------- questions
_QUESTION = re.compile(r"^(\d+)\.\s+(.+?)\n\s+<details><summary>Answer</summary>(.*?)</details>", re.S | re.M)
_SOURCE = re.compile(r"\b(?:From|In)\s+(\w+)")


def _plain(text: str) -> str:
    text = re.sub(r"</?code>", "`", text)
    text = html.unescape(re.sub(r"</?\w+>", "", text)).replace("**", "")
    return " ".join(text.split())


def parse_remember(readme: str) -> list[tuple[int, str, str]]:
    """[(number, question, answer)] from a lesson page's "## Remember?" section."""
    section = re.search(r"^## Remember\?\n(.*?)(?=^## )", readme, re.S | re.M)
    return [(int(n), _plain(q), _plain(a)) for n, q, a in _QUESTION.findall(section.group(1))] if section else []


def lesson_page(root: Path, folder: str, iid: str) -> Path | None:
    """The README of a lesson: 0a -> 0a_*/, and A2a -> 2a_*/ (tracks A to C and the parked courses kept their old folder names)."""
    return next((page for prefix in (iid, iid[1:]) for page in (root / "courses" / folder).glob(f"{prefix}_*/README.md")), None)


def load_course(root: Path) -> tuple[list[Question], dict[str, int]]:
    """Every review question in course order, and {lesson id: how many later lessons build on it}."""
    courses = tomllib.loads((root / "curriculum.toml").read_text(encoding="utf-8"))["course"]
    items = {i["id"]: (i, c) for c in courses for i in c.get("item", [])}
    pages = {}
    for iid, (_, course) in items.items():
        if page := lesson_page(root, course["folder"], iid):
            pages[iid] = page
    questions = []
    for iid, page in pages.items():
        for number, text, answer in parse_remember(page.read_text(encoding="utf-8")):
            named = _SOURCE.search(text)
            source = named.group(1) if named and named.group(1) in pages else iid
            questions.append(Question(f"{iid}#{number}", source, items[source][0]["title"],
                                      pages[source].relative_to(root).as_posix(), text, answer))

    needs = {iid: set(i.get("requires", [])) for iid, (i, _) in items.items()}

    def all_needs(iid: str) -> set[str]:
        seen, stack = set(), [iid]
        while stack:
            for n in needs.get(stack.pop(), ()):
                if n not in seen:
                    seen.add(n)
                    stack.append(n)
        return seen

    dependents = dict.fromkeys(items, 0)
    for iid in items:
        for n in all_needs(iid) & items.keys():
            dependents[n] += 1
    return questions, dependents


# ---------------------------------------------------------------- schedule
def due_questions(questions: list[Question], dependents: dict[str, int], state: dict, today: date) -> list[Question]:
    """Due today or earlier, most urgent first: how late (compared with its interval), then misses and how much builds on it."""
    ranked = []
    for q in questions:
        lesson, review = state["lessons"].get(q.source), state["reviews"].get(q.id)
        if lesson is None and review is None:  # (a review without a passed lesson: that lesson was renamed, and its history goes on)
            continue
        due = date.fromisoformat(review["due"] if review else lesson["passed"])
        if due <= today:
            late = (today - due).days / max(1, STEPS[review["step"]] if review else 0)
            misses = review["misses"] if review else 0
            ranked.append((-(late + misses + dependents.get(q.source, 0) / 10), len(ranked), q))
    return [q for _, _, q in sorted(ranked, key=lambda r: r[:2])]


def stage(review: dict | None) -> str:
    """How hard the next question is: "recall", then "explain" (with an example of your own), then "quiz" (a quiz question about the lesson)."""
    step = review["step"] if review else 0
    return "quiz" if step >= QUIZ_FROM else "explain" if step >= EXPLAIN_FROM else "recall"


def left_today(state: dict, today: date) -> int:
    done = sum(r["last"] == today.isoformat() for r in state["reviews"].values())
    return max(0, DAILY - done)


# `best` is the highest step reached by a correct, unaided answer: it earns XP (game.py) and never goes down.
def answer(state: dict, question_id: str, result: str, today: date) -> dict:
    """Record a result ("correct", "partial", "assisted" = needed the hint, or "wrong") and set the next date."""
    old = state["reviews"].get(question_id, {"step": 0, "best": 0, "misses": 0})
    if result == "correct":
        step = min(old["step"] + 1, len(STEPS) - 1)
    elif result == "wrong":
        step = 1
    else:
        step = max(1, old["step"] - 1)
    review = {"step": step, "best": max(step, old["best"]) if result == "correct" else old["best"], "due": (today + timedelta(days=STEPS[step])).isoformat(), "last": today.isoformat(),
              "result": result, "misses": old["misses"] + (result == "wrong")}
    if old.get("merged"):
        review["merged"] = old["merged"]
    state["reviews"][question_id] = review
    return review
