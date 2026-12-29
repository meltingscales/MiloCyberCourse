"""course5, second half: functions, collections, exceptions, modules, files, debugging, and the milestones (5l to 5x)."""
import contextlib
import io
import itertools
import random
import subprocess
import sys
from pathlib import Path

import pytest

from helpers import (both, check_answers, check_assessment, check_quiz, either, has_fillmein, last_line, learner, load_module, reference,
                     run_py)

C = "course5-pythonFromZero"
P = "courses/course5-pythonFromZero"
FUNCTIONS = f"{P}/5l_functions/exercise.py"
RETURN = f"{P}/5m_return_values/exercise.py"
DICTS = f"{P}/5n_dictionaries/exercise.py"
SETS = f"{P}/5o_tuples_sets/exercise.py"
EXCEPT = f"{P}/5p_exceptions/exercise.py"
TYPES = f"{P}/5p_exceptions/datatypes.py"
ADD = f"{P}/5p_exceptions/add.py"
MODULES = f"{P}/5q_modules/exercise.py"
FILES = f"{P}/5r_files/exercise.py"
SMALL = f"{P}/5s_small_functions/exercise.py"
DBG_ANSWERS = f"{P}/5t_debugging/debugger_answers.py"
BUGGY = f"{P}/5t_debugging/buggy_average.py"
SLOTS = f"{P}/5u_slots/slots.py"
YESNO = f"{P}/5v_yesno_gui/yesno.py"
CALC = f"{P}/5w_calculator/calculator.py"
TEST = f"{P}/5x_assessment"


# ---------- shared ----------
@contextlib.contextmanager
def quiet(path: Path):
    """While a learner's file is loaded: swallow what it prints, let it import modules from its own folder, and refuse input()."""
    before = set(sys.modules)
    sys.path.insert(0, str(path.parent))
    keyboard, sys.stdin = sys.stdin, io.StringIO("")
    try:
        with contextlib.redirect_stdout(io.StringIO()) as screen:
            yield screen
    finally:
        sys.stdin = keyboard
        sys.path.remove(str(path.parent))
        for name in set(sys.modules) - before:  # the learner's and the reference blocklist.py have the same name
            if Path(getattr(sys.modules[name], "__file__", None) or "/").parent == path.parent:
                del sys.modules[name]


def load(rel: str):
    """(the learner's module, the reference). Both may print while they load: the lines at the bottom try the functions."""
    pair = []
    for path in (reference(rel), learner(rel)):
        with quiet(path):
            try:
                pair.append(load_module(path))
            except EOFError:
                raise AssertionError(f"{path.name} asks for input. The grader calls your functions itself, so take the input() out") from None
            except (NotImplementedError, SyntaxError, ImportError):
                raise
            except Exception as err:
                raise AssertionError(f"py {path.name} stops with {type(err).__name__}: {err}. Run it, and read which line it was") from None
    return pair[1], pair[0]


def shown(name: str, args) -> str:
    """The call as the learner would type it. The table of results has room for 90 characters, so a long value is only named."""
    return f"{name}({', '.join(repr(a) if len(repr(a)) < 60 else f'<a {type(a).__name__} with {len(a)} values>' for a in args)})"


def same(got, expected) -> bool:
    if isinstance(expected, float) and isinstance(got, (int, float)) and not isinstance(got, bool):
        return got == pytest.approx(expected)
    if isinstance(expected, (tuple, list)):
        return type(got) is type(expected) and len(got) == len(expected) and all(same(g, e) for g, e in zip(got, expected))
    if isinstance(expected, (bool, int)) and isinstance(got, (bool, int)):
        return type(got) is type(expected) and got == expected
    return got == expected


def call(mine, ref, name: str, *args):
    """Call the function `name` in both modules on copies of the same values, and compare what they give back."""
    function = getattr(mine, name, None)
    assert callable(function), f"there's no function called {name}. Did its name change?"
    copy = lambda: [a.copy() if isinstance(a, (list, dict, set)) else a for a in args]  # noqa: E731
    what, expected, given = shown(name, args), getattr(ref, name)(*copy()), copy()
    with contextlib.redirect_stdout(io.StringIO()) as screen:
        try:
            got = function(*given)
        except NotImplementedError:
            raise
        except Exception as err:
            raise AssertionError(f"{what} stopped with {type(err).__name__}: {err}. Expected {expected!r}") from None
    if got is None and expected is not None:
        raise AssertionError(f"{what} gave back None. " + ("print isn't return: give the answer back" if screen.getvalue() else "Is a return missing?")
                             + f" (expected {expected!r})")
    assert same(got, expected), f"{what}: expected {expected!r}, got {got!r}{different_kind(got, expected)}"
    assert given == list(args), f"{what} gave the right answer, but it also changed the list or dictionary that it was given"
    return got


