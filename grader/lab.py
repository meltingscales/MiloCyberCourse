"""Mixed questions from finished courses: the weekly mixed lab and the review before a mentor checkpoint. `py review.py` is the front end.

    py review.py --mixed                    about 10 questions, spread over every finished course
    py review.py --checkpoint networking    questions of every course up to that checkpoint, with a result per course

Nothing is written for it: these are the multiple-choice questions of the lessons' own quizzes, checked with the reference answers, so the
solutions folder has to be there. Only questions that make sense outside their lesson are used (stands_alone), and never one of an
assessment (`*_a.txt`, `*_b.txt`): its questions and answers stay fresh for the day the learner does it.
The daily review (recall.stage "quiz") uses the same questions. Results are kept in the state file under "labs": evidence for the learner
and the mentor, no XP. It never fails the learner; it says what to reread.
"""
from __future__ import annotations

import random
import re
from dataclasses import dataclass
from datetime import date

import game
import hints
import recall
from helpers import norm_answer, read_answers, read_text_any
from report import question_texts

MIXED = 10            # questions in a mixed lab
CHECKPOINT = 20       # and before a checkpoint: this many at most, 3 to 5 per course


class NotPossible(Exception):
    """There's nothing to ask. The message says what to do."""


@dataclass(frozen=True)
class Quiz:
    lesson: str
    open: hints.Open
    accepted: frozenset[str]

    @property
    def id(self) -> str:
        return f"{self.lesson}/{self.open.id}"

    def right(self, typed: str) -> bool:
        return norm_answer(typed) in self.accepted

    @property
    def answer(self) -> str:
        text = hints.choices(self.open).get(self.open.accepted, "")
        return self.open.accepted + (f") {text}" if text else "")


# ---------------------------------------------------------------- which questions
# A question about a file, a picture or the question before it makes no sense on its own.
_NEEDS_ITS_LESSON = re.compile("|".join([
    r"\b(open|read|look at|look in|run) [\w./\\-]*\.\w+", r"\b(in|with) [\w-]+\.(txt|csv|log)\b", r"\b\w+\.(sql|log|asm|circ)\b|S:\\",   # Read roles.txt
    r"\bq\d+\b|\bpart \d|\bin which order\b",
    r"\b(certificate|mail|message|line|case|ticket|report|picture|network|computer|address|alert|page|round|step|rule|error|risk) (\d|[A-E]\b|[a-z]\d)",
    r"\b(this|that|these|those) (one|two|commit|result|account|attack|line|file|kind|path|website|page|person|login|mail|message|difference|change"
    r"|script|second|first|time|sentence)\b",
    r"\b(the|a) (second|other|new|same|repaired|friendly) (picture|file|attack|account|commit|mail|one|page)\b",
    r"^(and|so|but|then|also)\b|^why not\b|\b(prove|solve|makes?|called?|against|fix|about|with|after|only|removing) (that|this|it)\b",
    r"\b(is|was|does|did|are|do) (that|this|it|these|those|they|he|she)\b|\bhere\b|\bon this\b|\bthe (first|second|third) (one|picture)\b",
]), re.I)
# Questions about a lesson's own story that the rule above can't see. {lesson: question names, or * for all}
# `python3 grader/lab.py` lists the questions in use: read the new ones there after writing a quiz, and add a line here when one needs its lesson.
_STORY = {
    "2m": {"q7", "q9"}, "4b": {"q5"}, "4e": {"q5"}, "4f": {"q2", "q3"}, "4h": {"q5"}, "5w": {"q6"}, "9m": {"fact", "next_step"}, "C6g": {"q3", "q4"}, "D8": {"q3"}, "E18": {"q4"},
    "2j": {"*"}, "3j": {"q7"}, "3l": {"q3", "q4", "q5"}, "3m": {"*"}, "6l": {"*"}, "7e": {"q8"}, "7f": {"*"}, "7g": {"*"}, "7i": {"*"}, "7j": {"q7"},
    "7k": {"*"}, "8j": {"q3"}, "8n": {"*"}, "A2h": {"q4"}, "B3e": {"q2", "q5", "q6"}, "E4": {"q6"}, "E10": {"q3", "q7"}, "F5": {"q3"},
    "L3": {"q5"}, "L4": {"q4"}, "L5": {"q6"}, "L9": {"q6"}, "L10": {"q6"}, "L11": {"q3"}, "L13": {"q4"}, "L14": {"q3"}, "L16": {"q3", "q7", "q8"}, "L19": {"q2", "q5", "q6"}, "L20": {"q4", "q5"}, "L15": {"q2", "q3", "q5", "q6"},
}


