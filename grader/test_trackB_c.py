import re
import secrets
import shutil
import subprocess
import time
from pathlib import Path

import pytest

from helpers import (check_answers, check_assessment, compile_c, either, has_fillmein, last_line, learner, load_module, reference,
                     run_bin, run_py)

C = "trackB-C"
P = "courses/trackB-C"
HELLO = f"{P}/3a_hello/hello.c"
ALLOC = f"{P}/3b_alloc/alloc.c"
MEMCPY = f"{P}/3c_memcpy/memcpy_demo.c"
SORT_C = f"{P}/3d_speed/sort.c"
SORT_PY = f"{P}/3d_speed/sort.py"
VULN = f"{P}/3e_dangerous/vuln.c"
PAYLOAD = f"{P}/3e_dangerous/payload.py"
VULN_FIXED = f"{P}/3e_dangerous/vuln_fixed.c"
LOOKUP = f"{P}/3e_dangerous/lookup.c"
INJECTION = f"{P}/3e_dangerous/injection.py"
LOOKUP_FIXED = f"{P}/3e_dangerous/lookup_fixed.c"
PINS = f"{P}/1a_from_python/pins.c"
ARRAYS = f"{P}/1b_addresses/arrays.c"
PHONEBOOK = f"{P}/3e_dangerous/phonebook.txt"
STUDENT = f"{P}/3f_structs/student.c"
HEX_BYTES = f"{P}/3h_hex_and_bytes/hex_bytes.c"

ASAN = ("-fsanitize=address", "-fno-omit-frame-pointer")
UNSAFE = ("-O0", "-fno-stack-protector", "-U_FORTIFY_SOURCE")


def build_pair(rel, tmp_path, flags=()):
    """Compile the reference first (so a missing gcc/solution skips), then the learner's file."""
    ref_dir, my_dir = tmp_path / "ref", tmp_path / "mine"
    ref_dir.mkdir(exist_ok=True)
    my_dir.mkdir(exist_ok=True)
    ref_bin = compile_c(reference(rel), ref_dir, "ref", flags)
    my_bin = compile_c(learner(rel), my_dir, "mine", flags)
    return my_bin, ref_bin


def out(proc) -> str:
    return proc.stdout.decode(errors="replace")


def assert_clean(proc, what):
    err = proc.stderr.decode(errors="replace")
    if "AddressSanitizer" in err or "LeakSanitizer" in err:
        summary = next((l for l in err.splitlines() if "SUMMARY" in l), "sanitizer error")
        raise AssertionError(f"{what}: {summary.strip()}")
    assert proc.returncode == 0, f"{what} exited with code {proc.returncode}: {err.strip()[:200]}"


def compare_runs(rel, tmp_path, cases):
    """Same output as the reference for each list of arguments, and no memory mistakes."""
    mine, ref = build_pair(rel, tmp_path, ASAN)
    for args in cases:
        shown = f"./{Path(rel).stem} {' '.join(args)}"
        try:
            proc = run_bin(mine, args=args, timeout=10)
        except subprocess.TimeoutExpired:
            raise AssertionError(f"{shown} didn't end after 10 seconds. Is there a loop that never stops?") from None
        assert_clean(proc, shown)
        expected, got = out(run_bin(ref, args=args)).splitlines(), out(proc).splitlines()
        for i, line in enumerate(expected):
            assert i < len(got), f"{shown}: line {i + 1} is missing, expected {line!r}"
            assert got[i] == line, f"{shown}: line {i + 1}: expected {line!r}, got {got[i]!r}"
        assert len(got) == len(expected), f"{shown}: extra output: {got[len(expected):]}"


# ---------- quick quizzes ----------
LESSONS = ["1a_from_python", "1b_addresses", "3a_hello", "3b_alloc", "3c_memcpy", "3d_speed", "3e_dangerous", "3f_structs",
           "3h_hex_and_bytes"]


