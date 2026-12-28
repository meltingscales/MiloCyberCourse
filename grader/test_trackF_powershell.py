"""trackF-powershell: everyday automation with PowerShell scripts.

Every test copies YOUR script and the REFERENCE script into separate empty folders, gives each the same practice files
(the shipped ones, then random variants from trackf_data.py), runs both, and compares what they print and the files they make.
"""
import csv
import io
import re
import shutil
from pathlib import Path

import pytest

import trackf_data as data
from helpers import check_answers, check_assessment, either, has_fillmein, learner, ps_error, read_text_any, reference, run_ps

C = "trackF-powershell"
P = f"courses/{C}"


def run_both(tmp_path: Path, rel: str, setup, edit=None) -> dict:
    """{"ref": (folder, proc), "mine": (folder, proc)}: the script run in a fresh folder that setup(folder) filled."""
    out = {}
    for who in ("ref", "mine"):
        src = reference(rel) if who == "ref" else learner(rel)
        folder = tmp_path / who
        folder.mkdir()
        script = folder / src.name
        shutil.copy(src, script)
        if edit:
            edit(script)
        setup(folder)
        out[who] = (folder, run_ps(script, folder))
    assert out["ref"][1].stderr.strip() == "", f"the REFERENCE script failed here (not your fault): {ps_error(out['ref'][1].stderr)}"
    return out


def lines(text: str) -> list[str]:
    result = [line.rstrip() for line in text.splitlines()]
    while result and result[-1] == "":
        result.pop()
    return result


def same_lines(got: list[str], expected: list[str], what: str, stderr: str = "") -> None:
    if got == expected:
        return
    error = f" Your script printed an error: {ps_error(stderr)}." if stderr.strip() else ""
    for i, (g, e) in enumerate(zip(got, expected)):
        if g != e:
            raise AssertionError(f"{what}, line {i + 1}: expected {e!r} but got {g!r}.{error}")
    if len(got) < len(expected):
        raise AssertionError(f"{what}: {len(got)} lines, expected {len(expected)}; the first missing one is {expected[len(got)]!r}.{error}")
    raise AssertionError(f"{what}: {len(got)} lines, expected {len(expected)}; the first extra one is {got[len(expected)]!r}.{error}")


def same_output(runs: dict, script: str) -> None:
    mine, ref = runs["mine"][1], runs["ref"][1]
    same_lines(lines(mine.stdout), lines(ref.stdout), f"what {script} printed", mine.stderr)
    # PowerShell carries on after most errors, so the output can be right while something still went wrong
    assert not mine.stderr.strip(), f"{script} printed the right lines, but also an error: {ps_error(mine.stderr)}"


def tree(folder: Path, skip_suffix: str = ".ps1") -> list[str]:
    return sorted(p.relative_to(folder).as_posix() + ("/" if p.is_dir() else "")
                  for p in folder.rglob("*") if p.suffix != skip_suffix)


def same_tree(runs: dict, sub: str = "") -> None:
    got, expected = tree(runs["mine"][0] / sub), tree(runs["ref"][0] / sub)
    missing, extra = sorted(set(expected) - set(got)), sorted(set(got) - set(expected))
    where = f"in {sub}/" if sub else "in the folder"
    assert not missing, f"{where}: {missing[0]} should exist after your script runs" + (f" (found instead: {extra[0]})" if extra else "")
    assert not extra, f"{where}: {extra[0]} shouldn't be there after your script runs"


def text_lines(path: Path, what: str) -> list[str]:
    assert path.is_file(), f"your script didn't make {what}"
    return lines(read_text_any(path))


def csv_rows(path: Path, what: str) -> list[list[str]]:
    rows = list(csv.reader(io.StringIO(read_text_any(path) if path.is_file() else "")))
    assert path.is_file(), f"your script didn't make {what}"
    return [row for row in rows if row and not row[0].startswith("#TYPE")]  # Windows PowerShell 5.1 without -NoTypeInformation


def same_csv(runs: dict, rel: str) -> None:
    got, expected = csv_rows(runs["mine"][0] / rel, rel), csv_rows(runs["ref"][0] / rel, rel)
    assert got[:1] == expected[:1], f"{rel}: the columns should be {', '.join(expected[0])}, in that order (got {', '.join(got[0]) if got else 'nothing'})"
    same_lines([",".join(r) for r in got], [",".join(r) for r in expected], rel)


