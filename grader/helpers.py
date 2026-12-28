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
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass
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


def _course_folder(path: Path, base: Path) -> Path:
    """courses/<course>/ that `path` is in (or its own folder, if it isn't under base/courses)."""
    rel = path.resolve().relative_to(base)
    return base / "courses" / rel.parts[1] if len(rel.parts) > 2 and rel.parts[0] == "courses" else path.parent


def run_py(path: Path, stdin: str = "", args=(), env_extra=None, timeout: float = 30):
    env = dict(os.environ, PYTHONIOENCODING="utf-8", **(env_extra or {}))
    # A reference program may save files next to itself (charts, reports). Delete whatever it creates, so the
    # solutions checkout stays clean. (Not when grading the solutions repo itself: there SOLUTIONS is the learner.)
    is_reference = SOLUTIONS is not None and SOLUTIONS != ROOT and path.resolve().is_relative_to(SOLUTIONS)
    if is_reference:
        folder = _course_folder(path, SOLUTIONS)
        before = set(folder.rglob("*"))
    try:
        return subprocess.run(
            [sys.executable, str(path), *map(str, args)],
            input=stdin, capture_output=True, text=True, cwd=path.parent, timeout=timeout, env=env,
        )
    finally:
        if is_reference:
            for new in sorted(set(folder.rglob("*")) - before, reverse=True):  # files before their folders
                try:
                    new.rmdir() if new.is_dir() else new.unlink()
                except OSError:
                    pass


def powershell() -> list[str]:
    """The command line to run PowerShell, or skip. Windows: Windows PowerShell 5.1 (what learners use; it's built in).
    Elsewhere (CI, Linux, macOS): PowerShell 7 (`pwsh`)."""
    for exe in (("powershell", "pwsh") if os.name == "nt" else ("pwsh",)):
        path = shutil.which(exe)
        if path:
            policy = ["-ExecutionPolicy", "Bypass"] if os.name == "nt" else []
            return [path, "-NoLogo", "-NoProfile", "-NonInteractive", *policy]
    pytest.skip("PowerShell isn't installed here (on Linux or macOS install PowerShell 7, or push and let CI grade it)")


def run_ps(script: Path, cwd: Path, timeout: float = 60) -> subprocess.CompletedProcess:
    """Run a .ps1 script with `cwd` as the current folder. stdout/stderr come back as text with \\n line endings.
    Errors use the classic format on every version ("X : message" + "At path:LINE char:N"), so ps_error() can read them."""
    quoted = str(script).replace("'", "''")
    proc = subprocess.run([*powershell(), "-Command", f"$ErrorView = 'NormalView'; & '{quoted}'"],
                          cwd=cwd, capture_output=True, timeout=timeout)
    clean = lambda b: b.decode("utf-8", errors="replace").replace("\r\n", "\n")  # noqa: E731
    return subprocess.CompletedProcess(proc.args, proc.returncode, clean(proc.stdout), clean(proc.stderr))


def ps_error(stderr: str) -> str:
    """The first PowerShell error in stderr, short: 'line 7: The term 'FILLMEIN' is not recognized ...'"""
    import re
    text = re.sub(r"\x1b\[[0-9;]*m", "", stderr)
    raw = [line for line in text.splitlines() if line.strip()]
    if not raw:
        return ""
    # Windows PowerShell 5.1 wraps long error lines at the console width, so join the pieces back together first
    head = []
    for line in raw:
        if line.startswith(("At ", "+ ", "    + ")):
            break
        head.append(line)
    message = "".join(head or raw[:1]).split(" : ", 1)[-1]
    where = re.search(r"\.ps1:(\d+) char:\d+", "".join(raw))
    return (f"line {where.group(1)}: " if where else "") + message[:160]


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


@dataclass(frozen=True)
class Answer:
    name: str
    value: str
    status: str  # "right", "wrong" or "empty"
    hint: str = ""


GRADED: dict[str, list[Answer]] = {}  # {file: its graded answers}, for the "My answers" page (report.py)