def read_with(mine, ref, name: str, path: Path):
    """What the learner's and the reference function `name` give back for the file at `path`."""
    text, function = path.read_text(encoding="utf-8"), getattr(mine, name, None)
    assert callable(function), f"there's no function called {name}. Did its name change?"
    expected = getattr(ref, name)(str(path))
    try:
        got = function(str(path))
    except NotImplementedError:
        raise
    except Exception as err:
        raise AssertionError(f"{name} stopped with {type(err).__name__}: {err}. The file was: {text!r}") from None
    assert got == expected, f"{name}: expected {expected}, got {got!r}. The file was: {text!r}"
    return expected


def different_kind(got, expected) -> str:
    words = {str: "a text", int: "a whole number", float: "a number", bool: "True or False", list: "a list", tuple: "a tuple", dict: "a dictionary", set: "a set"}
    if type(got) is type(expected) or type(got) not in words or type(expected) not in words:
        return ""
    return f" (that's {words[type(got)]}, and {words[type(expected)]} was asked for)"


def same_lines(what: str, got: list[str], expected: list[str]):
    for i, line in enumerate(expected):
        assert i < len(got), f"{what}: line {i + 1} is missing, expected {line!r}"
        assert got[i].rstrip() == line, f"{what}: line {i + 1} should be {line!r}, got {got[i]!r}"
    assert len(got) == len(expected), f"{what}: there are extra lines: {got[len(expected):]}"


def run_both(rel: str) -> tuple[list[str], list[str]]:
    proc = run_py(learner(rel))
    assert proc.returncode == 0, f"{Path(rel).name} stopped: {last_line(proc.stderr)}"
    return proc.stdout.splitlines(), run_py(reference(rel)).stdout.splitlines()


# ---------- quick quizzes ----------
LESSONS = ["5l_functions", "5m_return_values", "5n_dictionaries", "5o_tuples_sets", "5p_exceptions", "5q_modules", "5r_files",
           "5s_small_functions", "5t_debugging", "5u_slots", "5v_yesno_gui", "5w_calculator"]


@pytest.mark.parametrize("rel", [
    pytest.param(f"{P}/{lesson}/quiz.txt", id=lesson[:2], marks=pytest.mark.item(C, f"{lesson[:2]}", "quick quiz", files=[f"{P}/{lesson}/quiz.txt"]))
    for lesson in LESSONS])
def test_quiz(note, rel):
    note(f"{check_answers(rel)} answers correct")


# ---------- 5l: functions ----------
def printed_by(module, name: str, path: Path) -> list[str]:
    function = getattr(module, name, None)
    assert callable(function), f"there's no function called {name}. Did its name change?"
    with quiet(path) as screen:
        function()
    return screen.getvalue().splitlines()


@pytest.mark.item(C, "5l", "the three functions", files=[FUNCTIONS])
def test_5l_functions():
    mine, ref = load(FUNCTIONS)
    for name in ("print_title", "print_items", "print_checklist"):
        got, expected = (printed_by(m, name, p(FUNCTIONS)) for m, p in ((mine, learner), (ref, reference)))
        same_lines(f"{name}()", got, expected)
    mine.ITEMS = ref.ITEMS = ["Lock the screen", "Water the plant", "Feed the cat", "Go home"]
    same_lines("print_items() with four items in ITEMS", printed_by(mine, "print_items", learner(FUNCTIONS)), printed_by(ref, "print_items", reference(FUNCTIONS)))


@pytest.mark.item(C, "5l", "the whole program", files=[FUNCTIONS])
def test_5l_program():
    same_lines("exercise.py", *run_both(FUNCTIONS))