SEEDS = [0, 1, 2]

# ---------------- F1 ----------------
F1 = f"{P}/F1_first_script/make-project.ps1"


@pytest.mark.item(C, "F1", "your first script: make-project.ps1", files=[F1])
@pytest.mark.parametrize("name", [None, "harbor"])
def test_F1_make_project(tmp_path, name):
    def rename(script: Path):
        if name:  # the same script with a different $ProjectName: proves the variable is really used everywhere
            text = re.sub(r"(?m)^\s*\$ProjectName\s*=.*$", f'$ProjectName = "{name}"', script.read_text(encoding="utf-8-sig"))
            script.write_text(text, encoding="utf-8")
    runs = run_both(tmp_path, F1, lambda folder: None, edit=rename)
    same_output(runs, "make-project.ps1")
    same_tree(runs)
    project = name or "lighthouse"
    same_lines(text_lines(runs["mine"][0] / project / "notes/todo.txt", f"{project}\\notes\\todo.txt"),
               text_lines(runs["ref"][0] / project / "notes/todo.txt", "todo.txt"), "todo.txt")


# ---------------- F2 ----------------
F2 = f"{P}/F2_pipeline/biggest.ps1"


@pytest.mark.item(C, "F2", "objects and the pipeline: biggest.ps1", files=[F2])
@pytest.mark.parametrize("seed", SEEDS)
def test_F2_biggest(tmp_path, seed):
    same_output(run_both(tmp_path, F2, lambda folder: data.f2_files(folder / "files", seed)), "biggest.ps1")


# ---------------- F3 ----------------
F3 = f"{P}/F3_tidy_downloads/tidy.ps1"


@pytest.mark.item(C, "F3", "loops and if: tidy.ps1", files=[F3])
@pytest.mark.parametrize("seed", SEEDS)
def test_F3_tidy(tmp_path, seed):
    runs = run_both(tmp_path, F3, lambda folder: data.f3_downloads(folder / "downloads", seed))
    same_output(runs, "tidy.ps1")
    same_tree(runs, "downloads")


# ---------------- F4 ----------------
F4 = f"{P}/F4_csv_filter/patch-report.ps1"


@pytest.mark.item(C, "F4", "CSV in, CSV out: patch-report.ps1", files=[F4])
@pytest.mark.parametrize("seed", SEEDS)
def test_F4_patch_report(tmp_path, seed):
    setup = lambda folder: (folder / "assets.csv").write_text(data.csv_text(data.f4_assets_rows(seed)), encoding="ascii")  # noqa: E731
    runs = run_both(tmp_path, F4, setup)
    same_output(runs, "patch-report.ps1")
    same_csv(runs, "needs_attention.csv")


# ---------------- F5 ----------------
F5 = f"{P}/F5_report/summary.ps1"


@pytest.mark.item(C, "F5", "a summary spreadsheet: summary.ps1", files=[F5])
@pytest.mark.parametrize("seed", SEEDS)
def test_F5_summary(tmp_path, seed):
    rows = data.f5_tickets_rows(seed)
    runs = run_both(tmp_path, F5, lambda folder: (folder / "tickets.csv").write_text(data.csv_text(rows), encoding="ascii"))
    same_output(runs, "summary.ps1")
    same_csv(runs, "summary.csv")
    html = runs["mine"][0] / "summary.html"
    assert html.is_file(), "your script didn't make summary.html"
    page = read_text_any(html)
    assert "<table" in page.lower(), "summary.html should contain a table (ConvertTo-Html makes one)"
    for team in sorted({r["team"] for r in rows}):
        assert team in page, f"summary.html doesn't mention the team {team}"


# ---------------- F6 ----------------
F6 = f"{P}/F6_logs/failed-logons.ps1"


@pytest.mark.item(C, "F6", "reading a security log: failed-logons.ps1", files=[F6])
@pytest.mark.parametrize("seed", SEEDS)
def test_F6_failed_logons(tmp_path, seed):
    setup = lambda folder: (folder / "security.log").write_text(data.f6_log(seed), encoding="ascii")  # noqa: E731
    same_output(run_both(tmp_path, F6, setup), "failed-logons.ps1")


