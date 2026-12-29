"""course4's pages promise what the programs print, what the searches find and what the setup check says: try it all."""
import re
import subprocess
import sys
from pathlib import Path

import pytest

from more_examples import without_more_examples

ROOT = Path(__file__).resolve().parents[1]
COURSE = ROOT / "courses/course4-devEnvironment"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def run(path: Path, cwd: Path | None = None) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(path)], cwd=cwd or path.parent, capture_output=True, text=True, encoding="utf-8", timeout=30)


def blocks(folder: str, lang: str = "") -> list[str]:
    """The code blocks of a lesson page that have this language (none: output)."""
    return [text for found, text in re.findall(r"^```(\w*)\n(.*?)^```", without_more_examples(read(COURSE / folder / "README.md")), re.M | re.S) if found == lang]


@pytest.mark.parametrize("folder", ["4a_source_code", "4g_error_messages", "4h_debugger"])
def test_the_page_shows_the_demo_as_it_is(folder):
    assert read(COURSE / folder / "demo.py") in blocks(folder, "python")


def test_4a_demo_prints_what_the_page_says():
    assert run(COURSE / "4a_source_code/demo.py").stdout in blocks("4a_source_code")


def test_4d_demo_can_be_stopped_and_the_page_names_the_right_line():
    lines = read(COURSE / "4d_run_a_program/demo.py").splitlines()
    page = next(b for b in blocks("4d_run_a_program") if "KeyboardInterrupt" in b)
    number = int(re.search(r"line (\d+)", page).group(1))
    assert lines[number - 1] == "time.sleep(60)" and "time.sleep(60)" in page
    assert page.splitlines()[0] in lines[number - 2]


def test_4d_order_works_in_its_folder_only():
    program = COURSE / "4d_run_a_program/order.py"
    assert run(program).returncode == 0
    elsewhere = run(program, cwd=ROOT)
    assert elsewhere.stderr.strip().splitlines()[-1].startswith("FileNotFoundError") and elsewhere.stdout == ""


def test_4d_slow_backup_hangs_after_the_line_the_quiz_asks_for():
    """time.sleep is replaced: the long one raises what Ctrl+C raises."""
    code = ("import time, runpy, sys\n"
            "def sleep(s):\n    if s > 100: raise KeyboardInterrupt\n"
            "time.sleep = sleep\nrunpy.run_path(sys.argv[1])\n")
    proc = subprocess.run([sys.executable, "-c", code, str(COURSE / "4d_run_a_program/slow_backup.py")], capture_output=True, text=True, timeout=30)
    assert proc.stdout.splitlines()[-1] == "Waiting for a reply from the backup server..."
    assert proc.stderr.strip().splitlines()[-1] == "KeyboardInterrupt"


def test_4e_programs():
    shown = next(b for b in blocks("4e_interpreters") if "I'm Python" in b).splitlines()
    real = run(COURSE / "4e_interpreters/demo.py").stdout.splitlines()
    assert [line.rsplit(" ", 1)[0] for line in shown] == ["I'm Python", "My program file is"]
    assert real[0].startswith("I'm Python ") and real[1].startswith("My program file is ") and len(real) == 2
    if sys.version_info >= (3, 12):
        assert "code word" in run(COURSE / "4e_interpreters/version_check.py").stdout


def test_4c_the_searches_find_what_the_page_says():
    office = COURSE / "4c_files_in_the_editor/office"
    texts = [read(p).lower() for p in office.rglob("*.txt")]
    folders = [p for p in office.rglob("*") if p.is_dir()]
    page = read(COURSE / "4c_files_in_the_editor/README.md")
    assert f"{len(texts)} files in {len(folders)} folders" in page
    assert f"{sum(t.count('coffee') for t in texts)} results in {sum('coffee' in t for t in texts)} files" in page


def test_4f_the_saved_checks_look_like_the_real_one():
    """The three colleagues' output has the names, purposes and marks of scripts/check_setup.py, in the same order."""
    source = read(ROOT / "scripts/check_setup.py")
    for name in ("ana", "ben", "cleo"):
        text = read(COURSE / f"4f_setup_check/setup-{name}.txt")
        entries = re.findall(r"^\[(.{6})\] (.+?): .+\n         what it's for: (.+)$", text, re.M)
        assert len(entries) == 7
        places = [source.index(f'check("{title}", "{purpose}"') for _, title, purpose in entries]
        assert places == sorted(places)
        fixes = sum(mark == " FIX  " for mark, *_ in entries)
        assert f"{fixes} thing(s) to fix above. Fix them in order, top first, then run this check again." in text


def test_4f_the_shopping_list_is_the_real_one():
    assert read(ROOT / "requirements.txt") in blocks("4f_setup_check")


def test_4g_demo_stops_as_the_page_says():
    proc = run(COURSE / "4g_error_messages/demo.py")
    shown = next(b for b in blocks("4g_error_messages") if "Traceback" in b)
    real = (proc.stdout + proc.stderr).splitlines()
    hidden = re.compile(r'File "[^"]*"')
    assert [hidden.sub("File", line) for line in shown.splitlines()] == [hidden.sub("File", line) for line in real]


@pytest.mark.parametrize("name,kind", [
    ("4g_error_messages/r1_welcome", "SyntaxError: unterminated string literal"), ("4g_error_messages/r2_printer", "NameError: name 'pritner'"),
    ("4g_error_messages/r3_chairs", "TypeError: can only concatenate str"), ("4g_error_messages/r4_room", "IndentationError: unexpected indent"),
    ("4g_error_messages/r5_soup", "FileNotFoundError:"), ("4g_error_messages/r6_tables", "ModuleNotFoundError: No module named 'maths'"),
    ("4g_error_messages/r7_shift", "SyntaxError: '(' was never closed"), ("4i_assessment/a1_fix_desk", "SyntaxError"), ("4i_assessment/b1_fix_stock", "SyntaxError"),
])
def test_the_broken_programs_are_broken_as_planned(name, kind):
    path = COURSE / f"{name}.py"
    if "FILLMEIN" not in read(path):
        pytest.skip("already repaired")
    proc = run(path)
    assert proc.returncode == 1 and proc.stderr.strip().splitlines()[-1].startswith(kind)


def values_before(path: Path) -> dict[int, dict]:
    """What the debugger shows when it's paused on each line."""
    seen, code = {}, compile(read(path), str(path), "exec")

    def trace(frame, event, arg):
        if frame.f_code is code and event == "line":
            seen[frame.f_lineno] = {k: v for k, v in frame.f_globals.items() if not k.startswith("__") and k != "print"}
        return trace

    sys.settrace(trace)
    try:
        exec(code, {"print": lambda *_: None})
    finally:
        sys.settrace(None)
    return seen


def test_4h_the_demo_has_the_values_of_the_picture_and_the_steps():
    stops = values_before(COURSE / "4h_debugger/demo.py")
    assert stops[5] == {"price": 20, "amount": 3, "total": 60}
    assert stops[6] == {"price": 20, "amount": 3, "total": 60, "shipping": 5}
    assert stops[7]["total"] == 65
    picture = read(COURSE / "4h_debugger/paused.svg")
    assert all(f">{name} = {value}<" in picture for name, value in stops[5].items())


def test_4b_the_go_to_line_step_and_the_pages_programs_are_plain_ascii():
    assert len(read(COURSE / "4b_vs_code/windows.txt").splitlines()) >= 12
    for path in COURSE.rglob("*.py"):
        assert read(path).isascii(), path
