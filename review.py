"""Your daily review: a few questions from lessons you've finished, just before you'd forget them.

    py review.py                    today's questions (about 5 minutes)
    py review.py --more             another round, if you feel like it
    py review.py --status           what's due, and what needs more practice
    py review.py --backup FILE      save a copy of your review history to FILE
    py review.py --restore FILE     put a saved copy back (the current one is kept as state.json.old)

(On macOS / Linux, type python3 instead of py.) A lesson joins the review when `py check.py` says it passes.
Nothing here affects your grades, and missing a day costs nothing.
"""
import argparse
import os
import shutil
import sys
import textwrap
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "grader"))
import game  # noqa: E402
import recall  # noqa: E402

PY = "py" if os.name == "nt" else "python3"


def say(text: str = "", indent: str = "") -> None:
    print(textwrap.fill(text, 90, initial_indent=indent, subsequent_indent=indent, break_long_words=False) if text else "")


def days(n: int) -> str:
    return "tomorrow" if n == 1 else f"in {n} days"


def ask(q: recall.Question) -> str | None:
    """Ask one question; returns the result, or None to stop."""
    say(q.text)
    hinted = False
    while True:
        typed = input("\nYour answer (h = hint, q = stop): ").strip()
        if typed.lower() == "q":
            return None
        if typed.lower() != "h":
            break
        hinted = True
        say(f'It\'s from lesson {q.source}, "{q.title}". Reread "The idea" there, then answer: {q.readme}', "  ")
    print()
    say(f"The course's answer: {q.answer}", "  ")
    while True:
        verdict = input("\nDid you have it? (y = yes, p = partly, n = no, q = stop): ").strip().lower()
        if verdict == "q":
            return None
        if verdict in ("y", "p", "n"):
            break
    if verdict == "n":
        return "wrong"
    return "assisted" if hinted else {"y": "correct", "p": "partial"}[verdict]


def review(state: dict, path: Path, more: bool) -> None:
    today = date.today()
    questions, dependents = recall.load_course(ROOT)
    if not state["lessons"]:
        say(f"Nothing to review yet. Finish a lesson and check it (for example: {PY} check.py 0a). Once it passes, its questions appear here.")
        return
    due = recall.due_questions(questions, dependents, state, today)
    batch = due[:recall.DAILY if more else recall.left_today(state, today)]
    if not batch:
        if due:
            say(f"You've done today's review. {len(due)} more can wait; for another round now: {PY} review.py --more")
        else:
            say("Nothing is due today. Come back tomorrow, or carry on with the next lesson.")
        return
    say(f"{len(batch)} question(s). Answer from memory first: trying to remember is the part that makes it stick. "
        "Your answers aren't saved or graded; you compare them yourself.")
    before = game.standing(set(state["lessons"]), state["reviews"])
    done = 0
    for n, q in enumerate(batch, 1):
        print(f"\n--- {n} of {len(batch)} ---")
        result = ask(q)
        if result is None:
            break
        entry = recall.answer(state, q.id, result, today)
        recall.save(path, state)  # after every question, so stopping halfway loses nothing
        done += 1
        if result == "wrong":
            say(f'That\'s useful to know. Reread "The idea" in {q.readme} when you have a minute.', "  ")
        say(f"You'll see this one again {days(recall.STEPS[entry['step']])}.", "  ")
    print()
    say(f"Done: {done} reviewed." + (" See you tomorrow." if done == len(batch) else " The rest will wait for you."))
    print()
    print("\n".join(game.standing_lines(game.standing(set(state["lessons"]), state["reviews"]), before)))


def status(state: dict) -> None:
    questions, dependents = recall.load_course(ROOT)
    by_id = {q.id: q for q in questions}
    reviews = {i: r for i, r in state["reviews"].items() if i in by_id}
    print(f"Lessons in the review:  {len(state['lessons'])}")
    print(f"Questions due today:    {len(recall.due_questions(questions, dependents, state, date.today()))}")
    print(f"Remembered a month on:  {sum(recall.STEPS[r['step']] > 30 for r in reviews.values())}")
    weak = sorted({by_id[i].source for i, r in reviews.items() if r["result"] != "correct"})
    if weak:
        print(f"Worth rereading:        {', '.join(weak)}")
    if assisted := sorted(state.get("hints", {}).keys() & state["lessons"].keys()):
        print(f"Passed with hints:      {', '.join(assisted)}  (that's fine: try one again without, some other day)")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter, usage=argparse.SUPPRESS)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--more", action="store_true", help=argparse.SUPPRESS)
    group.add_argument("--status", action="store_true", help=argparse.SUPPRESS)
    group.add_argument("--backup", metavar="FILE", type=Path, help=argparse.SUPPRESS)
    group.add_argument("--restore", metavar="FILE", type=Path, help=argparse.SUPPRESS)
    args = parser.parse_args()
    sys.stdout.reconfigure(errors="replace")  # an old Windows terminal can't show every character
    path = recall.state_path(ROOT)
    try:
        if args.restore:
            if not args.restore.is_file():
                raise recall.StateError(f"There's no file called {args.restore}.")
            restored = recall.load(args.restore)
            if path.exists():
                shutil.copy(path, path.with_suffix(".json.old"))
            recall.save(path, restored)
            print(f"Restored from {args.restore}.")
            return 0
        state = recall.load(path)
        if args.backup:
            if args.backup.exists():
                raise recall.StateError(f"{args.backup} already exists. Choose another name.")
            if path.exists():
                shutil.copy(path, args.backup)
                print(f"Saved to {args.backup}.")
            else:
                print("There's no review history to back up yet.")
        elif args.status:
            status(state)
        else:
            review(state, path, args.more)
    except (recall.StateError, OSError) as err:
        print(err)
        return 1
    except (KeyboardInterrupt, EOFError):
        print("\nStopped. Everything you answered is saved.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