# ---------- 5m: return ----------
@pytest.mark.item(C, "5m", "three functions with return", files=[RETURN])
@pytest.mark.parametrize("name,cases", [
    ("mail_address", [("Ada", "Example.com"), ("KIM", "example.org"), ("ben.ode", "mail.example.net")]),
    ("priority", [(25, True), (10, True), (10, False), (9, True), (9, False), (1, True), (300, False)]),
    ("average", [([10, 20, 60],), ([7],), ([],), ([1, 2],), ([0, 0, 3],)]),
])
def test_5m_return(name, cases):
    mine, ref = load(RETURN)
    for args in cases:
        call(mine, ref, name, *args)


# ---------- 5n: dictionaries ----------
@pytest.mark.item(C, "5n", "failed logins per account", files=[DICTS])
@pytest.mark.parametrize("name,cases", [
    ("count_failed", [(["kim", "Admin", "admin"],), ([],), (["ROOT", "root", "Root", "eve"],)]),
    ("over_limit", [({"zoe": 5, "kim": 2, "ada": 9}, 2), ({"zoe": 5, "ada": 5}, 5), ({}, 0), ({"zoe": 3, "ben": 4, "ada": 1}, 0)]),
    ("top_account", [({"kim": 1, "admin": 9, "ben": 3},), ({"kim": 4, "ada": 4},), ({"solo": 1},), ({},), ({"a": 9, "zoe": 10},)]),
])
def test_5n_dictionaries(name, cases):
    mine, ref = load(DICTS)
    for args in cases:
        call(mine, ref, name, *args)


# ---------- 5o: tuples and sets ----------
V = ["192.0.2.7", "192.0.2.4", "192.0.2.7"]


@pytest.mark.item(C, "5o", "visitors and ports", files=[SETS])
@pytest.mark.parametrize("name,cases", [
    ("count_visitors", [(V,), ([],), (["192.0.2.1"] * 4,)]),
    ("blocked_visitors", [(["b", "a", "b", "c"], ["c", "x", "b"]), (V, ["203.0.113.50", "192.0.2.7", "192.0.2.4"]), (V, []), ([], ["192.0.2.7"]), (V, ["192.0.2.7", "192.0.2.7"])]),
    ("split_ports", [([("ssh", True), ("ftp", False)],), ([("ssh", True), ("telnet", False), ("https", True)],), ([],), ([("ftp", False), ("dns", False)],)]),
])
def test_5o_tuples_sets(name, cases):
    mine, ref = load(SETS)
    for args in cases:
        call(mine, ref, name, *args)


# ---------- 5p: exceptions, and the milestones datatypes.py and add.py ----------
@pytest.mark.item(C, "5p", "bad input", files=[EXCEPT])
@pytest.mark.parametrize("name,cases", [
    ("read_port", [("443",), (" 80 ",), ("1",), ("65535",), ("65536",), ("0",), ("-5",), ("web",), ("",), ("8.5",)]),
    ("percent", [(1, 4), (3, 3), (0, 5), (3, 0), (0, 0)]),
    ("add_up", [(["5", "oops", "7"],), ([],), (["x", "y"],), (["-3", " 4 ", "2.5", "1"],)]),
])
def test_5p_exceptions(name, cases):
    mine, ref = load(EXCEPT)
    for args in cases:
        call(mine, ref, name, *args)


TYPE_SAMPLES = [3, 3.0, "3", True, None, [3], (3,), {"a": 3}, {3}]


@pytest.mark.item(C, "5p", "data types", files=[TYPES])
@pytest.mark.parametrize("func,cases", [
    ("type_name", [(v,) for v in TYPE_SAMPLES]),
    ("to_number", [("42",), ("3.5",), (" -7 ",), ("0",), ("1e3",)]),
    ("word_counts", [("the cat The",), ("",), ("Hack the planet hack THE planet",)]),
    ("evens", [([1, 2, 3, 4],), ([],), ([7, -2, 0, 9, 10],)]),
    ("swap", [((1, "a"),), ((None, [1]),)]),
    ("is_truthy", [(v,) for v in (0, 1, "", "0", [], [0], None, 0.0, {}, " ")]),
])
def test_5p_datatypes(func, cases):
    mine, ref = both(TYPES)
    for args in cases:
        expected = getattr(ref, func)(*args)
        got = getattr(mine, func)(*args)
        assert got == expected and type(got) is type(expected), \
            f"{func}{args!r}: expected {expected!r}, got {got!r}"


