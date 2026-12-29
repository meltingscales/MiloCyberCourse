"""course4-devEnvironment: question files, small programs to change or repair, and files the learner makes."""
import re
import subprocess
from pathlib import Path

import pytest

from helpers import check_answers, check_assessment, either, has_fillmein, last_line, learner, read_text_any, reference, run_py

C = "course4-devEnvironment"
P = "courses/course4-devEnvironment"
CARD = f"{P}/4a_source_code/card.py"
NOTES = f"{P}/4c_files_in_the_editor/my_notes"
C_ANSWERS = f"{P}/4c_files_in_the_editor/answers.txt"
ORDER = f"{P}/4d_run_a_program/order.py"
D_ANSWERS = f"{P}/4d_run_a_program/answers.txt"
SAVED = f"{P}/4d_run_a_program/out/order.txt"
SHOPPING = f"{P}/4f_setup_check/practice-requirements.txt"
INVOICE = f"{P}/4h_debugger/invoice.py"
A4 = f"{P}/4i_assessment"


# ---------- running a learner's program, and saying what's different ----------
def lines_of(text: str) -> list[str]:
    """The lines that count: without empty ones, and with single spaces. (`print("a: ", 5)` prints two spaces.)"""
    return [" ".join(line.split()) for line in text.splitlines() if line.strip()]


def run(path: Path, name: str) -> list[str]:
    try:
        proc = run_py(path, timeout=20)
    except subprocess.TimeoutExpired:
        raise AssertionError(f"{name} didn't end after 20 seconds. It should end by itself") from None
    if proc.returncode != 0:
        lines = re.findall(r'File "[^"]*' + re.escape(path.name) + r'", line (\d+)', proc.stderr)
        where = f"line {lines[-1]}: " if lines else ""
        raise AssertionError(f"{name} stops with an error. {where}{last_line(proc.stderr)}")
    return lines_of(proc.stdout)


def same_lines(got: list[str], expected: list[str], name: str, what: str = "output") -> None:
    for i, line in enumerate(expected):
        assert i < len(got), f"{name}: line {i + 1} of the {what} is missing. It should be: {line}"
        assert got[i] == line, f"{name}: line {i + 1} of the {what} should be: {line}   but it's: {got[i]}"
    assert len(got) == len(expected), f"{name}: there's a line too many in the {what}: {got[len(expected)]}"


def check_program(rel: str) -> None:
    name = Path(rel).name
    same_lines(run(learner(rel), name), run(reference(rel), name), name)


def with_number(rel: str, folder: Path, name: str, value: int) -> Path:
    """A copy of the program where `name = <number>` has another number."""
    text, found = re.subn(rf"^{name} *= *[\d.]+", f"{name} = {value}", read_text_any(path := learner(rel)), count=1, flags=re.M)
    assert found, f"{path.name}: the line   {name} = ...   with a number is gone. Put it back as it was"
    copy = folder / path.name
    copy.write_text(text, encoding="utf-8")
    return copy


def check_calculation(rel: str, tmp_path: Path, name: str, value: int) -> None:
    """The right total, and also for another number: so typing the right total into the program isn't a repair."""
    check_program(rel)
    (tmp_path / "ref").mkdir(exist_ok=True)
    text = re.sub(rf"^{name} *= *[\d.]+", f"{name} = {value}", read_text_any(reference(rel)), count=1, flags=re.M)
    ref = tmp_path / "ref" / Path(rel).name
    ref.write_text(text, encoding="utf-8")
    got, expected = run(with_number(rel, tmp_path, name, value), Path(rel).name), run(ref, Path(rel).name)
    assert got == expected, (f"{Path(rel).name} prints the right total now, but with {name} = {value} it prints {' / '.join(got)} and not {' / '.join(expected)}. "
                             "Repair the line that calculates wrong, and leave the numbers alone")


def reread(rel, lesson, check):
    try:
        check(rel)
    except (AssertionError, pytest.fail.Exception) as err:
        pytest.fail(("" if has_fillmein(rel) else f"Worth rereading: {lesson}. ") + str(err), pytrace=False)


# ---------- the question files ----------
def param(rel, item):
    return pytest.param(rel, id=item.args[1], marks=item)


@pytest.mark.parametrize("rel", [
    param(f"{P}/4a_source_code/quiz.txt", pytest.mark.item(C, "4a", "source code: quick quiz", files=[f"{P}/4a_source_code/quiz.txt"])),
    param(f"{P}/4b_vs_code/answers.txt", pytest.mark.item(C, "4b", "find your way in VS Code", files=[f"{P}/4b_vs_code/answers.txt"])),
    param(f"{P}/4c_files_in_the_editor/answers.txt", pytest.mark.item(C, "4c", "find it", files=[f"{P}/4c_files_in_the_editor/answers.txt"])),
    param(f"{P}/4d_run_a_program/answers.txt", pytest.mark.item(C, "4d", "run and stop programs", files=[f"{P}/4d_run_a_program/answers.txt"])),
    param(f"{P}/4e_interpreters/answers.txt", pytest.mark.item(C, "4e", "interpreters and extensions", files=[f"{P}/4e_interpreters/answers.txt"])),
    param(f"{P}/4f_setup_check/answers.txt", pytest.mark.item(C, "4f", "is everything set up?", files=[f"{P}/4f_setup_check/answers.txt"])),
    param(f"{P}/4g_error_messages/quiz.txt", pytest.mark.item(C, "4g", "error messages: quick quiz", files=[f"{P}/4g_error_messages/quiz.txt"])),
    param(f"{P}/4h_debugger/answers.txt", pytest.mark.item(C, "4h", "watch the values", files=[f"{P}/4h_debugger/answers.txt"])),
])
def test_4_questions(note, rel):
    note(f"{check_answers(rel)} answers correct")