# ---------------- F7 ----------------
F7 = f"{P}/F7_docx_to_text/docx2txt.ps1"


@pytest.mark.item(C, "F7", "Word to text: docx2txt.ps1", files=[F7])
@pytest.mark.parametrize("seed", SEEDS)
def test_F7_docx2txt(tmp_path, seed):
    setup = lambda folder: (folder / "letter.docx").write_bytes(data.docx_bytes(data.f7_letter(seed)))  # noqa: E731
    runs = run_both(tmp_path, F7, setup)
    same_output(runs, "docx2txt.ps1")
    same_lines(text_lines(runs["mine"][0] / "letter.txt", "letter.txt"), text_lines(runs["ref"][0] / "letter.txt", "letter.txt"), "letter.txt")


# ---------------- F8 ----------------
F8 = f"{P}/F8_convert_all/convert-all.ps1"


@pytest.mark.item(C, "F8", "project: convert a folder of Word files", files=[F8])
@pytest.mark.parametrize("seed", SEEDS)
def test_F8_convert_all(tmp_path, seed):
    runs = run_both(tmp_path, F8, lambda folder: data.f8_inbox(folder / "inbox", seed))
    same_output(runs, "convert-all.ps1")
    same_tree(runs, "converted")
    for md in sorted((runs["ref"][0] / "converted").glob("*.md")):
        same_lines(text_lines(runs["mine"][0] / "converted" / md.name, f"converted\\{md.name}"), text_lines(md, md.name), f"converted\\{md.name}")
    same_csv(runs, "converted/index.csv")


# ---------------- F1 to F8: the quick quiz of each lesson ----------------
LESSONS = ["F1_first_script", "F2_pipeline", "F3_tidy_downloads", "F4_csv_filter", "F5_report", "F6_logs", "F7_docx_to_text", "F8_convert_all"]


@pytest.mark.parametrize("rel", [
    pytest.param(f"{P}/{lesson}/quiz.txt", id=lesson[:2], marks=pytest.mark.item(C, lesson[:2], "quick quiz", files=[f"{P}/{lesson}/quiz.txt"])) for lesson in LESSONS])
def test_F_quiz(note, rel):
    note(f"{check_answers(rel)} answers correct")


# ---------------- F9: the assessment ----------------
F9 = f"{P}/F9_assessment"
PARTS = [("a1_sort_camera", "b1_clean_shared", "F2, F3"), ("a2_overdue", "b2_unused", "F4, F5"), ("a3_vpn", "b3_doors", "F6")]


@pytest.mark.parametrize("a,b,lessons", [
    pytest.param(a, b, lessons, id=a.split("_")[0][1:], marks=pytest.mark.item(C, "F9", "assessment", files=[f"{F9}/{a}.ps1"], retake=[f"{F9}/{b}.ps1"])) for a, b, lessons in PARTS])
def test_F9_script(tmp_path, note, a, b, lessons):
    def grade(rel):
        name = Path(rel).stem
        source, make = data.F9_FILES[name]
        try:
            for seed in SEEDS:
                base = tmp_path / f"{name}{seed}"
                base.mkdir()
                runs = run_both(base, rel, lambda folder: make(folder / source, seed))
                same_output(runs, f"{name}.ps1")
                if name[1] == "1":
                    same_tree(runs, source)
                if name[1] == "2":
                    same_csv(runs, "overdue.csv" if name[0] == "a" else "unused.csv")
        except (AssertionError, pytest.fail.Exception) as err:
            pytest.fail(("" if has_fillmein(rel) else f"Worth rereading: {lessons}. ") + str(err), pytrace=False)
    either(note, grade, f"{F9}/{a}.ps1", f"{F9}/{b}.ps1")


@pytest.mark.item(C, "F9", "assessment", files=[f"{F9}/quiz_a.txt"], retake=[f"{F9}/quiz_b.txt"])
def test_F9_quiz(note):
    either(note, check_assessment, f"{F9}/quiz_a.txt", f"{F9}/quiz_b.txt")
