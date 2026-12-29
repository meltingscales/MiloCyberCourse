"""Auto-grader plumbing: turns pytest results into a per-course-item table.

Status meanings:
  PASS  - your result matches the reference solution
  FAIL  - you started this item (no FILLMEIN left in its files) but it's wrong
  TODO  - the item's files still contain FILLMEIN, so it counts as not finished
          (it does not fail the build, so CI stays green while you work)
  MISSING - a file the item needs does not exist; the grader suggests where it went
  SKIP  - could not be graded here (e.g. no gcc / no display); CI will grade it

The Details column starts with a label when the grader can tell what KIND of problem it is:
  SETUP:  a tool or package is missing (not your code: run `py scripts/check_setup.py`)
  SYNTAX: Python (or gcc) can't read the file at all, so nothing else could be checked
  tip: do 0c first.  an earlier lesson this one builds on isn't done yet (grader/progress.py)

`--item=0a,1c` (or `py check.py 0a 1c`; write it with `=`, because with a space pytest takes 0a for a folder before it knows --item) grades only those items; a course id like `course0` or `trackA` grades a whole course.

With the pytest-xdist package, `pytest -n 4 --dist loadgroup` grades in 4 processes at once (CI does). Each worker sends its results
along with the test report (`report.milo`), and the main process collects them in pytest_runtest_logreport.

Set MILO_STRICT=1 to make TODO items count as failures (used by the solutions repo).
"""
from __future__ import annotations

import difflib
import os
import re
import subprocess
import sys
from dataclasses import asdict
from datetime import date
from pathlib import Path

import pytest

import game
import hints
import recall
import report as answers_page
import skills

from helpers import GRADED, ROOT, Answer, SOLUTIONS, STRICT, has_fillmein
from progress import item_status, progress_lines, too_early_tips

RESULTS: dict[str, dict] = {}

# ---------- missing / uncommitted file detection ----------
UPSTREAM = "https://github.com/meltingscales/MiloCyberCourse/blob/main"
WARNINGS: dict[str, str] = {}
MISSING: dict[str, str] = {}
_ALL_FILES: list[Path] | None = None
_SKIP_DIRS = {".git", ".solutions", "__pycache__", ".venv", "node_modules", ".pytest_cache"}


def _repo_files() -> list[Path]:
    global _ALL_FILES
    if _ALL_FILES is None:
        _ALL_FILES = []
        for dirpath, dirnames, filenames in os.walk(ROOT):
            dirnames[:] = [d for d in dirnames if d not in _SKIP_DIRS]
            _ALL_FILES.extend(Path(dirpath) / f for f in filenames)
    return _ALL_FILES


def _git(*args) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)


def suggest_for_missing(rel: str) -> str:
    """Explain a missing file and guess at what happened to it."""
    expected = ROOT / rel
    hints = []
    same_name = [p for p in _repo_files() if p.name.lower() == expected.name.lower()]
    for p in same_name[:2]:
        where = p.relative_to(ROOT).as_posix()
        if p.name != expected.name and p.parent == expected.parent:
            hints.append(f"found {where}: wrong upper/lower case, rename it to {expected.name}")
        else:
            hints.append(f"found {where}: move it to {rel}")
    if not same_name:
        if expected.parent.is_dir():
            close = difflib.get_close_matches(expected.name, [p.name for p in expected.parent.iterdir()], n=1, cutoff=0.6)
            if close:
                hints.append(f"found {close[0]} in the same folder; rename it to {expected.name}?")
        else:
            hints.append(f"the folder {expected.parent.relative_to(ROOT).as_posix()}/ is missing too. Did you move or rename it?")
    deleted = _git("log", "--diff-filter=D", "-1", "--format=%h", "--", rel).stdout.strip()
    if deleted:
        hints.append(f"it was deleted in commit {deleted}; restore it with: git checkout {deleted}^ -- {rel}")
    hints.append(f"a fresh copy is at {UPSTREAM}/{rel}")
    return f"MISSING FILE {rel} (" + "; ".join(hints) + ")"


def _is_untracked(rel: str) -> bool:
    if os.environ.get("GITHUB_ACTIONS"):
        return False  # in CI everything we can see is committed by definition
    proc = _git("ls-files", "--error-unmatch", "--", rel)
    return proc.returncode != 0 and "not a git repository" not in proc.stderr


