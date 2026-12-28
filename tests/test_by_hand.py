"""trackE's workbench calculates correctly, and the lessons say the same as the workbench."""
import importlib.util
import random
import re
import subprocess
import sys
from pathlib import Path

import pytest

FOLDER = Path(__file__).resolve().parent.parent / "courses/trackE-crypto"
spec = importlib.util.spec_from_file_location("by_hand", FOLDER / "by_hand.py")
lab = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lab)


def run(*args, code=0, stdin=""):
    result = subprocess.run([sys.executable, FOLDER / "by_hand.py", *args], input=stdin, cwd=FOLDER, capture_output=True, text=True, encoding="utf-8")
    assert result.returncode == code and not result.stderr, result.stdout + result.stderr
    return result.stdout


def page(lesson: str) -> str:
    return next(FOLDER.glob(f"{lesson}_*/README.md")).read_text(encoding="utf-8")


def test_powers_match_python():
    for base, exponent, clock in ((3, 5, 7), (31, 7, 33), (2, 20, 29), (7, 1, 5)):
        assert lab.power_steps(base, exponent, clock)[-1][2] == pow(base, exponent, clock)


def test_simplified_des_known_example():
    """The example that textbooks and courses use for simplified DES."""
    assert lab.round_keys("1010000010")["k1"] == "10100100" and lab.round_keys("1010000010")["k2"] == "01000011"
    assert lab.sdes("10010111", "1010000010") == "00111000"


def test_simplified_des_goes_back():
    for key in ("0000000000", "1010001000", "1111111111", "0110100101"):
        blocks = [f"{n:08b}" for n in range(256)]
        encrypted = [lab.sdes(block, key) for block in blocks]
        assert len(set(encrypted)) == 256
        assert [lab.sdes(block, key, decrypt=True) for block in encrypted] == blocks


def test_rsa_goes_back():
    for p, q, e in ((3, 11, 3), (5, 11, 3), (7, 11, 7), (3, 17, 3), (3, 23, 3)):
        n, (d, _) = p * q, lab.private_key(e, (p - 1) * (q - 1))
        assert all(pow(pow(m, e, n), d, n) == m for m in range(n))


@pytest.mark.parametrize("topic", sorted(lab.PRACTICE))
def test_practice(topic):
    for seed in range(50):
        question, answer = lab.PRACTICE[topic](random.Random(seed))
        assert question and answer
    assert "Not quite" in run("practice", topic, stdin="nonsense\n")
    assert "The answer was" in run("practice", topic)  # no input at all


def test_practice_accepts_the_right_answer(monkeypatch, capsys):
    monkeypatch.setitem(lab.PRACTICE, "xor", lambda rng: ("1100 XOR 1010?", "0110"))
    monkeypatch.setattr("builtins.input", lambda prompt: " 01 10 ")
    lab.show_practice("xor")
    assert "Right!" in capsys.readouterr().out


def test_commands_in_the_lessons_work():
    """Every `py by_hand.py ...` line in the lessons runs without an error."""
    commands = {line for file in FOLDER.glob("**/README.md") for line in re.findall(r"^py by_hand\.py *(.*)$", file.read_text(encoding="utf-8"), re.M)}
    assert len(commands) > 25
    for line in commands:
        args = [a.strip('"').replace("\\", "/") for a in re.findall(r'"[^"]*"|[^\s"]+', line.split("#")[0])]
        run(*args)


def test_the_pages_show_the_workbench_numbers():
    steps = lab.sdes_steps("10011100", "1010001000")
    assert steps["out"] in page("E8") and all(steps[r][s] in page("E8") for r in ("round1", "round2") for s in ("ep", "mixed", "p4", "new"))
    assert f"K1 = {steps['keys']['k1']}" in page("E8") and steps["keys"]["k2"] in page("E7")
    chart = (FOLDER / "E10_blocks_and_patterns/picture.svg").read_text(encoding="utf-8")
    for version in (lab.each_block_alone(lab.picture_blocks()), lab.chained(lab.picture_blocks())):
        assert f"{len({b for row in version for b in row})} different blocks" in chart


@pytest.mark.parametrize("args, words", [
    (["clock", "17", "x"], "whole number"), (["clock", "17", "0"], "at least 2 hours"), (["power", "2", "0", "7"], "1 to 200"),
    (["xor", "110", "10"], "needs 3"), (["xor", "12", "10"], "only 0 and 1"), (["rsa", "4", "11", "3"], "isn't a prime"),
    (["rsa", "11", "11", "3"], "two different"), (["rsa", "5", "11", "2"], "Pick another e"), (["factor", "1"], "from 4"),
    (["sdes", "scramble", "10010111", "1010000010"], "encrypt or decrypt"), (["sdes", "encrypt", "1001", "1010000010"], "needs 8"),
    (["count", "nothing.txt"], "right folder"), (["practice", "math"], "Choose one"), (["shift", "two", "words", "3"], "needs 2 value(s)"),
])
def test_wrong_input_is_explained(args, words):
    assert words in run(*args, code=1)
