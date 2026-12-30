"""trackB's lessons promise what each demo.c does: compile them, run them and check. Linux only, like the track."""
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "grader"))
from helpers import compile_c, run_bin  # noqa: E402

TRACK = ROOT / "courses/trackB-C"
ASAN = ("-fsanitize=address", "-Werror")
UNSAFE = ("-O0", "-fno-stack-protector", "-U_FORTIFY_SOURCE")
pytestmark = pytest.mark.skipif(sys.platform != "linux", reason="trackB runs on Linux (WSL)")


@pytest.mark.parametrize("folder,args,typed,flags,shown", [
    ("1a_from_python", [], "", ASAN, ["1 is odd", "4 is even", "total: 10", "100 can be halved 6 times"]),
    ("1b_addresses", [], "", ASAN, ["door is 7", "door is 8", "*(codes + 1) is 20"]),
    ("3a_hello", [], "", ASAN, ["[443] [   443] [000443]", "drive C has the number 67", "port 443 is 1bb in hex"]),
    ("3b_alloc", [], "", ASAN, ["0 1 4 9 16"]),
    ("3d_speed", [], "", ASAN, ["aefillrw", "wrllifea"]),
    ("3e_dangerous", [], "12A\n", UNSAFE, ["class: 2"]),
    ("3e_dangerous", [], "12345678F\n", UNSAFE, ["class: F"]),
    ("3f_structs", [], "", ASAN, ["first: 160 bytes, copy: 60 bytes", "a packet needs 16 bytes", "kind: broadca"]),
    ("3h_hex_and_bytes", [], "", ASAN, ["decimal  hex   two digits", "the four bytes of 1000 (0x3e8): e8 03 00 00"]),
    ("3i_the_stack", [], "", ASAN, ["main: starting, depth = 1", "helper: my frame is on top now, depth = 3", "main: all done, depth = 1"]),
    ("3j_protections", ["Milo"], "", ("-O0", "-fstack-protector-all", "-Werror"), ["Hello, Milo!", "still running"]),
])
def test_demo(tmp_path, folder, args, typed, flags, shown):
    proc = run_bin(compile_c(TRACK / folder / "demo.c", tmp_path, "demo", flags), stdin=typed, args=args)
    assert proc.returncode == 0, proc.stderr
    lines = [line.strip() for line in proc.stdout.decode().splitlines()]
    assert [s for s in shown if s not in lines and s != lines[-1]] == []


def test_the_forgotten_free_is_found(tmp_path):
    proc = run_bin(compile_c(TRACK / "3b_alloc/demo.c", tmp_path, "demo", ASAN), args=["leak"])
    assert b"Direct leak of 20 byte(s)" in proc.stderr and b"demo.c:9" in proc.stderr


def test_the_addresses_are_four_apart(tmp_path):
    text = run_bin(compile_c(TRACK / "1b_addresses/demo.c", tmp_path, "demo")).stdout.decode()
    places = [int(line.split()[-1], 16) for line in text.splitlines() if line.startswith("codes[")]
    assert [b - a for a, b in zip(places, places[1:])] == [4, 4]


@pytest.mark.parametrize("name", ["a2_fix_labels", "b2_fix_initials"])
def test_the_programs_to_repair_look_fine_without_the_tool(tmp_path, name):
    """The bugs are for the learner to find: the example at the top of the file works, and AddressSanitizer complains."""
    source = TRACK / f"3g_assessment/{name}.c"
    if "FILLMEIN" not in source.read_text(encoding="utf-8"):
        pytest.skip("already repaired")
    assert run_bin(compile_c(source, tmp_path, "plain"), args=["ada", "king"]).returncode == 0
    assert run_bin(compile_c(source, tmp_path, "asan", ASAN[:1]), args=["ada", "king"]).returncode != 0


def test_compiled_programs_do_not_show_up_in_git():
    ignored = subprocess.run(["git", "check-ignore", "courses/trackB-C/3a_hello/hello", "courses/trackB-C/3a_hello/hello.c", "courses/trackB-C/3e_dangerous/secret.txt"],
                             cwd=ROOT, capture_output=True, text=True).stdout.split()
    assert ignored == ["courses/trackB-C/3a_hello/hello", "courses/trackB-C/3e_dangerous/secret.txt"]
