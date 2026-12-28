"""Hints in layers: `py check.py 0b --hint` shows one more hint each time, for one question that isn't right yet.

    1  a nudge               the question's `#hint` line in the reference answers
    2  where to look         the part of the lesson that explains it
    3  a piece of the answer fewer choices to pick from, or the first letters
    4  the answer            only after typing yes

Nobody has to write anything extra for a lesson: layers 2 to 4 are made from the lesson page, the question and the reference answer.
An assessment (`quiz_a.txt`, `case_b.txt`) stops after layer 2, because rereading and version B are its help.
How far the learner went is kept in the state file (recall.py) as {"hints": {"0b": {"answers.txt#q2": 3}}}. It means "assisted", costs no XP,
and only shows up in `py review.py --status` and `py feedback.py --export`.
next_steps() is what the grader prints under the table when something is wrong.
"""
from __future__ import annotations

import os
import re
import sys
import tomllib
import zlib
from dataclasses import dataclass
from pathlib import Path

import recall
from helpers import GRADED, ROOT, SOLUTIONS, check_answers, read_answers, read_text_any
from report import question_texts

PY = "py" if os.name == "nt" else "python3"
LAYERS = ("a nudge", "where to look", "a piece of the answer", "the answer")
ASSESSMENT = re.compile(r"_[ab]\.txt$")
CURRICULUM = Path(__file__).resolve().parent.parent / "curriculum.toml"


@dataclass(frozen=True)
class Open:
    """A question that isn't right yet."""
    file: Path
    key: str
    status: str     # "wrong" or "empty"
    question: str
    accepted: str   # the first answer the reference accepts
    nudge: str

    @property
    def id(self) -> str:
        return f"{self.file.name}#{self.key}"


def lesson_pages() -> dict[str, Path]:
    """{lesson id: its README.md} for every lesson that has a folder of its own."""
    courses = tomllib.loads(CURRICULUM.read_text(encoding="utf-8"))["course"]
    return {item["id"]: page for course in courses for item in course.get("item", [])
            for page in (ROOT / "courses" / course["folder"]).glob(f"{item['id']}_*/README.md")}


def _question_files(folder: Path) -> list[Path]:
    """The lesson's question files that have hints. Of an assessment, version B only counts once the learner has started it."""
    files = []
    for path in sorted(folder.glob("*.txt")):
        ref = SOLUTIONS / path.relative_to(ROOT)
        if ref.is_file() and "\n#hint " in ref.read_text(encoding="utf-8"):
            started = any(a and "FILLMEIN" not in a for a in read_answers(path)[0].values())
            if started or not path.name.endswith("_b.txt"):
                files.append(path)
    return files


def open_questions(files: list[Path]) -> list[Open]:
    """Wrong answers first: the learner has already tried those."""
    found = []
    for path in files:
        rel = path.relative_to(ROOT).as_posix()
        try:
            check_answers(rel)
        except AssertionError:
            pass
        texts = question_texts(read_text_any(path))
        answers, hints = read_answers(SOLUTIONS / rel)
        found += [Open(path, a.name, a.status, texts.get(a.name, a.name), answers[a.name].split("|")[0].strip(), hints.get(a.name, ""))
                  for a in GRADED[rel] if a.status != "right"]
    return sorted(found, key=lambda q: q.status != "wrong")


# ---------------------------------------------------------------- the layers
def _plain(markdown: str) -> str:
    text = re.sub(r"^```mermaid\n.*?^```\n?", "", markdown, flags=re.S | re.M)
    text = re.sub(r"!\[[^]]*]\([^)]*\)\n*", "", text)
    text = re.sub(r"\[([^]]*)]\([^)]*\)", r"\1", text).replace("**", "")
    return re.sub(r"\n{3,}", "\n\n", text).strip()


def _where(q: Open, lesson: str, pages: dict[str, Path]) -> str:
    """The page and section that explain it, with the text itself when the nudge names a numbered part."""
    named = re.match(r"(\w+): ", q.nudge)
    page = pages.get(named.group(1) if named else lesson, pages[lesson])
    text = page.read_text(encoding="utf-8")
    section = next((s for s in ("New words", "Your turn", "Example") if s in q.nudge), "The idea")
    where = f'Open {page.relative_to(ROOT).as_posix()} and read "{section}" again.'
    part = re.search(r"part (\d)", q.nudge)
    if part and section == "The idea":
        found = re.search(rf"^\*\*{part.group(1)}\. .*?(?=^\*\*\d\. |^## )", text, re.S | re.M)
        if found:
            return f"{where} This is the part you need:\n\n" + "\n".join("  " + line for line in _plain(found.group()).splitlines())
    return where


def choices(q: Open) -> dict[str, str]:
    """{what to write: its text} for a question with choices, else {}."""
    letters = dict(re.findall(r"(?:^|\s)([a-h])\)\s+(.*?)(?=\s+[a-h]\)\s|\Z)", q.question, re.S))
    if q.accepted in letters:
        return {k: " ".join(v.split()) for k, v in letters.items()}
    listed = re.findall(r"\(([^()]+)\)", q.question) + re.findall(r"^(\w+ or \w+):", q.question)
    for group in listed:
        words = [w.strip() for w in re.split(r" / |, | or ", group)]
        if len(words) > 1 and q.accepted.lower() in [w.lower() for w in words]:
            return dict.fromkeys(words, "")
    return {}


