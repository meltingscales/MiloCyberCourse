"""Auto-grader plumbing: turns pytest results into a per-course-item table.

Status meanings:
  PASS  - your result matches the reference solution
  FAIL  - you started this item (no FILLMEIN left in its files) but it's wrong
  TODO  - the item's files still contain FILLMEIN, so it counts as not finished
          (it does not fail the build, so CI stays green while you work)
  MISSING - a file the item needs does not exist; the grader suggests where it went
  SKIP  - could not be graded here (e.g. no gcc / no display); CI will grade it

Set MILO_STRICT=1 to make TODO items count as failures (used by the solutions repo).
"""
from __future__ import annotations

import difflib
import os
import subprocess
from pathlib import Path

import pytest

from helpers import ROOT, SOLUTIONS, STRICT, has_fillmein
from progress import progress_lines, too_early_tips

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




@pytest.fixture
def note(request):
    """Call note("text") inside a test to show extra info in the results table."""

    def _note(text: str):
        request.node.user_properties.append(("note", str(text)))

    return _note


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
    marker = item.get_closest_marker("item")
    if marker is None or report.when == "teardown":
        return
    course, item_id, title = marker.args
    files = marker.kwargs.get("files", ())
    entry = RESULTS.setdefault(
        item.nodeid,
        {"course": course, "id": item_id, "title": title, "test": item.name, "status": "PASS", "detail": ""},
    )
    if report.when == "setup" and report.passed:
        return

    if report.failed:
        message = _short_message(report)
        if ("missing", True) in item.user_properties:
            entry["status"], entry["detail"] = "MISSING", message
        elif not STRICT and any(has_fillmein(f) for f in files):
            entry["status"], entry["detail"] = "TODO", "FILLMEIN left: " + message
            report.outcome = "skipped"
            report.longrepr = (str(item.path), item.location[1] or 0, f"TODO (FILLMEIN): {message}")
        else:
            entry["status"], entry["detail"] = "FAIL", message
    elif report.skipped:
        entry["status"], entry["detail"] = "SKIP", _short_message(report)
    else:
        notes = [value for key, value in item.user_properties if key == "note"]
        entry["status"], entry["detail"] = "PASS", "; ".join(notes)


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
    for path in sorted((SOLUTIONS / "courses").rglob("*")):
        if any(area in path.parents for area in build_areas):
            continue
        if path.is_file() and "__pycache__" not in path.parts:
            rel = path.relative_to(SOLUTIONS).as_posix()
            if not (ROOT / rel).exists() and rel not in MISSING:
                WARNINGS[rel] = suggest_for_missing(rel)


def pytest_terminal_summary(terminalreporter):
    if not RESULTS:
        return
    _check_whole_tree()
    entries = sorted(RESULTS.values(), key=lambda e: (e["course"], e["id"], e["test"]))
    too_early_tips(entries)
    progress = progress_lines(entries)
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
    if progress:
        tr.write_sep("-", "YOUR PROGRESS")
        for line in progress:
            tr.write_line(line)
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
            if progress:
                fh.write("### 🧭 Your progress\n\n```\n" + "\n".join(progress) + "\n```\n\n")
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