def pytest_runtest_setup(item):
    marker = item.get_closest_marker("item")
    if marker is None:
        return
    files = marker.kwargs.get("files", ())
    missing = [f for f in files if not (ROOT / f).exists()]
    if missing:
        for f in missing:
            MISSING.setdefault(f, suggest_for_missing(f))
        item.user_properties.append(("missing", True))
        pytest.fail("missing file(s): " + ", ".join(missing) + " (see MISSING FILES below the table)", pytrace=False)
    for f in files:
        if f not in WARNINGS and _is_untracked(f):
            WARNINGS[f] = "exists here but is NOT committed: CI will not see it (git add + git commit + git push)"




# ---------- --item: grade chosen lessons by their exact id (-k matches substrings: -k 2g also hits A2g) ----------
def pytest_addoption(parser):
    parser.addoption("--report", metavar="FILE", help="write the answered questions to an HTML page (grader/report.py)")
    parser.addoption(
        "--item", action="append", default=[], metavar="ID",
        help="grade only these items, by exact id (0a, p4a, A2g) or whole courses (course0, trackA); comma-separated or repeated",
    )


def _numbered(text: str) -> str:
    """A sort key that knows numbers: course2 comes before course10, and E2 before E10."""
    return re.sub(r"\d+", lambda n: n.group().zfill(4), text)


def _course_short(course: str) -> str:
    """course0-computerFoundations -> course0, trackA-architecture -> tracka"""
    return course.split("-", 1)[0].lower()


# Slow, and every test works in its own temporary folder, so they can run at the same time. The other courses' tests run programs inside
# the course folders (helpers.run_py cleans up there), so each of those courses stays together in one process, in order.
PARALLEL_COURSES = {"tracka", "trackf"}


@pytest.hookimpl(tryfirst=True)   # before pytest-xdist reads the groups
def pytest_collection_modifyitems(config, items):
    if config.pluginmanager.hasplugin("xdist"):
        for test in items:
            marker = test.get_closest_marker("item")
            if marker and _course_short(marker.args[0]) not in PARALLEL_COURSES:
                test.add_marker(pytest.mark.xdist_group(marker.args[0]))
    wanted = [w.strip().lower() for opt in config.getoption("item") for w in opt.split(",") if w.strip()]
    if not wanted:
        return
    known_ids, known_courses = set(), set()
    for test in items:
        marker = test.get_closest_marker("item")
        if marker:
            known_ids.add(marker.args[1].lower())
            known_courses |= {marker.args[0].lower(), _course_short(marker.args[0])}
    unknown = [w for w in wanted if w not in known_ids | known_courses]
    if unknown:
        guesses = difflib.get_close_matches(unknown[0], sorted(known_ids | known_courses), n=3, cutoff=0.5)
        raise pytest.UsageError(
            f"there's no lesson or course called {', '.join(unknown)}. Lesson ids look like 0a, 1c or p4a "
            "(see courses/README.md); courses look like course0 or trackA."
            + (f" Did you mean: {', '.join(guesses)}?" if guesses else "")
        )
    selected, deselected = [], []
    for test in items:
        marker = test.get_closest_marker("item")
        hit = marker is not None and (
            marker.args[1].lower() in wanted or marker.args[0].lower() in wanted or _course_short(marker.args[0]) in wanted
        )
        (selected if hit else deselected).append(test)
    if deselected:
        config.hook.pytest_deselected(items=deselected)
        items[:] = selected


@pytest.fixture
def note(request):
    """Call note("text") inside a test to show extra info in the results table."""

    def _note(text: str):
        request.node.user_properties.append(("note", str(text)))

    return _note


# ---------- what KIND of problem is it? (roadmap: failure categories) ----------
_REQUIREMENTS = Path(__file__).resolve().parent.parent / "requirements.txt"
_PACKAGES = {re.split(r"[<>=!~\[ ;]", line.strip())[0].lower()
             for line in (_REQUIREMENTS.read_text(encoding="utf-8").splitlines() if _REQUIREMENTS.is_file() else [])
             if line.strip() and not line.startswith("#")}
_NO_MODULE = re.compile(r"No module named '([\w.]+)'")
_PY = "py" if os.name == "nt" else "python3"
_CHECK_SETUP = rf"{_PY} scripts\check_setup.py" if os.name == "nt" else f"{_PY} scripts/check_setup.py"


