"""Shared helpers for the Milo Cyber Course auto-grader.

Two directory trees matter:

* LEARNER root   - the repo being graded (your fork). Override with MILO_ROOT.
* SOLUTIONS root - a checkout of MiloCyberCourse-solutions, which mirrors the
                   same `courses/...` paths with finished reference code.
                   Override with MILO_SOLUTIONS. Otherwise we look for
                   `<root>/.solutions` (what CI uses) and then a sibling folder
                   `../MiloCyberCourse-solutions`.

Most tests run YOUR code and the REFERENCE code on the same inputs and compare
the results, so results matter more than how you wrote it.
"""
from __future__ import annotations

import hashlib
import importlib.util
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(os.environ.get("MILO_ROOT") or Path(__file__).resolve().parents[1]).resolve()
STRICT = os.environ.get("MILO_STRICT") == "1"


def _find_solutions() -> Path | None:
    env = os.environ.get("MILO_SOLUTIONS")
    if env:
        return Path(env).resolve()
    for candidate in (ROOT / ".solutions", ROOT.parent / "MiloCyberCourse-solutions"):
        if (candidate / "courses").is_dir():
            return candidate.resolve()
    return None


SOLUTIONS = _find_solutions()


def learner(rel: str) -> Path:
    """Path to a file in the learner's repo."""
    return ROOT / rel


def reference(rel: str) -> Path:
    """Path to the same file in the reference solutions repo (skips if unavailable)."""
    if SOLUTIONS is None:
        pytest.skip(
            "reference solutions not found: clone MiloCyberCourse-solutions next to "
            "this repo or set MILO_SOLUTIONS"
        )
    path = SOLUTIONS / rel
    if not path.exists():
        pytest.skip(f"reference file missing: {rel}")
    return path


def has_fillmein(rel: str) -> bool:
    path = ROOT / rel
    try:
        return path.exists() and "FILLMEIN" in path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return False


def load_module(path: Path):
    """Import a .py file by path under a unique module name."""
    if not path.exists():
        raise AssertionError(f"file not found: {path.relative_to(ROOT) if path.is_relative_to(ROOT) else path}")
    name = "milo_" + hashlib.md5(str(path).encode()).hexdigest()[:12]
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def both(rel: str):
    """(learner_module, reference_module) for the same relative path."""
    ref = load_module(reference(rel))
    return load_module(learner(rel)), ref


def norm(value) -> str:
    """Normalize a free-text quiz answer: lowercase, single spaces, no surrounding quotes/backticks."""
    text = str(value).strip().strip("`'\"").strip()
    return " ".join(text.lower().split())


def run_py(path: Path, stdin: str = "", args=(), env_extra=None, timeout: float = 30):
    env = dict(os.environ, PYTHONIOENCODING="utf-8", **(env_extra or {}))
    return subprocess.run(
        [sys.executable, str(path), *map(str, args)],
        input=stdin, capture_output=True, text=True, cwd=path.parent, timeout=timeout, env=env,
    )


def last_line(text: str) -> str:
    lines = [line for line in text.strip().splitlines() if line.strip()]
    return lines[-1].strip() if lines else ""


def require_gcc() -> str:
    gcc = shutil.which("gcc")
    if gcc is None:
        pytest.skip("gcc not installed (on Windows use WSL, or just push and let CI grade it)")
    return gcc


def compile_c(src: Path, out_dir: Path, name: str, flags=()) -> Path:
    """Compile a C file; raise AssertionError with gcc's complaints on failure."""
    gcc = require_gcc()
    if not src.exists():
        raise AssertionError(f"file not found: {src}")
    out = out_dir / name
    proc = subprocess.run(
        [gcc, "-std=c11", "-Wall", "-g", *flags, str(src), "-o", str(out)],
        capture_output=True, text=True, timeout=120,
    )
    if proc.returncode != 0:
        first_error = next(
            (line for line in proc.stderr.splitlines() if "error" in line), proc.stderr.strip()[:200]
        )
        raise AssertionError(f"{src.name} does not compile: {first_error}")
    return out


def run_bin(binary: Path, stdin: bytes | str = b"", args=(), cwd=None, timeout: float = 60):
    data = stdin.encode() if isinstance(stdin, str) else stdin
    env = dict(os.environ, ASAN_OPTIONS="detect_leaks=1:abort_on_error=0")
    return subprocess.run(
        [str(binary), *map(str, args)], input=data, capture_output=True,
        cwd=cwd or binary.parent, timeout=timeout, env=env,
    )


def check_quiz(rel: str) -> int:
    """Compare every UPPERCASE answer in a quiz module with the reference.

    The reference may give a tuple of acceptable answers. If the answer itself is a tuple or list,
    wrap it: CONCAT = ((1, 2, 3),). Returns the number of questions.
    """
    mine, ref = both(rel)
    wrong, missing = [], []
    names = [n for n in vars(ref) if n.isupper() and n != "FILLMEIN"]
    for name in names:
        accepted = getattr(ref, name)
        accepted = accepted if isinstance(accepted, (tuple, list, set)) else (accepted,)
        if not hasattr(mine, name):
            missing.append(name)
            continue
        answer = getattr(mine, name)
        if answer is None:
            missing.append(name)
        else:
            accepted_norm = {norm(a) for a in accepted}
            # an answer matches as a whole, or (for a tuple/list answer) every element is an accepted answer
            parts = list(answer) if isinstance(answer, (tuple, list, set)) else []
            if not (norm(answer) in accepted_norm or (parts and all(norm(a) in accepted_norm for a in parts))):
                wrong.append(name)
    assert not missing, f"unanswered: {', '.join(missing)}"
    assert not wrong, f"{len(wrong)}/{len(names)} wrong: {', '.join(wrong)}"
    return len(names)