def check_quiz(rel: str) -> int:
    """Compare every UPPERCASE answer in a quiz module with the reference.

    The reference may give a tuple of acceptable answers. If the answer itself is a tuple or list,
    wrap it: CONCAT = ((1, 2, 3),). Returns the number of questions.
    """
    mine, ref = both(rel)
    graded = GRADED[rel] = []
    names = [n for n in vars(ref) if n.isupper() and n != "FILLMEIN"]
    for name in names:
        accepted = getattr(ref, name)
        accepted = accepted if isinstance(accepted, (tuple, list, set)) else (accepted,)
        answer = getattr(mine, name, None)
        if answer is None:
            graded.append(Answer(name, "", "empty"))
        else:
            accepted_norm = {norm(a) for a in accepted}
            # an answer matches as a whole, or (for a tuple/list answer) every element is an accepted answer
            parts = list(answer) if isinstance(answer, (tuple, list, set)) else []
            right = norm(answer) in accepted_norm or (parts and all(norm(a) in accepted_norm for a in parts))
            graded.append(Answer(name, str(answer), "right" if right else "wrong"))
    missing = [a.name for a in graded if a.status == "empty"]
    wrong = [a.name for a in graded if a.status == "wrong"]
    assert not missing, f"unanswered: {', '.join(missing)}"
    assert not wrong, f"{len(wrong)}/{len(names)} wrong: {', '.join(wrong)}"
    return len(names)


# ---------- plain-text answer files (course0, course1: no Python needed yet) ----------

def read_text_any(path: Path) -> str:
    """Read a text file whatever wrote it: UTF-8, UTF-8 with BOM, or UTF-16 (Windows PowerShell 5's `>` writes UTF-16)."""
    data = path.read_bytes()
    if data[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return data.decode("utf-16")
    return data.decode("utf-8-sig", errors="replace")


def read_answers(path: Path) -> tuple[dict[str, str], dict[str, str]]:
    """Parse an answers.txt: `key: value` lines; `#` lines are comments, except `#hint key: text` (reference only)."""
    answers, hints = {}, {}
    for line in read_text_any(path).splitlines():
        stripped = line.strip()
        if stripped.startswith("#hint ") and ":" in stripped:
            key, _, text = stripped[len("#hint "):].partition(":")
            hints[key.strip()] = text.strip()
        elif stripped and not stripped.startswith("#") and ":" in stripped:
            key, _, value = stripped.partition(":")
            answers[key.strip().lower()] = value.strip()
    return answers, hints


def norm_answer(value: str) -> str:
    """Forgiving comparison for typed answers: case, spaces, quotes, a trailing dot or `)`, and \\ vs / don't matter."""
    text = norm(value).replace("\\", "/")
    text = re.sub(r"(?<=[\w)])\.+$", "", text).rstrip(")").strip()  # (not the dot of `git add .` or `cd ..`)
    if len(text) > 1:
        text = text.rstrip("/")
    return text


def check_answers(rel: str) -> int:
    """Compare a learner's answers.txt with the reference one. The reference may list alternatives as `a | b`.

    The failure message names each wrong or empty answer, with the reference's `#hint` for it if there is one.
    Returns the number of questions.
    """
    mine, _ = read_answers(learner(rel))
    ref, hints = read_answers(reference(rel))
    graded = GRADED[rel] = []
    for key, accepted in ref.items():
        answer = mine.get(key, "")
        if not answer or "FILLMEIN" in answer:
            graded.append(Answer(key, "", "empty"))
        elif norm_answer(answer) not in {norm_answer(a) for a in accepted.split("|")} | {norm_answer(accepted)}:
            # (the whole `a | b` line is accepted too, so the reference passes against itself in strict mode;
            #  writing several alternatives yourself does NOT pass, so `a | b | c | d` can't game multiple choice)
            graded.append(Answer(key, answer, "wrong", hints.get(key, "")))
        else:
            graded.append(Answer(key, answer, "right"))
    problems = [f"{a.name}: no answer yet" if a.status == "empty" else
                f"{a.name}: not right yet" + (f" (hint: {a.hint})" if a.hint else "")
                for a in graded if a.status != "right"]
    assert not problems, f"{len(problems)}/{len(ref)} to fix: " + "; ".join(problems)
    return len(ref)


# ---------- course assessments: version A, and version B for a retake ----------
def either(note, grade, a: str, b: str):
    """Pass when version A or version B is right. B only counts once it's finished; then its problem is the one shown."""
    if STRICT:  # the reference: both must be right
        grade(a)
        return grade(b)
    versions = [("A", a)] if has_fillmein(b) or not learner(b).exists() else [("B", b), ("A", a)]
    problem = None
    for version, rel in versions:
        try:
            grade(rel)
            return note(f"version {version} is right")
        except (AssertionError, pytest.fail.Exception) as err:
            problem = problem or err
    raise problem


def check_assessment(rel: str) -> None:
    """check_answers, with the lessons to reread in front. Every #hint in an assessment starts with a lesson id: `2d: ...`."""
    try:
        check_answers(rel)
    except AssertionError as err:
        lessons = dict.fromkeys(a.hint.split(":")[0] for a in GRADED[rel] if a.status == "wrong")
        pytest.fail((f"Worth rereading: {', '.join(lessons)}. " if lessons else "") + str(err), pytrace=False)
