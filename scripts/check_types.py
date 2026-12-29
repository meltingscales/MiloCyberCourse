"""Are the type hints in the courses true? Puts the solved files over the exercises, in a temporary folder, and lets mypy check each folder.

    pip install mypy
    python3 scripts/check_types.py [trackL ...]         default: every course that has Python files

A wrong hint is worse than none: it sends the learner in the wrong direction.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOLUTIONS = Path(os.environ.get("MILO_SOLUTIONS") or ROOT.parent / "MiloCyberCourse-solutions")
OPTIONS = ["--python-version", "3.12", "--ignore-missing-imports", "--check-untyped-defs", "--no-error-summary",
           "--disable-error-code=var-annotated", "--disable-error-code=assignment",     # they're about variables, and learners may give a name another kind of value
           "--no-color-output", "--hide-error-context", "--cache-dir", os.devnull]


def check(folder: Path, root: Path) -> list[str]:
    """Each file by itself: lessons have files with the same names."""
    env = {**os.environ, "MYPYPATH": os.pathsep.join([str(folder), str(folder.parent)])}
    lines = []
    for file in sorted(folder.glob("*.py")):
        run = subprocess.run([sys.executable, "-m", "mypy", *OPTIONS, "--follow-imports=silent", file.name], cwd=folder, env=env, capture_output=True, text=True)
        lines += [f"{(folder / line).relative_to(root).as_posix() if line.startswith(file.name) else line}" for line in (run.stdout + run.stderr).splitlines() if ": note:" not in line]
    return lines


def main(wanted: list[str]) -> int:
    if not SOLUTIONS.is_dir():
        sys.exit(f"SETUP: no solutions repo at {SOLUTIONS}. Set MILO_SOLUTIONS.")
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        for source in (ROOT, SOLUTIONS):
            shutil.copytree(source / "courses", root, dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__", "*.png", "*.pdf"))
        folders = sorted({p.parent for p in root.rglob("*.py") if not wanted or re.split("-", p.relative_to(root).parts[0])[0] in wanted})
        with ThreadPoolExecutor(max(1, min(8, (os.cpu_count() or 2) // 2))) as pool:
            lines = [line for part in pool.map(lambda folder: check(folder, root), folders) for line in part]
    print("\n".join(lines) if lines else f"type hints OK: {len(folders)} folders")
    return bool(lines)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
