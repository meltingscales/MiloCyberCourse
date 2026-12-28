import random

import pytest

import logisim
from helpers import check_answers, check_assessment, check_quiz, either, has_fillmein, learner, reference
from lc3 import AsmError, LC3Error, run_source, signed

C = "trackA-architecture"
P = "courses/trackA-architecture"
GATES = f"{P}/2a_gates/gates.circ"
NAND = f"{P}/2b_nand_only/nand_only.circ"
HALF = f"{P}/2c_half_adder/half_adder.circ"
FULL = f"{P}/2d_full_adder/full_adder.circ"
ADDER4 = f"{P}/2e_adder4/adder4.circ"
QUIZ = f"{P}/2f_numbers/numbers_quiz.py"
ADD = f"{P}/2g_add/add.asm"
SUB = f"{P}/2h_subtract/subtract.asm"
MUL = f"{P}/2i_multiply/multiply.asm"
HELLO = f"{P}/2j_hello/hello.asm"
MAX = f"{P}/2k_max/max.asm"
SHOUT = f"{P}/2l_shout/shout.asm"


# ---------------- Logisim ----------------
def compare_circuits(rel):
    ref_path = reference(rel)
    mine_path = learner(rel)
    ref_in, ref_out = logisim.pins(ref_path)
    my_in, my_out = logisim.pins(mine_path)
    for name, width in {**ref_in, **ref_out}.items():
        have = my_in.get(name, my_out.get(name))
        assert have is not None, f"no pin labeled '{name}' (labels must match exactly, including case)"
        assert have == width, f"pin '{name}' should be {width} bit(s) wide, it is {have}"
    for name in ref_out:
        assert name in my_out, f"pin '{name}' should be an OUTPUT pin"
    expected = logisim.truth_table(ref_path)
    got = logisim.truth_table(mine_path)
    for key, outs in expected.items():
        mine = got.get(key)
        inputs = " ".join(f"{n}={v}" for n, v in key)
        assert mine is not None, f"Logisim gave no result for {inputs}"
        for name, value in outs.items():
            have = mine.get(name, "?")
            if have != value:
                why = " (U = nothing connected, E = conflicting/error)" if set(have) & {"U", "E", "x"} else ""
                raise AssertionError(f"for {inputs}: {name} should be {value}, got {have}{why}")
    return len(expected)


def forbid(rel, allowed_gates=None, banned_libs=("#Arithmetic", "#Plexers", "#Memory")):
    for lib, name in logisim.components(learner(rel)):
        if lib in banned_libs:
            raise AssertionError(f"'{name}' from {lib.lstrip('#')} isn't allowed here; build it from gates")
        if allowed_gates is not None and lib == "#Gates" and name not in allowed_gates:
            raise AssertionError(f"only {', '.join(allowed_gates)} allowed here, found a {name}")


@pytest.mark.item(C, "A2a", "logic gates (built-in)", files=[GATES])
def test_A2a_gates(note):
    note(f"{compare_circuits(GATES)} rows match")


@pytest.mark.item(C, "A2b", "everything from NAND", files=[NAND])
def test_A2b_nand_only(note):
    forbid(NAND, allowed_gates={"NAND Gate"})
    note(f"{compare_circuits(NAND)} rows match")


@pytest.mark.item(C, "A2c", "half adder", files=[HALF])
def test_A2c_half_adder():
    forbid(HALF)
    compare_circuits(HALF)


@pytest.mark.item(C, "A2d", "full adder", files=[FULL])
def test_A2d_full_adder():
    forbid(FULL)
    compare_circuits(FULL)


@pytest.mark.item(C, "A2e", "4-bit ripple-carry adder", files=[ADDER4])
def test_A2e_adder4(note):
    forbid(ADDER4)
    note(f"{compare_circuits(ADDER4)} rows match")


# ---------------- numbers ----------------
@pytest.mark.item(C, "A2f", "binary, hex, two's complement", files=[QUIZ])
def test_A2f_numbers(note):
    note(f"{check_quiz(QUIZ)} answers correct")


# ---------------- LC-3 ----------------
def run(rel, root, **kwargs):
    path = reference(rel) if root == "ref" else learner(rel)
    source = path.read_text(encoding="utf-8")
    try:
        return run_source(source, max_steps=200_000, **kwargs)
    except AsmError as exc:
        raise AssertionError(f"{path.name} doesn't assemble: {exc}")
    except LC3Error as exc:
        raise AssertionError(f"{path.name} crashed: {exc}")


def compare_r0(rel, cases):
    for regs, memory in cases:
        expected = signed(run(rel, "ref", regs=regs, memory=memory).reg[0])
        got = signed(run(rel, "mine", regs=regs, memory=memory).reg[0])
        shown = ", ".join(f"R{i}={signed(v & 0xFFFF)}" for i, v in regs.items())
        assert got == expected, f"with {shown}: R0 should be {expected}, got {got}"


def pairs(lo, hi, n=12, seed=0):
    rng = random.Random(seed)
    return [({1: rng.randint(lo, hi), 2: rng.randint(lo, hi)}, None) for _ in range(n)]