@pytest.mark.item(C, "5p", "addition", files=[ADD])
@pytest.mark.parametrize("stdin", ["2\n40\n", "-5\n5\n", "  7 \n 8\n", "abc\n1\n", "1\n2.5\n", "123456789\n987654321\n"])
def test_5p_addition(stdin):
    expected = last_line(run_py(reference(ADD), stdin).stdout)
    proc = run_py(learner(ADD), stdin)
    assert proc.returncode == 0, f"crashed on input {stdin!r}: {last_line(proc.stderr)}"
    assert last_line(proc.stdout) == expected, f"input {stdin!r}: expected {expected!r}, got {last_line(proc.stdout)!r}"


# ---------- 5q: modules ----------
@pytest.mark.item(C, "5q", "dates, chance and a blocklist", files=[MODULES])
@pytest.mark.parametrize("name,cases", [
    ("password_age", [("2026-01-30", "2026-02-02"), ("2026-05-05", "2026-05-05"), ("2023-12-31", "2024-12-31"), ("2024-02-28", "2024-03-01")]),
    ("gate", [("203.0.113.9",), ("192.0.2.66",), ("192.0.2.1",), ("",)]),
])
def test_5q_modules(name, cases):
    mine, ref = load(MODULES)
    for args in cases:
        call(mine, ref, name, *args)


@pytest.mark.item(C, "5q", "spot check", files=[MODULES])
def test_5q_spot_check():
    mine, ref = load(MODULES)
    names = ["ada", "ben", "kim", "zoe", "eve"]
    for seed, count in [(1, 3), (2, 8), (3, 1), (4, 0)]:
        expected, got = ref.spot_check(random.Random(seed), names, count), mine.spot_check(random.Random(seed), names, count)
        assert got == expected, f"spot_check: expected {expected}, got {got!r}. Use rng.choice(names) once for each pick, and not random.choice"
    path = learner(MODULES)
    with quiet(path) as screen:
        load_module(path)
    assert not screen.getvalue(), 'importing exercise.py prints something. Put those lines below   if __name__ == "__main__":'


# ---------- 5r: files ----------
LOGS = ["08:01 OK ada\n08:03 FAIL kim\n08:04 FAIL kim\n08:05 FAIL ben\n", "08:03 FAIL zoe\n\n08:04 OK zoe\n\n", "08:01 OK ada\n", "",
        "08:03 FAIL eve\n08:09 FAIL eve"]


@pytest.mark.item(C, "5r", "read the log", files=[FILES])
def test_5r_read(tmp_path):
    mine, ref = load(FILES)
    path = tmp_path / "log.txt"
    for text in LOGS:
        path.write_text(text, encoding="utf-8")
        read_with(mine, ref, "count_failed", path)


@pytest.mark.item(C, "5r", "write the report", files=[FILES])
def test_5r_write(tmp_path):
    mine, ref = load(FILES)
    for counts in ({"kim": 2, "admin": 4, "ben": 1}, {"zoe": 1}, {}):
        mine_path, ref_path = tmp_path / "mine.txt", tmp_path / "ref.txt"
        for start in ("old line\n" * 9, None):  # a longer file from yesterday, and no file at all
            mine_path.unlink(missing_ok=True)
            if start:
                mine_path.write_text(start, encoding="utf-8")
            mine.write_report(str(mine_path), dict(counts))
            ref.write_report(str(ref_path), dict(counts))
            assert mine_path.exists(), "write_report(path, counts) wrote no file at path. Use the parameter path, and not a fixed name"
            got = mine_path.read_text(encoding="utf-8")
            assert "old line" not in got, "the old content of the file is still there. Which mode starts a new file?"
            same_lines(f"the report for {counts}", got.splitlines(), ref_path.read_text(encoding="utf-8").splitlines())


# ---------- 5s: a big problem in small functions ----------
TICKETS = [{"id": "T-1", "priority": "low", "subject": "a", "minutes": 5}, {"id": "T-2", "priority": "high", "subject": "b", "minutes": 90},
           {"id": "T-3", "priority": "low", "subject": "c", "minutes": 90}]


