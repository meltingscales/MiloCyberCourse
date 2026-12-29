"""Type hints help the learner to see what goes into a function and what comes out. So every function that learners see has them, from 5m on, where they're explained.

One course only:  python3 -m pytest tests/test_type_hints.py -k trackL        Are the hints TRUE? scripts/check_types.py asks mypy.
"""
import ast
import re
from pathlib import Path

import pytest

from helpers import SOLUTIONS

ROOT = Path(__file__).resolve().parents[1]
COURSES = sorted(p.name for p in (ROOT / "courses").iterdir() if p.is_dir() and any(p.rglob("*.py")))
BEFORE_HINTS = re.compile(r"course[0-4]-.*/README\.md|course5-pythonFromZero/5[a-m]_.*/README\.md|course5-pythonFromZero/5[a-l]_")     # not taught yet; 5m's page explains them


def functions(text: str) -> dict[str, ast.FunctionDef]:
    """{"name" or "Class.name": the function}, also for functions in functions."""
    found = {}

    def look(node: ast.AST, before: str) -> None:
        for child in ast.iter_child_nodes(node):
            if isinstance(child, ast.FunctionDef):
                name = before + child.name
                while name in found:        # the same name twice, for example a property and its setter
                    name += "'"
                found[name] = child
            look(child, f"{before}{child.name}." if isinstance(child, (ast.FunctionDef, ast.ClassDef)) else before)
    look(ast.parse(text), "")
    return found


def missing(name: str, f: ast.FunctionDef) -> list[str]:
    a = f.args
    values = [*a.posonlyargs, *a.args, *a.kwonlyargs, *filter(None, (a.vararg, a.kwarg))]
    lacking = [v.arg for v in values if v.annotation is None and v.arg not in ("self", "cls")]
    return [f"line {f.lineno}: {name}() has no hint for {', '.join(lacking + ['what comes back'] * (f.returns is None))}"] if lacking or f.returns is None else []


def signature(f: ast.FunctionDef) -> str:
    return f"({ast.unparse(f.args)}) -> {ast.unparse(f.returns) if f.returns else '?'}"


def python_files(root: Path, course: str) -> list[Path]:
    return [p for p in sorted((root / "courses" / course).rglob("*.py")) if not BEFORE_HINTS.search(p.relative_to(root).as_posix())]


def parsed(path: Path) -> dict[str, ast.FunctionDef]:
    try:
        return functions(path.read_text(encoding="utf-8-sig"))
    except SyntaxError:         # broken on purpose (course4)
        return {}


@pytest.mark.parametrize("course", COURSES)
def test_every_function_has_type_hints(course):
    roots = [ROOT] + ([SOLUTIONS] if SOLUTIONS else [])
    wrong = [f"{path.relative_to(root.parent)}, {line}" for root in roots for path in python_files(root, course)
             for name, f in parsed(path).items() for line in missing(name, f)]
    assert not wrong, f"{len(wrong)} functions:\n" + "\n".join(wrong)


@pytest.mark.parametrize("course", COURSES)
def test_the_code_on_the_pages_has_type_hints(course):
    wrong = []
    for page in sorted((ROOT / "courses" / course).rglob("README.md")):
        if BEFORE_HINTS.search(page.relative_to(ROOT).as_posix()):
            continue
        for block in re.findall(r"^```python\n(.*?)^```", page.read_text(encoding="utf-8"), re.S | re.M):
            try:
                found = functions(block)
            except SyntaxError:     # a piece of a function, not a program
                continue
            wrong += [f"{page.relative_to(ROOT)}, {line} (of the code block)" for name, f in found.items() for line in missing(name, f)]
    assert not wrong, f"{len(wrong)} functions:\n" + "\n".join(wrong)


@pytest.mark.skipif(SOLUTIONS is None, reason="needs the solutions repo")
@pytest.mark.parametrize("course", COURSES)
def test_the_exercise_and_the_solution_have_the_same_hints(course):
    wrong = []
    for path in python_files(ROOT, course):
        rel = path.relative_to(ROOT)
        if (SOLUTIONS / rel).exists():
            solved = parsed(SOLUTIONS / rel)
            wrong += [f"{rel}, {name}: {signature(f)}   solution: {signature(solved[name])}" for name, f in parsed(path).items()
                      if name in solved and signature(f) != signature(solved[name])]
    assert not wrong, "\n".join(wrong)
