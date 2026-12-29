"""Your daily review: a few questions from lessons you've finished, just before you'd forget them.

    py review.py                    today's questions (about 5 minutes)
    py review.py --more             another round, if you feel like it
    py review.py --status           what's due, what needs more practice, and how far you've come with each idea
    py review.py --mixed            the weekly mixed lab: 10 questions from every course you've finished
    py review.py --checkpoint terminal    a review of everything up to a mentor checkpoint (leave out the name to see them all)
    py review.py --backup FILE      save a copy of your review history to FILE
    py review.py --restore FILE     put a saved copy back (the current one is kept as state.json.old)

(On macOS / Linux, type python3 instead of py.) A lesson joins the review when `py check.py` says it passes.
The longer you've known something, the more a review asks: first to remember it, then to explain it, then a quiz question.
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
import skills  # noqa: E402

PY = "py" if os.name == "nt" else "python3"


def say(text: str = "", indent: str = "") -> None:
    print(textwrap.fill(text, 90, initial_indent=indent, subsequent_indent=indent, break_long_words=False) if text else "")


def days(n: int) -> str:
    return "tomorrow" if n == 1 else f"in {n} days"


def quiz_lab():
    """grader/lab.py, or None when the quizzes can't be used here: it needs pytest's package and the solutions folder, the daily review doesn't."""
    try:
        import lab
        return lab if lab.hints.SOLUTIONS else None
    except ImportError:
        return None


def ask_quiz(q, hint: str | None) -> str | None:
    """A multiple-choice question, checked right away: "correct", "assisted", "wrong", or None to stop."""
    import hints
    print(q.open.question)
    options, hinted = [o.lower() for o in hints.choices(q.open)], False
    prompt = "\nYour answer (? = I don't know, " + ("h = hint, " if hint else "") + "q = stop): "
    while True:
        typed = input(prompt).strip().rstrip(").").lower()
        if typed == "q" and "q" not in options:
            return None
        if typed == "h" and hint and "h" not in options:
            hinted = True
            say(hint, "  ")
        elif typed == "?" or typed in options:
            break
        else:
            say(f"Type one of these: {', '.join(options)}")
    if q.right(typed):
        say("Right!", "  ")
        return "assisted" if hinted else "correct"
    say(f"Not this time. The answer: {q.answer}", "  ")
    return "wrong"


def ask(q: recall.Question, stage: str = "recall", quiz=None) -> str | None:
    """Ask one question; returns the result, or None to stop."""
    hint = f'It\'s from lesson {q.source}, "{q.title}". Reread "The idea" there, then answer: {q.readme}'
    if quiz:
        say(f'You\'ve known this for a while, so here\'s a quiz question about the same lesson ({q.source}, "{q.title}"). No looking it up!')
        print()
        return ask_quiz(quiz, hint)
    if stage == "explain":
        say("You know this one, so go a step further: explain it to a colleague who has never heard of it, and give an example of your own.")
        print()
    say(q.text)
    hinted = False
    while True:
        typed = input("\nYour answer (h = hint, q = stop): ").strip()
        if typed.lower() == "q":
            return None
        if typed.lower() != "h":
            break
        hinted = True
        say(hint, "  ")
    print()
    say(f"The course's answer: {q.answer}", "  ")
    while True:
        asked = "Did your explanation say that, with an example that fits?" if stage == "explain" else "Did you have it?"
        verdict = input(f"\n{asked} (y = yes, p = partly, n = no, q = stop): ").strip().lower()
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
    before = game.standing_of(state)
    done, lab = 0, quiz_lab() if any(recall.stage(state["reviews"].get(q.id)) == "quiz" for q in batch) else None
    for n, q in enumerate(batch, 1):
        print(f"\n--- {n} of {len(batch)} ---")
        entry = state["reviews"].get(q.id)
        stage = recall.stage(entry)
        # without a quiz question that stands on its own (or without the solutions folder), explaining it is the hardest kind
        quiz = lab.one_about(q.source, entry["step"] + entry["misses"] + today.toordinal()) if stage == "quiz" and lab else None
        result = ask(q, "explain" if stage == "quiz" else stage, quiz)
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
    print("\n".join(game.standing_lines(game.standing_of(state), before) + game.quest_lines(state, today)))