@pytest.mark.item(C, "5s", "the small functions", files=[SMALL])
@pytest.mark.parametrize("name,cases", [
    ("parse_ticket", [("T-9;high;door is open;12",), ("T-9;high;door is open;12\n",), ("",), ("no semicolons",), ("T-1;low;a;b;3",),
                      ("T-1;low;a;soon",), ("T-1;low;3",)]),
    ("count_priorities", [(TICKETS,), ([],), (TICKETS[:1],)]),
    ("slowest", [(TICKETS,), ([],), (TICKETS[:1],), ([{"id": "T-7", "priority": "low", "subject": "x", "minutes": 0}],)]),
    ("make_report", [(TICKETS,), ([],), (TICKETS[1:],)]),
])
def test_5s_functions(name, cases):
    mine, ref = load(SMALL)
    for args in cases:
        call(mine, ref, name, *args)


@pytest.mark.item(C, "5s", "read the file", files=[SMALL])
def test_5s_read(tmp_path):
    mine, ref = load(SMALL)
    path = tmp_path / "week.txt"
    for text in ("T-1;low;a;5\nbroken\n\nT-2;high;b;x\nT-3;high;c;7", "", "broken\n"):
        path.write_text(text, encoding="utf-8")
        read_with(mine, ref, "read_tickets", path)


@pytest.mark.item(C, "5s", "the whole program", files=[SMALL])
def test_5s_program():
    same_lines("exercise.py", *run_both(SMALL))


# ---------- 5t: debugging ----------
@pytest.mark.item(C, "5t", "debugger answers", files=[DBG_ANSWERS])
def test_5t_debugger_answers(note):
    note(f"{check_quiz(DBG_ANSWERS)} answers correct")


@pytest.mark.item(C, "5t", "fix buggy_average", files=[BUGGY])
def test_5t_buggy_average():
    mine, ref = both(BUGGY)
    for numbers in ([2, 4, 6], [10], [1, 2], [-3, 3, 9, 1], []):
        try:
            got = mine.average(numbers)
        except ZeroDivisionError:
            raise AssertionError(f"average({numbers}) crashed with ZeroDivisionError")
        expected = ref.average(numbers)
        assert got == pytest.approx(expected), f"average({numbers}) should be {expected}, got {got}"


# ---------- 5u: the slot machine ----------
@pytest.mark.item(C, "5u", "slots: payout", files=[SLOTS])
def test_5u_payout():
    mine, ref = both(SLOTS)
    for reels in itertools.product(ref.SYMBOLS, repeat=3):
        for bet in (1, 7):
            expected, got = ref.payout(list(reels), bet), mine.payout(list(reels), bet)
            assert got == expected, f"payout({list(reels)}, {bet}) should be {expected}, got {got}"


@pytest.mark.item(C, "5u", "slots: parse_bet", files=[SLOTS])
def test_5u_parse_bet():
    mine, ref = both(SLOTS)
    for text, balance in [("10", 100), (" 5 ", 100), ("100", 100), ("101", 100), ("0", 100),
                          ("-3", 100), ("abc", 100), ("", 100), ("2.5", 100), ("1", 1)]:
        expected, got = ref.parse_bet(text, balance), mine.parse_bet(text, balance)
        assert got == expected, f"parse_bet({text!r}, {balance}) should be {expected!r}, got {got!r}"


@pytest.mark.item(C, "5u", "slots: spin", files=[SLOTS])
def test_5u_spin():
    mine, ref = both(SLOTS)
    for seed in range(5):
        r1, r2 = random.Random(seed), random.Random(seed)
        for _ in range(20):
            expected, got = ref.spin(r1), mine.spin(r2)
            assert got == expected, f"with seed {seed} expected {expected}, got {got} (use rng.choice(SYMBOLS) 3 times)"


@pytest.mark.item(C, "5u", "slots: full game", files=[SLOTS])
@pytest.mark.parametrize("seed,stdin", [("7", "10\n10\nabc\n50\n5\nq\n"), ("42", "100\n"), ("3", "1\n" * 30)])
def test_5u_game(seed, stdin):
    env = {"SLOTS_SEED": seed}
    expected = last_line(run_py(reference(SLOTS), stdin, env_extra=env).stdout)
    proc = run_py(learner(SLOTS), stdin, env_extra=env)
    assert proc.returncode == 0, f"crashed: {last_line(proc.stderr)}"
    assert last_line(proc.stdout) == expected, f"seed {seed}: expected {expected!r}, got {last_line(proc.stdout)!r}"


