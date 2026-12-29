import pytest

from helpers import check_quiz, last_line, learner, reference, run_py

C = "course901-programmingBasics"
P = "courses/course901-programmingBasics"
REPL = f"{P}/1a_repl/repl_answers.py"
GREET = f"{P}/1c_input/greet.py"


# ---------- 1a ----------
@pytest.mark.item(C, "p1a", "REPL answers", files=[REPL])
def test_p1a_repl(note):
    note(f"{check_quiz(REPL)} answers correct")


# ---------- 1c ----------
@pytest.mark.item(C, "p1c", "greet (stdin/stdout)", files=[GREET])
@pytest.mark.parametrize("stdin", ["Milo\n14\n", "  Ada \n 36 \n", "Kevin Mitnick\n0\n"])
def test_p1c_greet(stdin):
    expected = last_line(run_py(reference(GREET), stdin).stdout)
    proc = run_py(learner(GREET), stdin)
    assert proc.returncode == 0, f"crashed: {last_line(proc.stderr)}"
    assert last_line(proc.stdout) == expected, f"input {stdin!r}: expected last line {expected!r}, got {last_line(proc.stdout)!r}"
