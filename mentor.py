"""For mentors: sign off a checkpoint or a project, together with the learner, on the learner's PC.

    py mentor.py               the checkpoints, and what's signed off already
    py mentor.py networking    sign off a checkpoint
    py mentor.py 7k            sign off a project or an assessment
    py mentor.py --export      print every sign-off

(On macOS / Linux, type python3 instead of py.) You choose a level for four things: reasoning, accuracy, safety and communication.
A sign-off is saved in a file on this PC (.milo/state.json), without a password or a signature: it's an honor system.
It gives no XP. It counts as evidence that an idea has reached the level "Transfer" (py review.py --status).
What to ask, and examples of the levels: docs/MENTOR-GUIDE.md
"""
import argparse
import os
import sys
import textwrap
import tomllib
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "grader"))
import recall  # noqa: E402
import skills  # noqa: E402

PY = "py" if os.name == "nt" else "python3"
# {what: (question for the mentor, what levels 1, 2 and 3 look like)}
RUBRIC = {
    "reasoning": ("Can they say why, and what they'd check next?", [
        "does the steps, but can't say why yet",
        "explains why, after a question or a nudge",
        "explains the choice without being asked, and what would change it"]),
    "accuracy": ("Is the result right?", [
        "an important part is wrong or missing",
        "right where it matters, with small mistakes",
        "right, and checked by themselves"]),
    "safety": ("Did they stay within what's allowed, and protect data and evidence?", [
        "needed to be stopped or reminded",
        "stayed within the rules, after asking or a reminder at most",
        "brought up permission, backups or evidence themselves"]),
    "communication": ("Could somebody else act on what they said or wrote?", [
        "hard to follow without the learner's help",
        "clear, but a colleague would still have questions",
        "short, clear, and facts kept apart from guesses"]),
}


def say(text: str, indent: str = "") -> None:
    print(textwrap.fill(text, 90, initial_indent=indent, subsequent_indent=indent + "  " if indent else "", break_long_words=False))


def targets() -> tuple[dict[str, str], dict[str, str]]:
    """({checkpoint: title}, {lesson: title}): what can be signed off."""
    data = tomllib.loads((ROOT / "curriculum.toml").read_text(encoding="utf-8"))
    return ({c["id"]: c["title"] for c in data["checkpoint"]},
            {i["id"]: f"{i['title']} ({c['title']})" for c in data["course"] for i in c.get("item", [])})


def overview(state: dict) -> None:
    checkpoints, _ = targets()
    signed = {s["for"]: s["date"] for s in state["signoffs"]}
    print("Mentor checkpoints:")
    for cid, title in checkpoints.items():
        print(f"  {'signed off ' + signed[cid] if cid in signed else '-':<22} {cid}: {title}")
    if others := [f"{t} ({d})" for t, d in signed.items() if t not in checkpoints]:
        say(f"Projects and assessments signed off: {', '.join(others)}")
    print(f"\nSign one off, together, on the learner's PC:  {PY} mentor.py networking   (or a project: {PY} mentor.py 7k)")
    print("What to ask, and what the levels mean: docs/MENTOR-GUIDE.md")


def evidence(state: dict, target: str) -> None:
    """What the course already knows about it, so that the talk can go where it's needed."""
    lessons = skills.covered_by(target)
    passed = lessons & state["lessons"].keys()
    if lessons != {target} or target not in targets()[0]:
        print(f"  Lessons passed:    {len(passed)} of {len(lessons)}")
    if hinted := sorted(lessons & state["hints"].keys()):
        print(f"  Hints used in:     {', '.join(hinted)}")
    review = next((lab for lab in reversed(state["labs"]) if lab.get("checkpoint") == target), None)
    if review:
        right, total = (sum(a[n] for a in review["answers"].values()) for n in (0, 1))
        missed = [i for i, (r, t) in review["answers"].items() if r < t]
        print(f"  Checkpoint review: {right} of {total} right, on {review['date']}" + (f"; missed something about {', '.join(missed)}" if missed else ""))
    elif target in targets()[0] and target != "setup":
        print(f"  Checkpoint review: not done yet ({PY} review.py --checkpoint {target})")
    if stuck := [f"{e['lesson']}: {e['answers']['stuck']}" for e in state["feedback"] if e["lesson"] in lessons and e["answers"].get("stuck")]:
        say(f"Got stuck at:      {' / '.join(stuck)}", "  ")


def sign_off(state: dict, path: Path, target: str, title: str) -> None:
    print(f"Sign-off: {target}, {title}\n")
    evidence(state, target)
    print("\nFour questions, 1 to 3. q stops, and then nothing is saved.")
    levels = {}
    for what, (question, meanings) in RUBRIC.items():
        print(f"\n{what.capitalize()}: {question}")
        for n, meaning in enumerate(meanings, 1):
            print(f"  {n}  {meaning}")
        while what not in levels:
            typed = input("> ").strip().lower()
            if typed == "q":
                print("Stopped. Nothing was saved.")
                return
            if typed in ("1", "2", "3"):
                levels[what] = int(typed)
            else:
                print("Type 1, 2 or 3.")
    note = input("\nA short note, for example what to practice next (Enter = none; no passwords or private details):\n> ").strip()
    state["signoffs"].append({"for": target, "date": date.today().isoformat(), "levels": levels} | ({"note": note} if note else {}))
    recall.save(path, state)
    print("\nSaved on this PC.")
    low = [what for what, level in levels.items() if level == 1]
    if low:
        say(f"Worth another round later: {', '.join(low)}. You can sign off again whenever you like; a new one never removes an older one.")


def export(state: dict) -> None:
    if not state["signoffs"]:
        print(f"Nothing is signed off yet. Start with:  {PY} mentor.py")
        return
    checkpoints, lessons = targets()
    print("Sign-offs, as written on this PC (an honor system: anybody who can open the file can change it)\n")
    for s in state["signoffs"]:
        print(f"{s['for']}: {checkpoints.get(s['for']) or lessons.get(s['for'], '(older lesson)')} ({s['date']})")
        for what, (_, meanings) in RUBRIC.items():
            print(f"  {what:<14} {s['levels'][what]} of 3   {meanings[s['levels'][what] - 1]}")
        if s.get("note"):
            say(f"note: {s['note']}", "  ")
        print()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter, usage=argparse.SUPPRESS)
    parser.add_argument("target", nargs="?", help=argparse.SUPPRESS)
    parser.add_argument("--export", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args()
    sys.stdout.reconfigure(errors="replace")  # an old Windows terminal can't show every character
    path = recall.state_path(ROOT)
    try:
        state = recall.load(path)
        if args.export:
            export(state)
        elif not args.target:
            overview(state)
        else:
            known = targets()[0] | targets()[1]
            target = next((t for t in known if t.lower() == args.target.lower()), None)
            if target is None:
                print(f'There\'s no checkpoint or lesson called "{args.target}".\n')
                overview(state)
                return 1
            sign_off(state, path, target, known[target])
    except (recall.StateError, OSError) as err:
        print(err)
        return 1
    except (KeyboardInterrupt, EOFError):
        print("\nStopped. Nothing was saved.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