@pytest.mark.parametrize("rel", [
    pytest.param(f"{P}/{lesson}/quiz.txt", id="B" + lesson[:2], marks=pytest.mark.item(C, f"B{lesson[:2]}", "quick quiz", files=[f"{P}/{lesson}/quiz.txt"]))
    for lesson in LESSONS])
def test_B_quiz(note, rel):
    note(f"{check_answers(rel)} answers correct")


# B3i and B3j are concept lessons: no exercise, graded by their quiz only (literal markers so check_curriculum sees them).
@pytest.mark.item(C, "B3i", "quick quiz", files=[f"{P}/3i_the_stack/quiz.txt"])
def test_B3i_quiz(note):
    note(f"{check_answers(f'{P}/3i_the_stack/quiz.txt')} answers correct")


@pytest.mark.item(C, "B3j", "quick quiz", files=[f"{P}/3j_protections/quiz.txt"])
def test_B3j_quiz(note):
    note(f"{check_answers(f'{P}/3j_protections/quiz.txt')} answers correct")


# ---------- 1a-1b ----------
@pytest.mark.item(C, "B1a", "strong PINs", files=[PINS])
def test_B1a_pins(tmp_path):
    compare_runs(PINS, tmp_path, [["4828", "4830"], ["7", "7"], ["998", "1002"], ["2985", "3002"], ["0", "3"], ["9", "8"]])


@pytest.mark.item(C, "B1b", "sum, swap, reverse", files=[ARRAYS])
def test_B1b_arrays(tmp_path):
    compare_runs(ARRAYS, tmp_path, [["5", "8", "13", "21"], ["1", "2", "3", "4", "5"], ["7"], ["-4", "9"], [str(n) for n in range(10, 110, 10)]])


# ---------- 3a-3c ----------
@pytest.mark.item(C, "B3a", "hello + printf", files=[HELLO])
def test_B3a_hello(tmp_path):
    mine, ref = build_pair(HELLO, tmp_path)
    expected, got = out(run_bin(ref)).splitlines(), out(run_bin(mine)).splitlines()
    for i, line in enumerate(expected):
        assert i < len(got), f"missing line {i + 1}: expected {line!r}"
        assert got[i] == line, f"line {i + 1}: expected {line!r}, got {got[i]!r}"
    assert len(got) == len(expected), f"extra output: {got[len(expected):]}"
    source = learner(HELLO).read_text()
    for literal in ("42", "3.14", "cyber", "ff", "FF", "100%"):
        assert not re.search(r'printf\("[^"]*' + re.escape(literal), source), \
            f"don't hard-code {literal!r} in a printf string; print the variable with a format specifier"


@pytest.mark.item(C, "B3b", "malloc/calloc/free", files=[ALLOC])
def test_B3b_alloc(tmp_path):
    mine, ref = build_pair(ALLOC, tmp_path, ASAN)
    expected = out(run_bin(ref)).splitlines()
    proc = run_bin(mine)
    assert_clean(proc, "alloc")
    lines = out(proc).splitlines()
    assert len(lines) == 2, f"expected exactly 2 lines (malloc:..., calloc:...), got {len(lines)}"
    assert re.fullmatch(r"malloc:( [0-9a-f]{2}){16}", lines[0]), f"bad malloc line: {lines[0]!r}"
    assert lines[1] == expected[1], f"calloc line should be {expected[1]!r}, got {lines[1]!r}"


@pytest.mark.item(C, "B3c", "memcpy demo (freebie)", files=[MEMCPY])
def test_B3c_memcpy(tmp_path):
    mine, ref = build_pair(MEMCPY, tmp_path, ASAN)
    proc = run_bin(mine)
    assert_clean(proc, "memcpy_demo")
    assert out(proc) == out(run_bin(ref)), "output differs from the reference. Did you change the freebie?"