# ---------- 5v and 5w: tkinter ----------
@pytest.fixture
def tk_root():
    tk = pytest.importorskip("tkinter")
    roots = []

    def make():
        try:
            root = tk.Tk()
        except tk.TclError as exc:
            pytest.skip(f"no display for tkinter here ({exc}); CI will grade this")
        root.withdraw()
        roots.append(root)
        return root

    yield make
    for root in roots:
        try:
            root.destroy()
        except tk.TclError:
            pass


@pytest.mark.item(C, "5v", "yes/no GUI", files=[YESNO])
def test_5v_yesno(tk_root):
    import tkinter as tk
    mine, ref = both(YESNO)
    ref_app = ref.YesNoApp(tk_root())
    ref_app.yes_button.invoke()
    expected = ref_app.label.cget("text")

    root = tk_root()
    app = mine.YesNoApp(root)
    for name in ("yes_button", "no_button"):
        assert hasattr(app, name), f"YesNoApp has no self.{name}"
    assert app.yes_button.cget("text") == "Yes" and app.no_button.cget("text") == "No", "button texts should be Yes / No"
    app.yes_button.invoke()
    assert app.label.cget("text") == expected, f"after Yes the label should say {expected!r}"
    app.no_button.invoke()
    try:
        root.winfo_exists()
        closed = False
    except tk.TclError:
        closed = True
    assert closed, "clicking No should close (destroy) the window"


@pytest.mark.item(C, "5w", "calculator: calculate()", files=[CALC])
def test_5w_calculate():
    mine, ref = both(CALC)
    for a, op, b in [(2, "+", 3), (2, "-", 5), (6, "*", 7), (9, "/", 4), (1.5, "*", 2), (-1, "/", 8)]:
        assert mine.calculate(a, op, b) == pytest.approx(ref.calculate(a, op, b)), f"calculate({a}, {op!r}, {b})"
    with pytest.raises(ZeroDivisionError):
        mine.calculate(1, "/", 0)


SEQUENCES = ["12", "12+3=", "7-10=", "9/4=", "1.5*2=", "2+3*4=", "1/0=", "5+5=+1=", "1..5+1=", "123C", "8*", "C"]


@pytest.mark.item(C, "5w", "calculator: button presses", files=[CALC])
@pytest.mark.parametrize("keys", SEQUENCES)
def test_5w_presses(tk_root, keys):
    mine, ref = both(CALC)
    ref_app = ref.CalculatorApp(tk_root())
    app = mine.CalculatorApp(tk_root())
    for key in keys:
        ref_app.press(key)
        app.press(key)
    expected, got = ref_app.display.get(), app.display.get()
    assert got == expected, f"pressing {' '.join(keys)} should show {expected!r}, shows {got!r}"


# ---------- 5x: the assessment ----------
RUN = """
import builtins, runpy, sys
lines = sys.stdin.read().splitlines()
def type_a_line(prompt=""):
    if not lines:
        raise EOFError("the program asked for more input, after the word that ends it")
    return lines.pop(0)
builtins.input = type_a_line
runpy.run_path(sys.argv[1], run_name="__main__")
"""


def typed(path: Path, answers: list[str]) -> list[str]:
    """The output of the program when these lines are typed, without the texts of its input() calls."""
    what = f"typed {', '.join(answers)}"
    try:
        proc = subprocess.run([sys.executable, "-X", "utf8", "-c", RUN, str(path)], input="\n".join(answers) + "\n", capture_output=True,
                              text=True, encoding="utf-8", cwd=path.parent, timeout=20)
    except subprocess.TimeoutExpired:
        raise AssertionError(f"{what}: the program didn't end. Is there a loop that never stops?") from None
    assert proc.returncode == 0, f"{what}: the program stopped with {last_line(proc.stderr)}"
    return proc.stdout.splitlines()


def reread(rel, lessons, grade):
    """Run grade(rel), and put the lessons to reread in front of its message once the learner has written something."""
    try:
        grade(rel)
    except (AssertionError, pytest.fail.Exception) as err:
        pytest.fail(("" if has_fillmein(rel) else f"Worth rereading: {lessons}. ") + str(err), pytrace=False)