def _setup_problem(report) -> str | None:
    """A failure caused by the computer's setup rather than the learner's work."""
    text = str(report.longrepr)
    found = _NO_MODULE.search(text)
    if found and found.group(1).split(".")[0].lower() in _PACKAGES:
        return (f"SETUP: the Python package {found.group(1).split('.')[0]} isn't installed. "
                f"Run: {_PY} -m pip install -r requirements.txt  (then {_CHECK_SETUP})")
    if "reference solutions not found" in text:
        return f"SETUP: the reference solutions folder is missing, so nothing can be compared. Run: {_CHECK_SETUP}"
    return None


def _syntax_problem(files) -> str | None:
    """The first of the item's .py files that Python can't even read, with the line and the code there."""
    for rel in files:
        path = ROOT / rel
        if not rel.endswith(".py") or not path.is_file():
            continue
        try:
            compile(path.read_bytes(), str(path), "exec")
        except SyntaxError as err:
            code = (err.text or "").strip()
            return (f"SYNTAX: {path.name} line {err.lineno}: {err.msg}" + (f"   >>> {code}" if code else "")
                    + "  (Python can't read the file, so nothing else was checked)")
        except ValueError:  # e.g. a null byte: the file isn't really text
            return f"SYNTAX: {path.name} isn't a plain text file (was it saved by a word processor?)"
    return None


def _short_message(report) -> str:
    longrepr = report.longrepr
    if isinstance(longrepr, tuple):  # skip reports: (path, lineno, message)
        message = longrepr[2]
    else:
        crash = getattr(longrepr, "reprcrash", None)
        message = crash.message if crash is not None else str(longrepr)
    for line in str(message).splitlines():
        line = line.strip()
        if line and not line.startswith("assert "):
            for prefix in ("AssertionError: ", "Skipped: "):
                if line.startswith(prefix):
                    line = line[len(prefix):]
            return line
    return str(message).strip().splitlines()[0] if str(message).strip() else ""


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    entry = _entry(item, report)
    if entry:
        files = entry["files"]
        report.milo = {   # plain dicts, lists and strings only: xdist sends this between processes
            "entry": entry,
            "graded": {f: [asdict(a) for a in GRADED[f]] for f in files if f in GRADED},
            "missing": {f: MISSING[f] for f in files if f in MISSING},
            "warnings": {f: WARNINGS[f] for f in files if f in WARNINGS},
        }


def pytest_runtest_logreport(report):
    """In the main process, for every report, wherever the test ran."""
    data = getattr(report, "milo", None)
    if data:
        RESULTS[report.nodeid] = data["entry"]
        GRADED.update({f: [Answer(**a) for a in answers] for f, answers in data["graded"].items()})
        MISSING.update(data["missing"])
        WARNINGS.update(data["warnings"])


def _entry(item, report) -> dict | None:
    """This test's row in the results table, or None when there's nothing to add yet."""
    marker = item.get_closest_marker("item")
    if marker is None or report.when == "teardown":
        return None
    course, item_id, title = marker.args
    files = marker.kwargs.get("files", ())
    if report.when == "setup" and report.passed:
        return None
    # An assessment's second version: optional, so it only shows up once the learner has finished it.
    retakes = [f for f in marker.kwargs.get("retake", ()) if (ROOT / f).exists() and not has_fillmein(f)]
    entry = {"course": course, "id": item_id, "title": title, "test": item.name, "files": [*files, *retakes], "status": "PASS", "detail": ""}

    if report.failed:
        message = _short_message(report)
        label = _setup_problem(report) or _syntax_problem(files)
        if label:
            message = label
        elif "does not compile" in message:  # compile_c's message: gcc couldn't read the C file
            message = "SYNTAX: " + message
        if ("missing", True) in item.user_properties:
            entry["status"], entry["detail"] = "MISSING", message
        elif not STRICT and any(has_fillmein(f) for f in files):
            entry["status"], entry["detail"] = "TODO", "FILLMEIN left: " + message
            report.outcome = "skipped"
            report.longrepr = (str(item.path), item.location[1] or 0, f"TODO (FILLMEIN): {message}")
        else:
            entry["status"], entry["detail"] = "FAIL", message
    elif report.skipped:
        entry["status"], entry["detail"] = "SKIP", _setup_problem(report) or _short_message(report)
    else:
        notes = [value for key, value in item.user_properties if key == "note"]
        entry["status"], entry["detail"] = "PASS", "; ".join(notes)
    return entry