@pytest.mark.item(C, "A2g", "LC-3: add", files=[ADD])
def test_A2g_add():
    compare_r0(ADD, [({1: 3, 2: 4}, None), ({1: -5, 2: 5}, None), ({1: 0, 2: 0}, None)] + pairs(-1000, 1000))


@pytest.mark.item(C, "A2h", "LC-3: subtract", files=[SUB])
def test_A2h_subtract():
    compare_r0(SUB, [({1: 10, 2: 3}, None), ({1: 3, 2: 10}, None), ({1: -7, 2: -7}, None)] + pairs(-1000, 1000, seed=1))


@pytest.mark.item(C, "A2i", "LC-3: multiply (loop)", files=[MUL])
def test_A2i_multiply():
    compare_r0(MUL, [({1: 6, 2: 7}, None), ({1: 9, 2: 0}, None), ({1: 0, 2: 9}, None), ({1: 1, 2: 1}, None)]
               + pairs(0, 120, seed=2))


@pytest.mark.item(C, "A2j", "LC-3: hello world", files=[HELLO])
def test_A2j_hello():
    expected = run(HELLO, "ref").out
    got = run(HELLO, "mine").out
    assert got == expected, f"should print {expected!r}, printed {got!r}"


@pytest.mark.item(C, "A2k", "LC-3: array max", files=[MAX])
def test_A2k_max():
    compare_arrays(MAX)


def compare_arrays(rel):
    """R1 = where the numbers are, R2 = how many. Compares R0 for several arrays."""
    rng = random.Random(3)
    arrays = [[5], [1, 9, 3], [-4, -2, -9], [0, -1], [7, 7, 7]] + \
             [[rng.randint(-3000, 3000) for _ in range(rng.randint(1, 20))] for _ in range(8)]
    for values in arrays:
        memory = {0x4000 + i: v for i, v in enumerate(values)}
        regs = {1: 0x4000, 2: len(values)}
        expected = signed(run(rel, "ref", regs=regs, memory=memory).reg[0])
        got = signed(run(rel, "mine", regs=regs, memory=memory).reg[0])
        assert got == expected, f"array {values}: R0 should be {expected}, got {got}"


@pytest.mark.item(C, "A2l", "LC-3: SHOUT (GETC/OUT)", files=[SHOUT])
@pytest.mark.parametrize("text", ["hi\n", "Hack the planet!\n", "\n", "abc xyz 123 {}~\n", "ALREADY LOUD\n"])
def test_A2l_shout(text):
    expected = run(SHOUT, "ref", stdin=text).out
    got = run(SHOUT, "mine", stdin=text).out
    assert got == expected, f"typing {text!r} should print {expected!r}, printed {got!r}"


# ---------------- the quick quiz of each lesson (2f's exercise is one already) ----------------
LESSONS = ["2a_gates", "2b_nand_only", "2c_half_adder", "2d_full_adder", "2e_adder4", "2g_add", "2h_subtract", "2i_multiply",
           "2j_hello", "2k_max", "2l_shout"]


@pytest.mark.parametrize("rel", [
    pytest.param(f"{P}/{lesson}/quiz.txt", id="A" + lesson[:2], marks=pytest.mark.item(C, f"A{lesson[:2]}", "quick quiz", files=[f"{P}/{lesson}/quiz.txt"]))
    for lesson in LESSONS])
def test_A_quiz(note, rel):
    note(f"{check_answers(rel)} answers correct")


# ---------------- 2m: the assessment ----------------
A2M = f"{P}/2m_assessment"


def reread(rel, lessons, check):
    """Run check(rel), and put the lessons to reread in front of its message once the learner has written something."""
    try:
        check(rel)
    except (AssertionError, pytest.fail.Exception) as err:
        pytest.fail(("" if has_fillmein(rel) else f"Worth rereading: {lessons}. ") + str(err), pytrace=False)


@pytest.mark.item(C, "A2m", "assessment: circuit", files=[f"{A2M}/a1_select.circ"], retake=[f"{A2M}/b1_alarm.circ"])
def test_A2m_circuit(note):
    def grade(rel):
        forbid(rel)
        compare_circuits(rel)
    either(note, lambda rel: reread(rel, "A2a, A2b", grade), f"{A2M}/a1_select.circ", f"{A2M}/b1_alarm.circ")


@pytest.mark.item(C, "A2m", "assessment: program", files=[f"{A2M}/a2_sum_positive.asm"], retake=[f"{A2M}/b2_count_negative.asm"])
def test_A2m_program(note):
    either(note, lambda rel: reread(rel, "A2i, A2k", compare_arrays), f"{A2M}/a2_sum_positive.asm", f"{A2M}/b2_count_negative.asm")


@pytest.mark.item(C, "A2m", "assessment: questions", files=[f"{A2M}/quiz_a.txt"], retake=[f"{A2M}/quiz_b.txt"])
def test_A2m_quiz(note):
    either(note, check_assessment, f"{A2M}/quiz_a.txt", f"{A2M}/quiz_b.txt")
