"""Tell us how a lesson went: six quick questions, about a minute.

    py feedback.py 0a          give feedback on one lesson (here: 0a)
    py feedback.py --export    show everything you've written, ready to copy and send to your mentor

(On macOS / Linux, type python3 instead of py.) Every question can be skipped with Enter, and nothing here affects
your grades or XP. Your feedback is saved only on this PC until you send it yourself. If a lesson was confusing,
the lesson probably needs fixing: this is how we find out where.
"""
import argparse
import os
import subprocess
import sys
import tomllib
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "grader"))
import recall  # noqa: E402

PY = "py" if os.name == "nt" else "python3"
# (key, question, options): no options = answer in your own words; "challenges" allows several.
QUESTIONS = [
    ("clarity", "How clear was the explanation?", ["very confusing", "unclear", "adequate", "clear", "very clear"]),
    ("difficulty", "How difficult was the lesson?", ["too easy", "about right", "challenging but manageable", "overwhelming"]),
    ("challenges", "What made it challenging? Pick all that fit, for example: 1 4",
     ["words I didn't know", "it needed something I hadn't learned yet", "too many new ideas at once", "unclear instructions",
      "not enough examples or pictures", "setup or technical problems", "the grader's feedback", "not enough practice"]),
    ("stuck", "Where did you get stuck? (a step, a command, an idea, an error message)", None),
    ("help", "What would have helped? (a picture, an example, a hint, an earlier lesson)", None),
    ("independent", "Could you finish on your own?", ["yes", "yes, with hints", "with my mentor's help", "not yet"]),
]


class Stop(Exception):
    """The learner typed q."""


def lessons() -> dict[str, str]:
    courses = tomllib.loads((ROOT / "curriculum.toml").read_text(encoding="utf-8"))["course"]
    return {i["id"]: i["title"] for c in courses for i in c.get("item", [])}


def course_version() -> str:
    """The commit this copy is on, so we know which text the feedback is about. Empty when git isn't available."""
    try:
        run = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True, timeout=10)
    except (OSError, subprocess.TimeoutExpired):
        return ""
    return run.stdout.strip() if run.returncode == 0 else ""


def ask(key: str, question: str, options: list[str] | None):
    """The answer as text (a list for "challenges"), or None when skipped."""
    print(f"\n{question}")
    for n, option in enumerate(options or [], 1):
        print(f"  {n}  {option}")
    while True:
        typed = input("> ").strip()
        if typed.lower() == "q":
            raise Stop
        if not typed or options is None:
            return typed or None
        picks = typed.replace(",", " ").split()
        if all(p in map(str, range(1, len(options) + 1)) for p in picks) and (key == "challenges" or len(picks) == 1):
            chosen = [options[n - 1] for n in sorted({int(p) for p in picks})]
            return chosen if key == "challenges" else chosen[0]
        several = ", or several with spaces between them" if key == "challenges" else ""
        print(f"Type a number from 1 to {len(options)}{several}. Enter skips the question.")


def give(lesson: str, title: str, path: Path) -> None:
    state = recall.load(path)  # first, so a damaged file is reported before anyone types anything
    print(f"Feedback on {lesson}: {title}")
    print("Six questions, about a minute. Enter skips a question, q stops. It isn't graded.")
    print("Please leave out passwords, work or client information, and private details.")
    answers = {}
    try:
        for key, question, options in QUESTIONS:
            answer = ask(key, question, options)
            if answer:
                answers[key] = answer
    except (Stop, KeyboardInterrupt, EOFError):
        print("\nStopped.")
    if not answers:
        print("\nNothing to save. That's fine too.")
        return
    entry = {"lesson": lesson, "date": date.today().isoformat(), "version": course_version(), "answers": answers}
    state.setdefault("feedback", []).append(entry)
    recall.save(path, state)
    print(f"\nThank you! Saved on this PC. To send it to your mentor:  {PY} feedback.py --export")


def export(path: Path) -> None:
    state = recall.load(path)
    entries, hints = state.get("feedback", []), state.get("hints", {})
    if not entries:
        print(f"No feedback yet. After a lesson, try:  {PY} feedback.py 0a")
        return
    titles = lessons()
    print("Copy everything below and send it to your mentor. Read it through first: leave out anything private.\n")
    for entry in entries:
        version = f", course version {entry['version']}" if entry["version"] else ""
        was = f", then called {entry['was']}" if entry.get("was") else ""
        print(f"{entry['lesson']}{was}: {titles.get(entry['lesson'], '(older lesson)')} ({entry['date']}{version})")
        for key, question, _ in QUESTIONS:
            if key in entry["answers"]:
                answer = entry["answers"][key]
                print(f"  {question.split('?')[0]}? {'; '.join(answer) if isinstance(answer, list) else answer}")
        if used := hints.get(entry["lesson"]):
            print(f"  Hints used: {', '.join(f'{q} ({n})' for q, n in sorted(used.items()))}")
        print()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter, usage=argparse.SUPPRESS)
    parser.add_argument("lesson", nargs="?", help=argparse.SUPPRESS)
    parser.add_argument("--export", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args()
    sys.stdout.reconfigure(errors="replace")  # an old Windows terminal can't show every character
    path = recall.state_path(ROOT)
    try:
        if args.export:
            export(path)
            return 0
        if not args.lesson:
            print(__doc__)
            return 0
        titles = lessons()
        lesson = next((i for i in titles if i.lower() == args.lesson.lower()), None)
        if lesson is None:
            print(f'There\'s no lesson called "{args.lesson}". Use the short name at the start of its title, for example:  {PY} feedback.py 0a')
            return 1
        give(lesson, titles[lesson], path)
    except (recall.StateError, OSError) as err:
        print(err)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
