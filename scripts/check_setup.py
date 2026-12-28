"""Setup check: tests each tool the course needs, one at a time, and says what it's for and what to do if it's missing.

Run it from the main course folder:

    py scripts/check_setup.py          (Windows)
    python3 scripts/check_setup.py     (macOS, Linux, WSL)

Add --tracks to also check the tools that only the later tracks need (Java + Logisim for trackA, gcc for trackB).
Stdlib only, so it works before anything else is installed. Exit code 0 = everything needed is there.
"""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent     # the course folder this script belongs to
WINDOWS = os.name == "nt"
PY = "py" if WINDOWS else "python3"
results: list[bool] = []

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="replace")  # never crash on a console that can't print a character


def check(name: str, purpose: str, ok: bool, detail: str = "", fix: str = "", optional: bool = False) -> None:
    mark = "  OK  " if ok else (" skip " if optional else " FIX  ")
    print(f"[{mark}] {name}: {detail}" if detail else f"[{mark}] {name}")
    print(f"         what it's for: {purpose}")
    if not ok and fix:
        print(f"         next step: {fix}")
    print()
    if not optional:
        results.append(ok)


def run(*cmd: str) -> str | None:
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=20)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return (out.stdout or out.stderr).strip() if out.returncode == 0 else None


def main() -> int:
    tracks = "--tracks" in sys.argv[1:]
    print("Milo Cyber Course: setup check\n")

    version = sys.version_info
    check("Python 3.12 or newer", "runs your programs and the grader", version >= (3, 12),
          f"you have {version.major}.{version.minor}.{version.micro}",
          "run the setup script again (guide/SETUP.md, step 4), then open a NEW terminal")

    cwd = Path.cwd().resolve()
    in_root = (cwd / "curriculum.toml").is_file() and (cwd / "grader").is_dir()
    check("Terminal is in the main course folder", "the grader and the lessons' commands expect to start here",
          in_root, str(cwd),
          f"cd \"{HERE}\"" if (HERE / "curriculum.toml").is_file() else "cd into your MiloCyberCourse folder")

    git = run("git", "--version")
    check("Git", "GitHub Desktop and the grader use it to track your work", git is not None, git or "not found",
          "install GitHub Desktop and Git (guide/SETUP.md), then open a NEW terminal")

    if git:
        origin = run("git", "-C", str(HERE), "remote", "get-url", "origin") or ""
        is_fork = bool(origin) and "meltingscales/MiloCyberCourse" not in origin
        check("Your own copy (fork) of the course", "pushing to your fork is how GitHub grades your work and backs it up",
              is_fork, origin or "this folder has no GitHub remote",
              "this folder was cloned from the original course, not your fork: "
              "redo guide/SETUP.md steps 2-3 (fork, then clone YOUR copy)")

    try:
        import pytest  # noqa: F401
        has_pytest = True
    except ImportError:
        has_pytest = False
    check("pytest (the grader)", "checks your answers and prints the results table", has_pytest,
          "installed" if has_pytest else "not installed",
          f"{PY} -m pip install -r requirements.txt" if WINDOWS else
          "source .venv/bin/activate   (or run: bash scripts/bootstrap-linux.sh)")

    solutions = os.environ.get("MILO_SOLUTIONS")
    candidates = [Path(solutions)] if solutions else [HERE / ".solutions", HERE.parent / "MiloCyberCourse-solutions"]
    found = next((c for c in candidates if (c / "courses").is_dir()), None)
    check("Reference solutions, next to the course", "the grader compares your results with them (don't open them!)",
          found is not None, str(found) if found else f"looked in {', '.join(str(c) for c in candidates)}",
          f"clone meltingscales/MiloCyberCourse-solutions into {HERE.parent} (guide/SETUP.md, step 3)")

    code = shutil.which("code")
    check("VS Code", "where you read lessons, edit files and run code", code is not None, code or "'code' not found on PATH",
          "install VS Code (the setup script does), then open a NEW terminal", optional=True)

    if tracks:
        print("--- later tracks ---\n")
        sys.path.insert(0, str(HERE / "grader"))
        try:
            import logisim
            java, jar = logisim._java(), logisim.DEFAULT_JAR  # noqa: SLF001
            jar = Path(os.environ.get("LOGISIM_JAR") or jar)
            check("Java + Logisim (trackA only)", "simulates the logic circuits in trackA-architecture",
                  bool(java) and jar.is_file(), f"java: {java or 'not found'}; jar: {jar if jar.is_file() else 'not found'}",
                  "run the setup script again with the track: -Track architecture (Windows) or --track architecture (Linux)", optional=True)
        except Exception as exc:  # the check itself must never crash
            check("Java + Logisim (trackA only)", "simulates the logic circuits in trackA-architecture", False, str(exc), optional=True)
        gcc = run("gcc", "--version")
        check("gcc (trackB only)", "compiles the C programs in trackB-C", gcc is not None,
              gcc.splitlines()[0] if gcc else "not found",
              "on Windows, do the WSL setup in lesson 8a (courses/course8-linux/8a_first_steps) and run this check inside Ubuntu", optional=True)

    if all(results):
        print("All set. Next: the lessons, starting with courses/course0-computerFoundations/README.md")
        return 0
    print(f"{results.count(False)} thing(s) to fix above. Fix them in order, top first, then run this check again.")
    print("Stuck? This is a setup problem, not you: ask your mentor (guide/WHEN-YOU-ARE-STUCK.md, part 1).")
    return 1


if __name__ == "__main__":
    sys.exit(main())
