"""Run a small Python program the way a learner sees it (course5): with typed answers, and with other values in its variables.

    seen = play("courses/.../exercise.py", typed=["Kim", "3"], values={"limit": 7})
    seen.lines    what print() wrote, without the lines where input() asked something
    seen.screen   everything, as it looks in the terminal: "Name? Kim"
    seen.problem  "" or one sentence for a beginner: it crashed (and in which line), asked too often, never stopped

    same_output(rel, typed, values)    compares the learner's program with the reference and explains the first difference
"""
from __future__ import annotations

import ast
import json
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

from helpers import ROOT, learner, reference

# Runs in a new Python. An input() line is wrapped in \x02 ... \x03, so play() can tell questions from output.
RUNNER = r'''
import ast, builtins, json, os, sys
job = json.loads(sys.argv[1])
real_out, typed, written = sys.stdout, list(job["typed"]), 0

def stop(code):
    real_out.flush()
    os._exit(code)

class Screen:
    encoding = "utf-8"
    def write(self, text):
        global written
        written += len(text)
        if written > 200_000:
            stop(98)
        return real_out.write(text)
    def flush(self):
        real_out.flush()
    def isatty(self):
        return False

def ask(prompt=""):
    if not typed:
        stop(97)
    answer = typed.pop(0)
    real_out.write("\x02" + str(prompt) + answer + "\x03\n")
    return answer

path = job["path"]
tree = ast.parse(open(path, encoding="utf-8-sig").read(), path)
left = dict(job["values"])
for node in tree.body:
    if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name) and node.targets[0].id in left:
        node.value = ast.copy_location(ast.parse(repr(left.pop(node.targets[0].id)), mode="eval").body, node.value)
        for part in ast.walk(node.value):
            ast.copy_location(part, node)
if left:
    print(", ".join(left), file=sys.stderr)
    stop(96)
sys.argv, sys.path[0], sys.stdout, builtins.input = [path], os.path.dirname(path), Screen(), ask
exec(compile(tree, path, "exec"), {"__name__": "__main__", "__file__": path, "__builtins__": builtins})
'''


@dataclass(frozen=True)
class Seen:
    screen: str
    lines: list[str]
    problem: str


def _crash(stderr: str, name: str) -> str:
    """'line 7: NameError: ...' from a traceback: the last line of the learner's own file that it names."""
    where = re.findall(rf'{re.escape(name)}", line (\d+)', stderr)
    message = next((line for line in reversed(stderr.splitlines()) if line.strip()), "it stopped without a message")
    return f"it stopped with an error{' in line ' + where[-1] if where else ''}: {message.strip()}"


def play(path: Path | str, typed=(), values=None, timeout: float = 10) -> Seen:
    path = ROOT / path
    if not path.exists():
        return Seen("", [], f"the file {path.name} isn't there")
    job = json.dumps({"path": str(path), "typed": [str(t) for t in typed], "values": values or {}})
    try:
        proc = subprocess.run([sys.executable, "-X", "utf8", "-c", RUNNER, job], capture_output=True, encoding="utf-8", errors="replace",
                              cwd=path.parent, timeout=timeout)
    except subprocess.TimeoutExpired:
        return Seen("", [], "it was still running after 10 seconds. Is there a loop that never stops?")
    problem = {
        0: "",
        96: f"the line that gives {proc.stderr.strip()} its value is gone. Keep that line: the grader changes the value, and runs your program again",
        97: f"it asked for something again, but there was nothing left to type: it should ask {len(typed)} time{'s' * (len(typed) != 1)} here",
        98: "it printed much too much. Is there a loop that never stops?",
    }.get(proc.returncode)
    if problem is None:
        problem = _crash(proc.stderr, path.name)
    lines = [line.rstrip() for line in re.sub(r"\x02.*?\x03\n", "", proc.stdout, flags=re.S).splitlines()]
    return Seen(proc.stdout.replace("\x02", "").replace("\x03", ""), lines, problem)


def _loose(line: str) -> str:
    return re.sub(r"[\W_]+", "", line.lower())


def _situation(typed, values) -> str:
    parts = [f"{name} = {value!r}" for name, value in (values or {}).items()]
    text = f"with {', '.join(parts)}" if parts else ""
    if typed:
        text += (" and " if text else "when you type ") + ("typing " if parts else "") + ", then ".join(repr(str(t)) for t in typed)
    return f"{text}: " if text else ""


def compare(expected: list[str], got: list[str]) -> str:
    """'' when they're the same, else the first difference in one or two sentences."""
    if expected and not any(got):
        return f"it prints nothing. The first line should be {expected[0]!r}"
    for i, want in enumerate(expected):
        if i >= len(got):
            return f"line {i + 1} is missing. It should be {want!r}" if want else f"line {i + 1} is missing. It should be an empty line"
        if got[i] != want:
            text = f"line {i + 1} should be {want!r}, but it's {got[i]!r}" if want else f"line {i + 1} should be an empty line, but it's {got[i]!r}"
            if _loose(got[i]) == _loose(want) and _loose(want):
                text += ". Almost: compare capitals, spaces and punctuation"
            return text + _question(got[i], want)
    if len(got) > len(expected):
        return f"there's an extra line: {got[len(expected)]!r}" + _question(got[len(expected)])
    return ""


def _question(line: str, wanted: str = "") -> str:
    return ". Is that a question to the user? Then put it inside input(...)" if line.endswith(("?", ":")) and not wanted.endswith(line[-1]) else ""


def same_output(rel: str, typed=(), values=None, last_only: bool = False) -> None:
    """Fail with a message for a beginner, unless the learner's program prints what the reference prints."""
    ref = play(reference(rel), typed, values)
    assert not ref.problem, f"the reference solution has a problem (tell your mentor): {ref.problem}"
    mine = play(learner(rel), typed, values)
    expected, got = (ref.lines[-1:], mine.lines[-1:]) if last_only else (ref.lines, mine.lines)
    problem = mine.problem or compare(expected, got)
    assert not problem, _situation(typed, values) + problem


def texts_in(rel: str) -> list[str]:
    """Every text in quotes in the learner's program (for the few places where a result shouldn't be typed by hand)."""
    tree = ast.parse(learner(rel).read_text(encoding="utf-8-sig"))
    return [n.value for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)]