# ---------- 4a ----------
@pytest.mark.item(C, "4a", "source code: the sign", files=[CARD])
def test_4a_card():
    check_program(CARD)
    assert re.search(r"^\s*#\s*changed by\s+\w", read_text_any(learner(CARD)), re.M | re.I), \
        "card.py prints the right sign. Now add your comment, on a line of its own:   # Changed by   and your name"


# ---------- 4c ----------
@pytest.mark.item(C, "4c", "make and save files", files=[C_ANSWERS])
def test_4c_made_files():
    folder = learner(NOTES)
    names = [p.name for p in folder.iterdir()] if folder.is_dir() else []
    for name in ("monday.txt", "hello.py"):
        close = [n for n in names if n != name and n.lower().startswith(name.split(".")[0])]
        elsewhere = [p for p in folder.parent.rglob(name) if p.parent != folder]
        assert name in names, f"4c: the file {name} isn't in the folder my_notes yet" + (
            f". There's a file {close[0]}: rename it to {name}" if close else
            f". I found it in {elsewhere[0].parent.relative_to(folder.parent.parent).as_posix()}: drag it into my_notes" if elsewhere else "")
        assert read_text_any(folder / name).strip(), f"4c: {name} is empty on the disk. Did you save it? (Ctrl+S)"
    same_lines(lines_of(read_text_any(folder / "monday.txt")), lines_of(read_text_any(reference(f"{NOTES}/monday.txt"))), "monday.txt", "file")
    check_program(f"{NOTES}/hello.py")


# ---------- 4d ----------
@pytest.mark.item(C, "4d", "change it, run it, keep the output", files=[D_ANSWERS])
def test_4d_order():
    if "boxes = 30" in read_text_any(learner(ORDER)):
        raise AssertionError("order.py still says   boxes = 30   . Change it to 45, and save")
    check_program(ORDER)
    saved = learner(SAVED)
    others = [p for p in (learner(f"{P}/4d_run_a_program/order.txt"), learner("out/order.txt"), learner("order.txt")) if p.exists()]
    assert saved.is_file(), "the file out\\order.txt isn't there yet. From this lesson's folder:   py order.py > out\\order.txt" + (
        f"   (I found one in {others[0].parent.name}: that's another folder)" if others else "")
    got = lines_of(read_text_any(saved))
    assert got, "out\\order.txt is empty: the program stopped with an error, so nothing was printed. Run it from this lesson's folder"
    assert got != ["Customer: Harbor Bikes", "Boxes: 30", "Total: 360"], "out\\order.txt still has the output for 30 boxes. Run the program once more, with > out\\order.txt"
    same_lines(got, run(reference(ORDER), "order.py"), "out\\order.txt", "file")


# ---------- 4f ----------
@pytest.mark.item(C, "4f", "repair the shopping list", files=[SHOPPING])
def test_4f_requirements():
    wanted = {line.replace(" ", "").lower() for line in read_text_any(reference(SHOPPING)).splitlines() if line.strip() and not line.startswith("#")}
    mine = {line.replace(" ", "").lower() for line in read_text_any(learner(SHOPPING)).splitlines() if line.strip() and not line.strip().startswith("#")}
    for line in sorted(mine - wanted):
        raise AssertionError(f"practice-requirements.txt: pip can't use the line   {line}   . Compare it with pip-messages.txt and with requirements.txt in the main course folder")
    assert mine == wanted, f"practice-requirements.txt: {', '.join(sorted(wanted - mine))} is missing. Repair the line, don't delete it"


# ---------- 4g ----------
@pytest.mark.parametrize("rel", [
    pytest.param(f"{P}/4g_error_messages/{name}.py", id=name, marks=pytest.mark.item(C, "4g", f"repair {name}", files=[f"{P}/4g_error_messages/{name}.py"]))
    for name in ("r1_welcome", "r2_printer", "r3_chairs", "r4_room", "r5_soup", "r6_tables", "r7_shift")])
def test_4g_repair(rel):
    check_program(rel)


# ---------- 4h ----------
@pytest.mark.item(C, "4h", "find the wrong line", files=[INVOICE])
def test_4h_invoice(tmp_path):
    check_calculation(INVOICE, tmp_path, "rate", 60)


# ---------- 4i: the assessment ----------
@pytest.mark.item(C, "4i", "assessment: three mistakes", files=[f"{A4}/a1_fix_desk.py"], retake=[f"{A4}/b1_fix_stock.py"])
def test_4i_repair(note):
    either(note, lambda rel: reread(rel, "4g", check_program), f"{A4}/a1_fix_desk.py", f"{A4}/b1_fix_stock.py")


@pytest.mark.item(C, "4i", "assessment: the wrong total", files=[f"{A4}/a2_fix_trip.py"], retake=[f"{A4}/b2_fix_party.py"])
def test_4i_debug(note, tmp_path):
    def grade(rel):
        name, value = ("room", 95) if "a2_" in rel else ("guests", 40)
        folder = tmp_path / Path(rel).stem
        folder.mkdir()
        check_calculation(rel, folder, name, value)
    either(note, lambda rel: reread(rel, "4h", grade), f"{A4}/a2_fix_trip.py", f"{A4}/b2_fix_party.py")


@pytest.mark.item(C, "4i", "assessment: questions", files=[f"{A4}/quiz_a.txt"], retake=[f"{A4}/quiz_b.txt"])
def test_4i_quiz(note):
    either(note, check_assessment, f"{A4}/quiz_a.txt", f"{A4}/quiz_b.txt")