# ---------- 3d ----------
@pytest.mark.item(C, "B3d", "qsort 1M numbers (speed)", files=[SORT_C])
def test_B3d_sort(tmp_path, note):
    mine, ref = build_pair(SORT_C, tmp_path, ("-O2",))
    n = 1_000_000
    expected = last_line(out(run_bin(ref, args=[n])))
    start = time.perf_counter()
    proc = run_bin(mine, args=[n])
    c_time = time.perf_counter() - start
    assert proc.returncode == 0, f"sort crashed (exit {proc.returncode})"
    assert last_line(out(proc)) == expected, f"expected {expected!r}, got {last_line(out(proc))!r}"
    small = last_line(out(run_bin(ref, args=[11])))
    assert last_line(out(run_bin(mine, args=[11]))) == small, f"with N=11 expected {small!r}"

    start = time.perf_counter()
    py = run_py(reference(SORT_PY), args=[n], timeout=120)
    py_time = time.perf_counter() - start
    assert last_line(py.stdout) == expected, "sort.py and sort.c disagree?! (tell your teacher)"
    note(f"C {c_time:.2f}s vs Python {py_time:.2f}s ({py_time / max(c_time, 1e-3):.0f}x)")


# ---------- 3e ----------
def lookup_dir(tmp_path, flag):
    work = tmp_path / "work"
    work.mkdir(exist_ok=True)
    shutil.copy(reference(PHONEBOOK), work / "phonebook.txt")
    (work / "secret.txt").write_text(f"{flag}\n")
    return work


@pytest.mark.item(C, "B3e", "exploit the buffer overflow", files=[PAYLOAD])
def test_B3e_overflow_exploit(tmp_path):
    vuln = compile_c(reference(VULN), tmp_path, "vuln", UNSAFE)
    data = load_module(learner(PAYLOAD)).payload()
    assert isinstance(data, bytes), "payload() must return bytes, e.g. b'AAAA'"
    assert len(data) <= 64, "vuln only reads 64 bytes"
    text = out(run_bin(vuln, stdin=data))
    assert "ACCESS GRANTED" in text, f"not granted. vuln said: {last_line(text.split('Message')[0])!r}"


@pytest.mark.item(C, "B3e", "fix the buffer overflow", files=[VULN_FIXED])
def test_B3e_overflow_fixed(tmp_path):
    mine, ref = build_pair(VULN_FIXED, tmp_path, UNSAFE)
    attacks = [b"Milo\n", b"A" * 16 + (0x1337).to_bytes(4, "little"), b"B" * 64, b"0123456789abcdefghij\n"]
    for data in attacks:
        expected, got = out(run_bin(ref, stdin=data)), out(run_bin(mine, stdin=data))
        assert "ACCESS GRANTED" not in got, f"still exploitable with input {data[:24]!r}..."
        assert got == expected, f"input {data[:24]!r}: expected {expected!r}, got {got!r}"


@pytest.mark.item(C, "B3e", "exploit the command injection", files=[INJECTION])
def test_B3e_injection_exploit(tmp_path):
    lookup = compile_c(reference(LOOKUP), tmp_path, "lookup")
    flag = "FLAG{" + secrets.token_hex(8) + "}"
    work = lookup_dir(tmp_path, flag)
    line = load_module(learner(INJECTION)).injection()
    assert isinstance(line, str) and "\n" not in line, "injection() must return one line of text"
    assert len(line) < 63, "lookup only reads 63 characters"
    text = out(run_bin(lookup, stdin=line + "\n", cwd=work))
    assert flag in text, f"secret.txt was not printed. lookup said: {text.strip()[-120:]!r}"