def play_lab(state: dict, path: Path, checkpoint: str | None) -> int:
    """The weekly mixed lab, or (with `checkpoint`) the review before a mentor checkpoint."""
    try:
        import lab
    except ImportError:
        say(f"The grader (pytest) isn't installed for this Python, and the quizzes need it. Run the setup check: {PY} scripts/check_setup.py")
        return 1
    today = date.today()
    known = lab.checkpoints()
    if checkpoint is not None and checkpoint.lower() not in known:
        if checkpoint:
            print(f'There\'s no checkpoint called "{checkpoint}".')
        print("The mentor checkpoints:")
        for cid, title in known.items():
            print(f"  {cid:<22} {title}")
        print(f"For example:  {PY} review.py --checkpoint terminal")
        return 1 if checkpoint else 0
    checkpoint = (checkpoint or "").lower()
    try:
        if checkpoint:
            questions, notes = lab.before_checkpoint(state, checkpoint, today)
            say(f"Checkpoint review: {known[checkpoint]}. {len(questions)} question(s) from every course up to here. Afterwards, show the result to your mentor.")
            for note in notes:
                say(note)
        else:
            questions = lab.mixed(state, today)
            last = lab.latest(state, "mixed")
            if last and date.fromisoformat(last["date"]).isocalendar()[:2] == today.isocalendar()[:2]:
                say(f"You already did a mixed lab this week ({lab.score(last)}), so this one is extra. It has other questions.")
            say(f"The weekly mixed lab: {len(questions)} question(s) from the courses you've finished, all mixed up.")
    except lab.NotPossible as err:
        say(str(err))
        return 1 if str(err).startswith("SETUP") else 0
    say("Answer from memory, without looking anything up. It isn't graded, and it changes nothing in your XP or your daily review.")
    course_of = lab.course_titles()
    results = []
    try:
        for n, q in enumerate(questions, 1):
            print(f"\n--- {n} of {len(questions)}: {course_of[q.lesson]} ---")
            result = ask_quiz(q, None)
            if result is None:
                break
            results.append((q, result == "correct"))
    except (KeyboardInterrupt, EOFError):
        print("\nStopped.")
    if not results:
        print("\nNothing to save.")
        return 0
    done = lab.entry("checkpoint" if checkpoint else "mixed", today, questions, results, checkpoint)
    state["labs"].append(done)
    recall.save(path, state)
    print(f"\nResult: {lab.score(done)}")
    print("\n".join(lab.result_lines(done)))
    say("What you missed is what you now know to look at again. Saved on this PC.")
    print("\n".join(game.quest_lines(state, today)))
    return 0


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
    if again := game.done_before(state):
        print(f"Done before:            {', '.join(again.values())}  (your XP stays; the lesson has new parts)")
    for lab in state["labs"][-1:]:
        right, total = (sum(a[n] for a in lab["answers"].values()) for n in (0, 1))
        print(f"Last mixed questions:   {right} of {total} right, on {lab['date']}" + (f" (checkpoint {lab['checkpoint']})" if lab.get("checkpoint") else ""))
    for signoff in state["signoffs"][-1:]:
        print(f"Last mentor sign-off:   {signoff['for']}, on {signoff['date']}")
    print("\n".join(["", *skills.lines(state, questions), *game.quest_lines(state, date.today(), with_done=True)]).rstrip())


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter, usage=argparse.SUPPRESS)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--more", action="store_true", help=argparse.SUPPRESS)
    group.add_argument("--status", action="store_true", help=argparse.SUPPRESS)
    group.add_argument("--mixed", action="store_true", help=argparse.SUPPRESS)
    group.add_argument("--checkpoint", metavar="NAME", nargs="?", const="", help=argparse.SUPPRESS)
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
        elif args.mixed or args.checkpoint is not None:
            return play_lab(state, path, args.checkpoint)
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