@pytest.mark.item(C, "5x", "assessment: ask and sum up", files=[f"{TEST}/a1_waiting.py"], retake=[f"{TEST}/b1_printing.py"])
def test_5x_ask(note):
    def grade(rel):
        stop = "done" if "a1_" in rel else "stop"
        numbers = [["60"], ["20"], [], ["x", "7"], ["19", "61"], ["12", "75", "soon", "60"], ["3", "many", "20", "4"], ["x", ""], [" 7 ", "8", "2.5", "100"], ["0"]]
        for answers in numbers:
            for end in (stop, f" {stop.upper()} "):
                answers = [*answers[:4], end]
                got, expected = (typed(p(rel), answers) for p in (learner, reference))
                same_lines("typed " + ", ".join(a or "(only Enter)" for a in answers), got, expected)
    either(note, lambda rel: reread(rel, "5h, 5k, 5p", grade), f"{TEST}/a1_waiting.py", f"{TEST}/b1_printing.py")


def grade_functions(rel: str, reader: str, texts: list[str], others: list[tuple], tmp_path):
    mine, ref = load(rel)
    path = tmp_path / "log.txt"
    for text in texts:
        path.write_text(text, encoding="utf-8")
        expected = read_with(mine, ref, reader, path)
        for name in others:
            if isinstance(name, str):
                call(mine, ref, name, expected)
    for name, *args in (o for o in others if not isinstance(o, str)):
        call(mine, ref, name, *args)
    same_lines(Path(rel).name, *run_both(rel))


@pytest.mark.item(C, "5x", "assessment: a log file", files=[f"{TEST}/a2_doors.py"], retake=[f"{TEST}/b2_backups.py"])
def test_5x_file(tmp_path, note):
    def grade(rel):
        if "a2_" in rel:
            grade_functions(rel, "read_events", ["08:01;kim;lab;ok\n\n08:05;ben;lab;denied\nbroken;line\n08:06;ben;attic;denied\n08:09;zoe;lab;denied", "", "x\n"],
                            ["count_doors", "denied_per_person", ("to_check", {"zoe": 2, "ada": 3, "ben": 1}, 2), ("to_check", {}, 1), ("to_check", {"zoe": 1}, 2)], tmp_path)
        else:
            grade_functions(rel, "read_backups", ["mon,web,ok\n\nmon,mail,failed\nbroken\ntue,mail,failed\ntue,web,failed", "", "a,b\n"],
                            ["count_days", "failed_per_computer", ("worst", {"files": 1, "mail": 4, "web": 4}), ("worst", {}), ("worst", {"web": 1})], tmp_path)
    either(note, lambda rel: reread(rel, "5n, 5o, 5r, 5s", grade), f"{TEST}/a2_doors.py", f"{TEST}/b2_backups.py")


@pytest.mark.item(C, "5x", "assessment: repair it", files=[f"{TEST}/a3_fix_passwords.py"], retake=[f"{TEST}/b3_fix_logins.py"])
def test_5x_repair(note):
    lists = [["short", "a-long-enough-one"], ["elevenchars", "twelve-chars"], ["one"], [], ["the longest comes first here", "x", "y"]]
    cases = {
        "a3": [("count_short", lists), ("longest", lists), ("percent", [(1, 4), (0, 0), (3, 0), (5, 5)])],
        "b3": [("logins_per_person", [["kim", "ada", "kim"], [], ["zoe", "zoe", "zoe"]]), ("count_slow", [["9", "12", "100", "10"], [], ["8", "7"], ["11"]]),
               ("first_name", [["kim", "ada", "zoe"], ["ada", "kim"], [], ["zoe", "kim", "ben"]])],
    }

    def grade(rel):
        mine, ref = load(rel)
        for name, values in cases[Path(rel).name[:2]]:
            for value in values:
                call(mine, ref, name, *(value if name == "percent" else [value]))
        same_lines(Path(rel).name, *run_both(rel))
    either(note, lambda rel: reread(rel, "5j, 5m, 5t", grade), f"{TEST}/a3_fix_passwords.py", f"{TEST}/b3_fix_logins.py")


@pytest.mark.item(C, "5x", "assessment: questions", files=[f"{TEST}/quiz_a.txt"], retake=[f"{TEST}/quiz_b.txt"])
def test_5x_quiz(note):
    either(note, check_assessment, f"{TEST}/quiz_a.txt", f"{TEST}/quiz_b.txt")