def stands_alone(lesson: str, q: hints.Open) -> bool:
    story = _STORY.get(lesson, ())
    stem = re.split(r"\s[a-h]\)\s", " ".join(q.question.split()))[0]
    return bool(hints.choices(q)) and "*" not in story and q.key not in story and not _NEEDS_ITS_LESSON.search(stem)


def _quizzes(lesson: str, folder, wanted) -> list[Quiz]:
    """The questions of the reference files in a lesson's folder. The learner's own copies aren't read, so typing in them changes nothing."""
    found = []
    for path in sorted((hints.SOLUTIONS / folder).glob("*.txt")):
        text = read_text_any(path)
        if "\n#hint " not in text or not wanted(path.name):
            continue
        answers, nudges = read_answers(path)
        texts = question_texts(re.sub(r"^#hint .*\n", "", text, flags=re.M))
        for key, accepted in answers.items():
            q = hints.Open(path, key, "empty", texts.get(key, key), accepted.split("|")[0].strip(), nudges.get(key, ""))
            found.append(Quiz(lesson, q, frozenset(norm_answer(a) for a in accepted.split("|"))))
    return found


def _pages() -> dict[str, str]:
    if hints.SOLUTIONS is None:
        raise NotPossible(f"SETUP: the reference solutions folder is missing, so answers can't be checked. Run:  {hints.PY} scripts/check_setup.py")
    return {lesson: page.parent.relative_to(hints.ROOT).as_posix() for lesson, page in hints.lesson_pages().items()}


def questions_of(lessons) -> dict[str, list[Quiz]]:
    """{lesson: its questions that stand alone}, without the assessments."""
    pages = _pages()
    return {i: [q for q in _quizzes(i, pages[i], lambda name: not hints.ASSESSMENT.search(name)) if stands_alone(i, q.open)]
            for i in lessons if i in pages}


def one_about(lesson: str, turn: int) -> Quiz | None:
    """A quiz question for the daily review: the next one each time (`turn`). None when the lesson has no question that stands alone."""
    found = questions_of([lesson]).get(lesson, [])
    return found[turn % len(found)] if found else None


def pick(per_course: dict[str, list[Quiz]], number: int, rng: random.Random, seen: set[str]) -> list[Quiz]:
    """One question from each course in turn: first from lessons that have had none yet, and questions of earlier labs last."""
    queues = []
    for questions in per_course.values():
        shuffled = sorted(rng.sample(questions, len(questions)), key=lambda q: q.id in seen)
        nth: dict[str, int] = {}
        order = []
        for q in shuffled:
            nth[q.lesson] = nth.get(q.lesson, 0) + 1
            order.append((q.id in seen, nth[q.lesson], len(order), q))
        queues.append([q for *_, q in sorted(order, key=lambda o: o[:3])])
    rng.shuffle(queues)
    chosen = []
    while any(queues) and len(chosen) < number:
        chosen += [queue.pop(0) for queue in queues if queue]
    chosen = chosen[:number]
    rng.shuffle(chosen)
    return chosen


def course_titles() -> dict[str, str]:
    """{lesson: its course's title}, shown above each question, because "How do you decrypt?" needs to know what it's about."""
    return {i: c["title"] for c in game._toml("curriculum.toml")["course"] for i in _lessons(c)}


def _seen(state: dict) -> set[str]:
    return {q for lab in state["labs"][-4:] for q in lab["questions"]}


def _lessons(course: dict) -> list[str]:
    return [i["id"] for i in course.get("item", [])]


