import itertools
import random

import pytest

from helpers import both, check_quiz, last_line, learner, reference, run_py

C = "course901-programmingBasics"
P = "courses/course901-programmingBasics"
REPL = f"{P}/1a_repl/repl_answers.py"
TYPES = f"{P}/1b_datatypes/datatypes.py"
GREET = f"{P}/1c_input/greet.py"
DBG_ANSWERS = f"{P}/1d_debugger/debugger_answers.py"
BUGGY = f"{P}/1d_debugger/buggy_average.py"
ADD = f"{P}/1e_addition/add.py"
SLOTS = f"{P}/1f_slots/slots.py"
YESNO = f"{P}/1g_yesno_gui/yesno.py"
CALC = f"{P}/1h_calculator/calculator.py"


# ---------- 1a ----------
@pytest.mark.item(C, "p1a", "REPL answers", files=[REPL])
def test_p1a_repl(note):
    note(f"{check_quiz(REPL)} answers correct")


# ---------- 1b ----------
TYPE_SAMPLES = [3, 3.0, "3", True, None, [3], (3,), {"a": 3}, {3}]


@pytest.mark.item(C, "p1b", "data types", files=[TYPES])
@pytest.mark.parametrize("func,cases", [
    ("type_name", [(v,) for v in TYPE_SAMPLES]),
    ("to_number", [("42",), ("3.5",), (" -7 ",), ("0",), ("1e3",)]),
    ("word_counts", [("the cat The",), ("",), ("Hack the planet hack THE planet",)]),
    ("evens", [([1, 2, 3, 4],), ([],), ([7, -2, 0, 9, 10],)]),
    ("swap", [((1, "a"),), ((None, [1]),)]),
    ("is_truthy", [(v,) for v in (0, 1, "", "0", [], [0], None, 0.0, {}, " ")]),
])
def test_p1b_datatypes(func, cases):
    mine, ref = both(TYPES)
    for args in cases:
        expected = getattr(ref, func)(*args)
        got = getattr(mine, func)(*args)
        assert got == expected and type(got) is type(expected), \
            f"{func}{args!r}: expected {expected!r}, got {got!r}"


# ---------- 1c ----------
@pytest.mark.item(C, "p1c", "greet (stdin/stdout)", files=[GREET])
@pytest.mark.parametrize("stdin", ["Milo\n14\n", "  Ada \n 36 \n", "Kevin Mitnick\n0\n"])
def test_p1c_greet(stdin):
    expected = last_line(run_py(reference(GREET), stdin).stdout)
    proc = run_py(learner(GREET), stdin)
    assert proc.returncode == 0, f"crashed: {last_line(proc.stderr)}"
    assert last_line(proc.stdout) == expected, f"input {stdin!r}: expected last line {expected!r}, got {last_line(proc.stdout)!r}"


# ---------- 1d ----------
@pytest.mark.item(C, "p1d", "debugger answers", files=[DBG_ANSWERS])
def test_p1d_debugger_answers(note):
    note(f"{check_quiz(DBG_ANSWERS)} answers correct")


@pytest.mark.item(C, "p1d", "fix buggy_average", files=[BUGGY])
def test_p1d_buggy_average():
    mine, ref = both(BUGGY)
    for numbers in ([2, 4, 6], [10], [1, 2], [-3, 3, 9, 1], []):
        try:
            got = mine.average(numbers)
        except ZeroDivisionError:
            raise AssertionError(f"average({numbers}) crashed with ZeroDivisionError")
        expected = ref.average(numbers)
        assert got == pytest.approx(expected), f"average({numbers}) should be {expected}, got {got}"


# ---------- 1e ----------
@pytest.mark.item(C, "p1e", "addition", files=[ADD])
@pytest.mark.parametrize("stdin", ["2\n40\n", "-5\n5\n", "  7 \n 8\n", "abc\n1\n", "1\n2.5\n", "123456789\n987654321\n"])
def test_p1e_addition(stdin):
    expected = last_line(run_py(reference(ADD), stdin).stdout)
    proc = run_py(learner(ADD), stdin)
    assert proc.returncode == 0, f"crashed on input {stdin!r}: {last_line(proc.stderr)}"
    assert last_line(proc.stdout) == expected, f"input {stdin!r}: expected {expected!r}, got {last_line(proc.stdout)!r}"