@pytest.mark.item(C, "B3e", "fix the command injection", files=[LOOKUP_FIXED])
def test_B3e_injection_fixed(tmp_path):
    mine, ref = build_pair(LOOKUP_FIXED, tmp_path)
    flag = "FLAG{" + secrets.token_hex(8) + "}"
    work = lookup_dir(tmp_path, flag)
    inputs = ["Alice", "milo example", "zzz", "' secret.txt #", "x'; cat secret.txt; echo '", "$(cat secret.txt)",
              "`cat secret.txt`", "a|cat secret.txt", "O'Brien"]
    for line in inputs:
        expected = run_bin(ref, stdin=line + "\n", cwd=work)
        got = run_bin(mine, stdin=line + "\n", cwd=work)
        assert flag not in out(got), f"still injectable with {line!r}"
        assert (out(got), got.returncode) == (out(expected), expected.returncode), \
            f"input {line!r}: expected {out(expected)!r} (exit {expected.returncode}), got {out(got)!r} (exit {got.returncode})"


# ---------- 3h: hex and bytes ----------
@pytest.mark.item(C, "B3h", "bytes of an int", files=[HEX_BYTES])
def test_B3h_hex_bytes(tmp_path):
    compare_runs(HEX_BYTES, tmp_path, [["443"], ["0"], ["255"], ["2130706432"], ["-1"], ["-2"], ["287454020"],
                                       ["5", "256", "65536"], ["1", "-1", "255"]])


# ---------- 3f ----------
@pytest.mark.item(C, "B3f", "structs", files=[STUDENT])
def test_B3f_structs(tmp_path):
    mine, ref = build_pair(STUDENT, tmp_path, ASAN)
    proc = run_bin(mine)
    assert_clean(proc, "student")
    expected, got = out(run_bin(ref)).splitlines(), out(proc).splitlines()
    for i, line in enumerate(expected):
        assert i < len(got) and got[i] == line, f"line {i + 1}: expected {line!r}, got {got[i] if i < len(got) else None!r}"


# ---------- 3g: the assessment ----------
B3G = f"{P}/3g_assessment"
LONG = "a-name-that-is-much-too-long"


def reread(rel, lessons, check):
    """Run check(rel), and put the lessons to reread in front of its message once the learner has written something."""
    try:
        check(rel)
    except (AssertionError, pytest.fail.Exception) as err:
        pytest.fail(("" if has_fillmein(rel) else f"Worth rereading: {lessons}. ") + str(err), pytrace=False)


def grade_program(note, tmp_path, lessons, cases, a, b):
    def grade(rel):
        folder = tmp_path / Path(rel).stem
        folder.mkdir()
        compare_runs(rel, folder, cases)
    either(note, lambda rel: reread(rel, lessons, grade), a, b)


@pytest.mark.item(C, "B3g", "assessment: write it", files=[f"{B3G}/a1_hosts.c"], retake=[f"{B3G}/b1_users.c"])
def test_B3g_write(tmp_path, note):
    cases = [["web-01", "3", "printer", "9", "laptop", "0"], ["solo", "2"], ["x", "2", "y", "5", "z", "5"], ["none", "0", "zero", "0"],
             [LONG, "4", "exactly-15-char", "1"], ["eleven-char", "3", "twelve-chars", "7"]]
    grade_program(note, tmp_path, "B3b, B3f", cases, f"{B3G}/a1_hosts.c", f"{B3G}/b1_users.c")


@pytest.mark.item(C, "B3g", "assessment: repair it", files=[f"{B3G}/a2_fix_labels.c"], retake=[f"{B3G}/b2_fix_initials.c"])
def test_B3g_repair(tmp_path, note):
    cases = [["laptop", "printer"], ["x"], ["ada", "ben", "cleo"], ["ada", "ben", "cleo", "dan", "eve", "finn"], ["eleven-char", "twelve-chars"], [LONG, "pc"]]
    grade_program(note, tmp_path, "B1b, B3b, B3c", cases, f"{B3G}/a2_fix_labels.c", f"{B3G}/b2_fix_initials.c")


@pytest.mark.item(C, "B3g", "assessment: questions", files=[f"{B3G}/quiz_a.txt"], retake=[f"{B3G}/quiz_b.txt"])
def test_B3g_quiz(note):
    either(note, check_assessment, f"{B3G}/quiz_a.txt", f"{B3G}/quiz_b.txt")