def mixed(state: dict, today: date) -> list[Quiz]:
    passed = set(state["lessons"])
    finished = game.finished_courses(passed)
    courses = [c for c in game._toml("curriculum.toml")["course"] if c["id"] in finished]
    if not courses:
        raise NotPossible("The mixed lab mixes the courses you've finished. Finish your first one (course0, with its assessment), then come back.")
    per_course = {c["id"]: [q for qs in questions_of(i for i in _lessons(c) if i in passed).values() for q in qs] for c in courses}
    year, week, _ = today.isocalendar()
    return pick(per_course, MIXED, random.Random(f"{year}-{week}-{len(state['labs'])}"), _seen(state))


def checkpoints() -> dict[str, str]:
    return {c["id"]: c["title"] for c in game._toml("curriculum.toml")["checkpoint"]}


def courses_before(checkpoint: str) -> list[dict]:
    """The course that the checkpoint follows, and every core course it builds on."""
    courses = {c["id"]: c for c in game._toml("curriculum.toml")["course"]}
    wanted, stack = set(), [c["id"] for c in courses.values() if c.get("checkpoint_after") == checkpoint]
    while stack:
        cid = stack.pop()
        if cid not in wanted:
            wanted.add(cid)
            stack += [r for r in courses[cid].get("requires", []) if r in courses]
    return [c for c in courses.values() if c["id"] in wanted]


def before_checkpoint(state: dict, checkpoint: str, today: date) -> tuple[list[Quiz], list[str]]:
    """The questions, and a line for each course that isn't finished: only passed lessons are asked about."""
    courses = courses_before(checkpoint)
    if not courses:
        raise NotPossible(f"There's nothing to review for the checkpoint \"{checkpoint}\" ({checkpoints()[checkpoint]}).")
    passed = set(state["lessons"])
    per_course, notes = {}, []
    for c in courses:
        left = [i["id"] for i in c.get("item", []) if not i.get("optional") and i["id"] not in passed]
        if left:
            notes.append(f"{c['id']} isn't finished yet: {len(left)} lesson(s) to go. Only lessons you've passed are asked about.")
        per_course[c["id"]] = [q for qs in questions_of(i for i in _lessons(c) if i in passed).values() for q in qs]
    if not any(per_course.values()):
        raise NotPossible("None of the lessons before this checkpoint have passed yet. Start with the lessons, and come back for the review.")
    number = min(5, max(3, CHECKPOINT // len(courses))) * len(courses)
    return pick(per_course, number, random.Random(f"{today.isoformat()}-{checkpoint}-{len(state['labs'])}"), _seen(state)), notes


# ---------------------------------------------------------------- results
def entry(kind: str, today: date, asked: list[Quiz], results: list[tuple[Quiz, bool]], checkpoint: str = "") -> dict:
    """What the state file keeps: right and total per lesson, never what was typed."""
    answers: dict[str, list[int]] = {}
    for q, right in results:
        score = answers.setdefault(q.lesson, [0, 0])
        score[0] += right
        score[1] += 1
    return ({"kind": kind, "date": today.isoformat(), "asked": len(asked), "answers": answers, "questions": [q.id for q, _ in results]}
            | ({"checkpoint": checkpoint} if checkpoint else {}))


def score(lab: dict) -> str:
    right, total = (sum(a[n] for a in lab["answers"].values()) for n in (0, 1))
    return f"{right} of {total}" + (f" (stopped before question {total + 1} of {lab['asked']})" if total < lab["asked"] else "")


def result_lines(lab: dict) -> list[str]:
    """A line per course, with the lessons to reread."""
    lines = []
    for course in game._toml("curriculum.toml")["course"]:
        scores = {i: lab["answers"][i] for i in _lessons(course) if i in lab["answers"]}
        if scores:
            right, total = (sum(s[n] for s in scores.values()) for n in (0, 1))
            reread = [i for i, (r, t) in scores.items() if r < t]
            lines.append(f"  {course['id']:<10} {right} of {total}" + (f"   worth rereading: {', '.join(reread)}" if reread else ""))
    return lines


def latest(state: dict, kind: str, checkpoint: str = "") -> dict | None:
    return next((lab for lab in reversed(state["labs"]) if lab["kind"] == kind and lab.get("checkpoint", "") == checkpoint), None)


if __name__ == "__main__":  # for whoever writes a quiz: which questions are asked outside their lesson?
    for _lesson, _found in questions_of(hints.lesson_pages()).items():
        for _q in _found:
            print(f"{_q.id:<24} {' '.join(_q.open.question.split())}")