def _piece(q: Open) -> str:
    options = choices(q)
    if len(options) == 2:
        return "There are only two choices. Say out loud what would have to be true for each of them, and compare that with the part above."
    if options:
        wrong = [o for o in options if o.lower() != q.accepted.lower()]
        keep = {q.accepted.lower(), wrong[zlib.crc32(q.question.encode()) % len(wrong)].lower()}
        return "It's one of these two:\n" + "\n".join(f"  {o}" + (f") {text}" if text else "") for o, text in options.items() if o.lower() in keep)
    if len(q.accepted) == 1:
        return "The answer is one single " + ("digit." if q.accepted.isdigit() else "character.")
    return "The answer looks like this, with a _ for each missing letter or digit:\n  " + re.sub(r"(?<=\w)\w", "_", q.accepted)


def _answer(q: Open) -> str:
    text = choices(q).get(q.accepted, "")
    return f"The answer: {q.accepted}" + (f") {text}" if text else "") + ("\nWhy: " + q.nudge if q.nudge else "")


def layer(q: Open, number: int, lesson: str, pages: dict[str, Path]) -> str:
    if number == 1:
        return q.nudge or "Read the question once more, word by word. What exactly does it ask for?"
    return (_where(q, lesson, pages) if number == 2 else _piece(q) if number == 3 else _answer(q))


# ---------------------------------------------------------------- the command
def _sure() -> bool:
    print("The next hint is the answer itself. You'll remember it better if you try once more first.")
    try:
        return input("Type yes to see the answer, or press Enter to go back: ").strip().lower() == "yes"
    except (EOFError, KeyboardInterrupt):
        print()
        return False


def main(args: list[str]) -> int:
    sys.stdout.reconfigure(errors="replace")  # an old Windows terminal can't show every character
    if not 1 <= len(args) <= 2:
        print(f"Hints are for one lesson at a time:   {PY} check.py 0b --hint\nOr for one question of it:            {PY} check.py 0b q2 --hint")
        return 1
    if SOLUTIONS is None:
        print(f"SETUP: the reference solutions folder is missing, so there are no hints. Run:  {PY} scripts/check_setup.py")
        return 1
    pages = lesson_pages()
    lesson = next((i for i in pages if i.lower() == args[0].lower()), None)
    if lesson is None:
        print(f'There are no hints for "{args[0]}". Use a lesson\'s short name, for example:  {PY} check.py 0b --hint')
        return 1
    page = pages[lesson]
    files = _question_files(page.parent)
    if not files:
        print(f"{lesson} has no step-by-step hints: they're for lessons with a file of questions.\n"
              f"Look at the last column of the grader's table, and at the mistakes on the lesson's page:  {page.relative_to(ROOT).as_posix()}")
        return 0
    questions = open_questions(files)
    if len(args) == 2:
        known = {k for f in files for k in read_answers(f)[0]}
        if args[1].lower() not in known:
            print(f'{lesson} has no question "{args[1]}". It has: {", ".join(sorted(known, key=lambda k: (len(k), k)))}')
            return 1
        questions = [q for q in questions if q.key == args[1].lower()]
    if not questions:
        print(f"{args[1] if len(args) == 2 else 'Every answer in ' + lesson} is right. No hint needed!")
        return 0

    q = questions[0]
    last = 2 if ASSESSMENT.search(q.file.name) else len(LAYERS)
    path = recall.state_path(ROOT)
    try:
        state = recall.load(path)
        used = state.setdefault("hints", {}).setdefault(lesson, {})
        seen = used.get(q.id, 0)
        number = min(seen + 1, last)
        print(f"{lesson}, {q.key} in {q.file.name}" + ("" if q.status == "wrong" else " (no answer yet)") + f"\n\n{q.question}\n")
        for n in range(1, min(number, 3) + 1):
            print(f"Hint {n} of {last}, {LAYERS[n - 1]}:\n{layer(q, n, lesson, pages)}\n")
        if number == 4:
            if not _sure():
                return 0
            print(f"\n{layer(q, 4, lesson, pages)}\n\nBefore you write it down: say in your own words why it's right.")
        if number > seen:
            used[q.id] = number
            recall.save(path, state)
    except (recall.StateError, OSError) as err:
        print(err)
        return 1
    if last == 2 and number == 2:
        print("This is an assessment, so the hints stop here. Reread that lesson, then fix your answer or do version B.")
    elif number < last:
        print(f"Try again, save, and check:  {PY} check.py {lesson}\nStill stuck? Run the same command for the next hint. Using hints costs nothing.")
    return 0


def next_steps(entries) -> list[str]:
    """What to do about the first few lessons that failed: the page section, the hints, and how to try again."""
    failed = list(dict.fromkeys(e["id"] for e in entries if e["status"] == "FAIL"))
    if not failed:
        return []
    pages, lines = lesson_pages(), []
    for lesson in failed[:3]:
        lines.append(f"{lesson}  Try again after a change:  {PY} check.py {lesson}")
        if page := pages.get(lesson):
            section = re.search(r"^## (Common (?:mistakes|errors))", page.read_text(encoding="utf-8"), re.M)
            if section:
                lines.append(f'    Usual problems, and what to do: "{section.group(1)}" in {page.relative_to(ROOT).as_posix()}')
            if SOLUTIONS and _question_files(page.parent):
                lines.append(f"    A hint, one step at a time:  {PY} check.py {lesson} --hint")
    if len(failed) > 3:
        lines.append(f"({len(failed) - 3} more: one lesson at a time is easier)")
    lines.append("Start a file over: in GitHub Desktop, right-click it > Discard changes. It goes back to your last commit.")
    return lines