def _table(rows: list[list[str]], widths: list[int]) -> list[str]:
    def fmt(row):
        cells = []
        for cell, width in zip(row, widths):
            cell = str(cell)
            cells.append(cell if len(cell) <= width else cell[: width - 1] + "~")
        return "| " + " | ".join(c.ljust(w) for c, w in zip(cells, widths)) + " |"

    sep = "|-" + "-|-".join("-" * w for w in widths) + "-|"
    return [fmt(rows[0]), sep, *(fmt(r) for r in rows[1:])]


def _check_whole_tree():
    """Every file the solutions repo has under courses/ should exist in the learner repo too."""
    if SOLUTIONS is None or SOLUTIONS == ROOT:
        return
    # A folder with a BUILD-HERE.md is where the learner builds things themselves (e.g. course1's mkdir/mv lesson):
    # the reference shows the finished result, which a fresh skeleton can't have yet, so don't report it as missing.
    build_areas = [p.parent for p in (SOLUTIONS / "courses").rglob("BUILD-HERE.md")]
    # Only files the solutions repo tracks in git: anything else there (a chart a reference program saved, __pycache__)
    # isn't part of the course. Without git (e.g. a downloaded zip), fall back to every file.
    listed = subprocess.run(["git", "ls-files", "-z", "--", "courses"], cwd=SOLUTIONS, capture_output=True, text=True)
    if listed.returncode == 0 and listed.stdout:
        candidates = [SOLUTIONS / rel for rel in listed.stdout.split("\0") if rel]
    else:
        candidates = list((SOLUTIONS / "courses").rglob("*"))
    for path in sorted(candidates):
        if any(area in path.parents for area in build_areas):
            continue
        if path.is_file() and "__pycache__" not in path.parts:
            rel = path.relative_to(SOLUTIONS).as_posix()
            if not (ROOT / rel).exists() and rel not in MISSING:
                WARNINGS[rel] = suggest_for_missing(rel)


def _update_learner(entries, config) -> tuple[list[str], set[str], game.Standing | None, list[skills.Skill]]:
    """Lines about XP, badges and today's review; every lesson ever passed; the standing itself; and the level of each idea.
    Never fails the grading."""
    if config.option.keyword:  # after `-k`, "all its tests passed" may be only some of a lesson's tests
        return [], set(), None, []
    today = date.today()
    state, before, problem, new = recall.empty_state(), None, None, []
    passes = [i for i, s in item_status(entries).items() if s == "PASS"]
    # The history lives on the learner's PC. On GitHub (and for the solutions repo) only this run counts.
    on_pc = not os.environ.get("GITHUB_ACTIONS") and not STRICT and (ROOT / "review.py").is_file()
    lines, ideas = [], []
    try:
        if on_pc:
            path = recall.state_path(ROOT)
            state = recall.load(path)
            before = game.standing_of(state)
        new = [i for i in passes if i not in state["lessons"]]
        if recall.record_passes(state, passes, today) and on_pc:
            recall.save(path, state)
        if on_pc:
            if new and (ROOT / "feedback.py").is_file():
                lines.append(f"How was {new[-1]}? Tell us in a minute (optional, not graded):  {_PY} feedback.py {new[-1]}")
            old = [text for i, text in game.done_before(state).items() if i in {e["id"] for e in entries}]
            if old:
                lines.append(f"Done before, under an old name: {', '.join(old)}. "
                             "Your XP and reviews stay; the lesson has new parts, so it's open again.")
            questions, dependents = recall.load_course(ROOT)
            if config.getoption("report"):  # not on GitHub: hints, reviews and sign-offs are only known on the learner's PC
                ideas = skills.skills(state, questions)
            due = min(len(recall.due_questions(questions, dependents, state, today)), recall.left_today(state, today))
            if due:
                lines.append(f"Daily quest: {due} review question(s) are due. When you're ready:  {_PY} review.py")
    except (recall.StateError, OSError) as err:
        problem = f"Your review history was skipped: {err}"
    passed = set(state["lessons"]) | set(passes)
    now = game.standing(passed, state["reviews"], state["renamed"])
    return game.standing_lines(now, before) + lines + ([problem] if problem else []), passed, now, ideas


