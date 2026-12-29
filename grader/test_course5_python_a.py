"""course5-pythonFromZero, first half: 5a to 5k. The second half is in test_course5_python_b.py."""
import ast

import pytest

from helpers import check_answers, check_quiz, learner
from screen import same_output, texts_in

C = "course5-pythonFromZero"
P = "courses/course5-pythonFromZero"
LESSONS = ["5a_print", "5b_numbers_and_text", "5c_variables", "5d_operators", "5e_input", "5f_converting", "5g_comparisons", "5h_if_else",
           "5i_lists", "5j_for_loops", "5k_while_loops"]
EX = {folder[:2]: f"{P}/{folder}/exercise.py" for folder in LESSONS}
REPL = f"{P}/5b_numbers_and_text/repl_answers.py"
GREET = f"{P}/5f_converting/greet.py"


@pytest.mark.parametrize("rel", [
    pytest.param(f"{P}/{folder}/quiz.txt", id=folder[:2], marks=pytest.mark.item(C, f"{folder[:2]}", "quick quiz", files=[f"{P}/{folder}/quiz.txt"]))
    for folder in LESSONS])
def test_5_quiz(note, rel):
    note(f"{check_answers(rel)} answers correct")


# ---------- without input() ----------
@pytest.mark.item(C, "5a", "a notice for the help desk", files=[EX["5a"]])
def test_5a_notice():
    same_output(EX["5a"])


@pytest.mark.item(C, "5b", "REPL answers", files=[REPL])
def test_5b_repl(note):
    note(f"{check_quiz(REPL)} answers correct")


@pytest.mark.item(C, "5b", "a label for a laptop", files=[EX["5b"]])
def test_5b_label():
    same_output(EX["5b"])
    numbers = [n.value for n in ast.walk(ast.parse(learner(EX["5b"]).read_text(encoding="utf-8-sig"))) if isinstance(n, ast.Constant)]
    texts = " ".join(texts_in(EX["5b"]))
    assert "----------" not in texts, "the output is right. Now let Python make the 30 dashes: one dash in quotes, times 30"
    assert "LAPTOP-0093" not in texts, 'the output is right. Now join the two texts "LAPTOP-" and "0093" with a +'
    assert 33 not in numbers and "33" not in texts, "the output is right. Now let Python count the characters of the passphrase, with len(...)"
    assert 159.6 not in numbers and "159.6" not in texts, "the output is right. Now let Python calculate the price: 8 times 19.95"


# ---------- the grader changes the values at the top ----------
def try_all(rel, cases, **how):
    """One row in the table for each exercise: the first case that goes wrong."""
    for typed, values in cases:
        same_output(rel, typed, values, **how)


@pytest.mark.item(C, "5c", "a sentence about failed logins", files=[EX["5c"]])
def test_5c_failed_logins():
    try_all(EX["5c"], [((), {}), ((), {"user": "mia", "address": "198.51.100.7", "failed": 7}), ((), {"failed": 41})])


@pytest.mark.item(C, "5d", "the end of a day", files=[EX["5d"]])
def test_5d_day():
    try_all(EX["5d"], [((), {}), ((), {"minutes": 45, "tickets": 7, "rate": 30.0}), ((), {"minutes": 480}), ((), {"minutes": 125, "tickets": 4})])


# ---------- with input() ----------
@pytest.mark.item(C, "5e", "a login name", files=[EX["5e"]])
def test_5e_login_name():
    try_all(EX["5e"], [(("Kim", "Moreno"), {}), (("  Ada ", "LOVELACE  "), {}), (("zoe", " van Dyk"), {})])


@pytest.mark.item(C, "5f", "greet", files=[GREET])
def test_5f_greet():
    try_all(GREET, [(("Milo", "14"), {}), (("  Ada ", " 36 "), {}), (("Kevin Mitnick", "0"), {})], last_only=True)


@pytest.mark.item(C, "5f", "the total of an invoice", files=[EX["5f"]])
def test_5f_invoice():
    try_all(EX["5f"], [(("7.5", "80", "41"), {}), (("8", "95", "999"), {}), (("0.25", "61", "1"), {}), ((" 3 ", " 10 ", " 9 "), {})])


@pytest.mark.item(C, "5g", "questions about a password", files=[EX["5g"]])
def test_5g_password():
    pairs = [("elevenchars", "elevenchars"), ("twelve chars", "twelve chars"), ("Thirteen char", "thirteen char"),
             ("a much longer one ", "a much longer one"), ("", "")]
    try_all(EX["5g"], [(pair, {}) for pair in pairs])


@pytest.mark.item(C, "5h", "lock, alert or ok", files=[EX["5h"]])
def test_5h_failed_logins():
    try_all(EX["5h"], [((failed, admin), {}) for admin in ("no", "yes", " YES ") for failed in (0, 2, 3, 4, 5, 9, 10, 250)])


@pytest.mark.item(C, "5i", "open ports", files=[EX["5i"]])
def test_5i_ports():
    try_all(EX["5i"], [((line,), {}) for line in ("22 80 8080", "443", "443 80", "23", "8023 2323", " 21  23   443 ")])


@pytest.mark.item(C, "5j", "failed logins per day", files=[EX["5j"]])
def test_5j_days():
    try_all(EX["5j"], [((line,), {}) for line in ("3 0 12 5", "7", "0", "4 5 6", "1 1 2 3 5 8 13 21 34 55 89 1")])


@pytest.mark.item(C, "5k", "a door with a password", files=[EX["5k"]])
def test_5k_door():
    try_all(EX["5k"], [(("tulip",), {}), (("rose", "Tulip", "tulip"), {}), (("a", "b", "c"), {}), (("x", "secret", "lilac"), {"secret": "lilac"}),
                       (("no",), {"limit": 1}), (("1", "2", "3", "4", "tulip"), {"limit": 5}), (("", "tulip"), {})])
