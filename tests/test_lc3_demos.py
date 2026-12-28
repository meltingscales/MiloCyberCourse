"""trackA's lessons promise what each demo.asm does: run them and check. Also a few LC-3 facts that the pages and quizzes state."""
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "grader"))
from lc3 import assemble, run_source, signed  # noqa: E402

TRACK = ROOT / "courses/trackA-architecture"


@pytest.mark.parametrize("folder,regs,result,value", [
    ("2g_add", {4: 2}, 3, 14),
    ("2h_subtract", {5: 5}, 6, -6),
    ("2i_multiply", {2: 5}, 0, 32),
    ("2i_multiply", {2: 0}, 0, 2),      # wrong on purpose: the page explains why
    ("2k_max", {1: 9, 2: 4}, 0, 1),
    ("2k_max", {1: 4, 2: 9}, 0, 0),
    ("2k_max", {1: 4, 2: 4}, 0, 0),
])
def test_demo_registers(folder, regs, result, value):
    machine = run_source((TRACK / folder / "demo.asm").read_text(encoding="utf-8"), regs=regs)
    assert signed(machine.reg[result]) == value


@pytest.mark.parametrize("folder,typed,printed", [("2j_hello", "", "M"), ("2l_shout", "!", "!!!"), ("2l_shout", "x", "x")])
def test_demo_output(folder, typed, printed):
    assert run_source((TRACK / folder / "demo.asm").read_text(encoding="utf-8"), stdin=typed).out == printed


@pytest.mark.parametrize("line,code", [("ADD R4, R1, #7", 0x1867), ("ADD R3, R3, #-1", 0x16FF), ("ADD R3, R4, #5", 0x1725), ("ADD R3, R3, R3", 0x16C3), ("HALT", 0xF025)])
def test_machine_code_on_the_pages(line, code):
    assert run_source(f".ORIG x3000\n{line}\nHALT\n.END\n").mem[0x3000] == code


def test_a_number_that_does_not_fit_is_refused():
    with pytest.raises(Exception, match="(?i)-16|fit|range"):
        assemble(".ORIG x3000\nADD R1, R1, #100\nHALT\n.END\n")