# ---------- 1f ----------
@pytest.mark.item(C, "p1f", "slots: payout", files=[SLOTS])
def test_p1f_payout():
    mine, ref = both(SLOTS)
    for reels in itertools.product(ref.SYMBOLS, repeat=3):
        for bet in (1, 7):
            expected, got = ref.payout(list(reels), bet), mine.payout(list(reels), bet)
            assert got == expected, f"payout({list(reels)}, {bet}) should be {expected}, got {got}"


@pytest.mark.item(C, "p1f", "slots: parse_bet", files=[SLOTS])
def test_p1f_parse_bet():
    mine, ref = both(SLOTS)
    for text, balance in [("10", 100), (" 5 ", 100), ("100", 100), ("101", 100), ("0", 100),
                          ("-3", 100), ("abc", 100), ("", 100), ("2.5", 100), ("1", 1)]:
        expected, got = ref.parse_bet(text, balance), mine.parse_bet(text, balance)
        assert got == expected, f"parse_bet({text!r}, {balance}) should be {expected!r}, got {got!r}"


@pytest.mark.item(C, "p1f", "slots: spin", files=[SLOTS])
def test_p1f_spin():
    mine, ref = both(SLOTS)
    for seed in range(5):
        r1, r2 = random.Random(seed), random.Random(seed)
        for _ in range(20):
            expected, got = ref.spin(r1), mine.spin(r2)
            assert got == expected, f"with seed {seed} expected {expected}, got {got} (use rng.choice(SYMBOLS) 3 times)"


@pytest.mark.item(C, "p1f", "slots: full game", files=[SLOTS])
@pytest.mark.parametrize("seed,stdin", [("7", "10\n10\nabc\n50\n5\nq\n"), ("42", "100\n"), ("3", "1\n" * 30)])
def test_p1f_game(seed, stdin):
    env = {"SLOTS_SEED": seed}
    expected = last_line(run_py(reference(SLOTS), stdin, env_extra=env).stdout)
    proc = run_py(learner(SLOTS), stdin, env_extra=env)
    assert proc.returncode == 0, f"crashed: {last_line(proc.stderr)}"
    assert last_line(proc.stdout) == expected, f"seed {seed}: expected {expected!r}, got {last_line(proc.stdout)!r}"


# ---------- tkinter ----------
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


@pytest.mark.item(C, "p1g", "yes/no GUI", files=[YESNO])
def test_p1g_yesno(tk_root):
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


@pytest.mark.item(C, "p1h", "calculator: calculate()", files=[CALC])
def test_p1h_calculate():
    mine, ref = both(CALC)
    for a, op, b in [(2, "+", 3), (2, "-", 5), (6, "*", 7), (9, "/", 4), (1.5, "*", 2), (-1, "/", 8)]:
        assert mine.calculate(a, op, b) == pytest.approx(ref.calculate(a, op, b)), f"calculate({a}, {op!r}, {b})"
    with pytest.raises(ZeroDivisionError):
        mine.calculate(1, "/", 0)


SEQUENCES = ["12", "12+3=", "7-10=", "9/4=", "1.5*2=", "2+3*4=", "1/0=", "5+5=+1=", "1..5+1=", "123C", "8*", "C"]


@pytest.mark.item(C, "p1h", "calculator: button presses", files=[CALC])
@pytest.mark.parametrize("keys", SEQUENCES)
def test_p1h_presses(tk_root, keys):
    mine, ref = both(CALC)
    ref_app = ref.CalculatorApp(tk_root())
    app = mine.CalculatorApp(tk_root())
    for key in keys:
        ref_app.press(key)
        app.press(key)
    expected, got = ref_app.display.get(), app.display.get()
    assert got == expected, f"pressing {' '.join(keys)} should show {expected!r}, shows {got!r}"