def pytest_terminal_summary(terminalreporter):
    if not RESULTS:
        return
    _check_whole_tree()
    if sys.version_info < (3, 12):
        WARNINGS["Python"] = (f"SETUP: this is Python {sys.version_info.major}.{sys.version_info.minor}; the course needs 3.12 "
                              f"or newer, so some results above may be wrong. Run: {_CHECK_SETUP}")
    entries = sorted(RESULTS.values(), key=lambda e: (_numbered(e["course"]), _numbered(e["id"]), e["test"]))
    too_early_tips(entries)
    progress = progress_lines(entries)
    game_lines, passed, standing, ideas = _update_learner(entries, terminalreporter.config)
    header = ["Course", "Item", "Title", "Test", "Status", "Details / hint"]
    rows = [header] + [[e["course"], e["id"], e["title"], e["test"], e["status"], e["detail"]] for e in entries]
    widths = [max(len(str(r[i])) for r in rows) for i in range(len(header))]
    widths = [min(w, cap) for w, cap in zip(widths, (26, 6, 26, 34, 7, 90))]

    counts = {s: sum(e["status"] == s for e in entries) for s in ("PASS", "FAIL", "MISSING", "TODO", "SKIP")}
    tr = terminalreporter
    tr.write_sep("=", "MILO CYBER COURSE - AUTO-GRADER RESULTS")
    for line in _table(rows, widths):
        tr.write_line(line)
    tr.write_line("")
    tr.write_line(
        f"PASS {counts['PASS']}  FAIL {counts['FAIL']}  MISSING {counts['MISSING']}  TODO {counts['TODO']}  SKIP {counts['SKIP']}"
        f"   ({counts['PASS']}/{len(entries)} done)"
    )
    what_now = [] if STRICT else hints.next_steps(entries)
    if what_now:
        tr.write_sep("-", "WHAT NOW")
        for line in what_now:
            tr.write_line(line)
    if progress:
        tr.write_sep("-", "YOUR PROGRESS")
        for line in progress:
            tr.write_line(line)
    if game_lines:
        tr.write_sep("-", "XP AND BADGES")
        for line in game_lines:
            tr.write_line(line)
    if page := terminalreporter.config.getoption("report"):
        answers_page.write(Path(page), entries, passed, standing, ideas)
        tr.write_line("")
        tr.write_line(f"Your answers as a web page: {page}  (open it in your browser)")
    if MISSING:
        tr.write_sep("-", "MISSING FILES")
        for msg in MISSING.values():
            tr.write_line(msg, red=True)
    if WARNINGS:
        tr.write_sep("-", "WARNINGS")
        for rel, msg in WARNINGS.items():
            tr.write_line(f"{rel}: {msg}", yellow=True)

    summary_file = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary_file:
        icon = {"PASS": "✅", "FAIL": "❌", "MISSING": "🚫", "TODO": "📝", "SKIP": "⏭️"}
        with open(summary_file, "a", encoding="utf-8") as fh:
            fh.write("## Milo Cyber Course - auto-grader results\n\n")
            fh.write(
                f"**{counts['PASS']}/{len(entries)} done** - PASS {counts['PASS']}, FAIL {counts['FAIL']}, MISSING {counts['MISSING']}, "
                f"TODO {counts['TODO']}, SKIP {counts['SKIP']}\n\n"
            )
            if what_now:
                fh.write("### 🔎 What now\n\n```\n" + "\n".join(what_now) + "\n```\n\n")
            if progress:
                fh.write("### 🧭 Your progress\n\n```\n" + "\n".join(progress) + "\n```\n\n")
            if game_lines:
                fh.write("### ⭐ XP and badges\n\n```\n" + "\n".join(game_lines) + "\n```\n\n")
            if MISSING:
                fh.write("### 🚫 Missing files\n\n" + "".join(f"- {m}\n" for m in MISSING.values()) + "\n")
            if WARNINGS:
                fh.write("### ⚠️ Warnings\n\n" + "".join(f"- `{r}`: {m}\n" for r, m in WARNINGS.items()) + "\n")
            fh.write("| Course | Item | Title | Test | Status | Details / hint |\n|---|---|---|---|---|---|\n")
            for e in entries:
                detail = str(e["detail"]).replace("|", "\\|")
                fh.write(
                    f"| {e['course']} | {e['id']} | {e['title']} | `{e['test']}` | "
                    f"{icon[e['status']]} {e['status']} | {detail} |\n"
                )
