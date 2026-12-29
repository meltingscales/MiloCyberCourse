"""course10: the demos do what the pages say, wrong work is caught with a message that helps, and the grader copes with a course number of two digits."""
import csv
import hashlib
import importlib.util
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "grader"))
import helpers  # noqa: E402

P = "courses/course10-capstone"
COURSE = ROOT / P
needs_solutions = pytest.mark.skipif(helpers.SOLUTIONS is None, reason="needs the solutions repo")


def grader():
    spec = importlib.util.spec_from_file_location("course10_tests", ROOT / "grader/test_course10_capstone.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def conftest():
    spec = importlib.util.spec_from_file_location("milo_conftest", ROOT / "grader/conftest.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


# ---------------------------------------------------------------- the pages
@pytest.mark.parametrize("script", ["10b_evidence/demo_check.py", "10c_what_happened/demo.py", "10d_risks_and_fixes/demo_retest.py"])
def test_a_demo_prints_what_the_page_shows(script):
    page = (COURSE / script).parent.joinpath("README.md").read_text(encoding="utf-8")
    shown = re.search(r"You should see:\*\*\n\n```text\n(.*?)```", page, re.S).group(1)
    proc = subprocess.run([sys.executable, COURSE / script], capture_output=True, text=True, encoding="utf-8", timeout=60)
    assert proc.returncode == 0, proc.stderr
    assert [line.rstrip() for line in proc.stdout.strip().splitlines()] == [line.rstrip() for line in shown.strip().splitlines()]


def test_the_papers_dont_give_answers_away():
    """The pages may not name what only the evidence shows."""
    for page in COURSE.rglob("README.md"):
        text = page.read_text(encoding="utf-8")
        for secret in ("192.0.2.214", "203.0.113.181", "1912", "1,912", "old-invoices.zip", "orders-2025.zip", "Kennel-Winter-42", "kstone"):
            assert secret not in text, f"{page}: {secret}"


@pytest.mark.parametrize("case", ["a", "b"])
def test_the_manifest_fits_on_every_computer(case):
    """One file changed, one missing, one extra, and the second copy fits. (Fails if Git changes line endings.)"""
    folder = COURSE / f"case-{case}/evidence"
    with open(folder / "manifest.csv", encoding="utf-8", newline="") as file:
        listed = {row["file"]: row["sha256"] for row in csv.DictReader(file)}
    there = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in folder.iterdir() if p.name != "manifest.csv"}
    assert len(listed.keys() - there.keys()) == len(there.keys() - listed.keys()) == 1
    assert [f for f in listed.keys() & there.keys() if listed[f] != there[f]] == ["accounts.csv"]
    assert hashlib.sha256((COURSE / f"case-{case}/evidence-again/accounts.csv").read_bytes()).hexdigest() == listed["accounts.csv"]


# ---------------------------------------------------------------- numbers with two digits
def test_course1_isnt_course10():
    def collected(item):
        proc = subprocess.run([sys.executable, "-m", "pytest", "--collect-only", "-q", "-p", "no:xdist", f"--item={item}"], cwd=ROOT, capture_output=True, text=True, encoding="utf-8",
                              env={**os.environ, "PYTHONIOENCODING": "utf-8"}, timeout=120)
        return set(re.findall(r"(test_\w+)\.py", proc.stdout))
    assert collected("course1") == {"test_course1_terminal"}
    assert collected("course10") == collected("10a") == {"test_course10_capstone"}
    assert "test_course10_capstone" not in collected("0a")


def test_course10_comes_after_course9():
    key = conftest()._numbered
    assert sorted(["course10-capstone", "course2-networks", "course1-terminal", "trackA-x", "course9-y"], key=key) == ["course1-terminal", "course2-networks", "course9-y", "course10-capstone", "trackA-x"]
    assert sorted(["E10", "E2", "E1"], key=key) == ["E1", "E2", "E10"] and sorted(["10b", "10a"], key=key) == ["10a", "10b"]


# ---------------------------------------------------------------- wrong work. Each: which test, which file, what to replace (regex), and what the message has to say.
WRONG = [
    ("10b_evidence", "evidence_a.csv", r"accounts.csv,changed", "accounts.csv,ok", "Are the two hashes the same"),
    ("10b_evidence", "evidence_a.csv", r"firewall.log,missing", "firewall.log,gone", "write ok, changed, missing or extra"),
    ("10b_evidence", "evidence_a.csv", r"firewall.log,missing\n", "", "Missing: firewall.log"),
    ("10b_evidence", "evidence_b.csv", r"extra", "ok", "Is it in manifest.csv"),
    ("10c_timeline", "timeline_a.csv", r"2026-03-03 23:02:38", "2026-03-04 00:09:38", "67 minutes late"),
    ("10c_timeline", "timeline_a.csv", r"2026-03-03 23:11:45", "2026-03-04 00:11:45", "isn't in UTC yet"),
    ("10c_timeline", "timeline_a.csv", r"2026-03-03 23:02:38", "2026-03-04 00:02:38", "isn't in UTC yet"),
    ("10c_timeline", "timeline_a.csv", r"2026-03-03 23:20:03", "2026-03-03 23:21:03", "FIRST or LAST line"),
    ("10c_timeline", "timeline_a.csv", r"2026-03-03 23:20:03", "3.3.2026 23:20", "A spreadsheet changes times"),
    ("10c_timeline", "timeline_a.csv", r"REC01,kstone,export", "REMOTE01,kstone,export", "which system wrote"),
    ("10c_timeline", "timeline_a.csv", r"(.*first_visit\n)(.*remote_login\n)", r"\2\1", "in the order of time"),
    ("10d_risks", "risks_a.csv", r"R2,5,5,25,2", "R2,3,5,15,3", "R2: the likelihood"),
    ("10d_risks", "risks_a.csv", r"R6,4,5,20,3", "R6,5,5,25,3", "R6: the likelihood"),
    ("10d_risks", "risks_a.csv", r"R3,4,4,16", "R3,4,4,8", "score isn't 4 x 4"),
    ("10d_risks", "risks_a.csv", r"R1,5,5,25,1,([\s\S]*)R2,5,5,25,2", r"R1,5,5,25,2,\1R2,5,5,25,1", "not on place 2"),
    ("10d_risks", "risks_a.csv", r'"The account of([^"]*)"', r"The account of\1", "too many commas"),
    ("10e_report", "report_a.md", r"1912", "nearly 2000", "people were in the list"),
    ("10e_report", "report_a.md", r"55 invoices", "60 invoices", "different pages"),
    ("10e_report", "report_a.md", r"old account of a vet", "SSH account of a vet", "words that the owner doesn't know: SSH"),
    ("10e_report", "report_a.md", r" \(owner: Leo, by: 2026-04-17\)", "", "Missing at: Write down who"),
    ("10e_report", "report_a.md", r"by: 2026-04-17", "by: soon", "needs a person and a day"),
    ("10e_report", "report_a.md", r"## What we don't know", "## Open questions", "exactly these headings"),
    ("10e_report", "report_a.md", r"\*Juniper.*\n", "", "company is made up"),
    ("10e_report", "report_a.md", r"(## What this means for you\n\n)", r"\1" + "word " * 200, "at most 450"),
    ("10e_report", "report_a.md", r"(## In short\n\n)", r"\1" + "word " * 50, "some people read only this"),
    ("10e_report", "report_a.md", r"(## In short\n\n)", r"\1The password is Kennel-Winter-42. ", "never the password itself"),
    ("10e_appendix", "appendix_a.md", r"kstone", "the account", "account that was used"),
    ("10e_appendix", "appendix_a.md", r"2026-03-03 23", "2026-03-04 00", "with the right time in UTC"),
    ("10e_appendix", "appendix_a.md", r"\| records-app.csv \|", "| |", "needs three things"),
    ("10e_appendix", "appendix_a.md", r"\bT(\d)", r"check \1", "at least three of the checks"),
    ("10e_appendix", "appendix_a.md", r"(## Scope and method\n\n)", r"\1See http://juniper.example/invoice?no=1 ", "somebody could click"),
]
FOLDER = {"10b_evidence": "10b_evidence", "10c_timeline": "10c_what_happened", "10d_risks": "10d_risks_and_fixes", "10e_report": "10e_report_and_talk", "10e_appendix": "10e_report_and_talk"}


@pytest.fixture
def finished(tmp_path, monkeypatch):
    """A learner's folder with everything right. Change something, and grade again."""
    shutil.copytree(helpers.SOLUTIONS / P, tmp_path / P)
    monkeypatch.setattr(helpers, "ROOT", tmp_path)
    monkeypatch.setattr(helpers, "STRICT", False)
    return tmp_path / P


def grade(test: str) -> str:
    try:
        getattr(grader(), f"test_{test}")(lambda text: None)
        return ""
    except (AssertionError, pytest.fail.Exception) as error:
        return str(error)


@needs_solutions
@pytest.mark.parametrize("test,file,old,new,message", WRONG)
def test_wrong_work_is_caught(finished, test, file, old, new, message):
    path = finished / FOLDER[test] / file
    text = path.read_text(encoding="utf-8")
    wrong = re.sub(old, new, text)
    assert wrong != text, "this mistake changes nothing"
    path.write_text(wrong, encoding="utf-8", newline="\n")
    if file[:-4].endswith("_a") or file.endswith("_a.md"):       # with an unfinished B, A counts
        shutil.copy(COURSE / FOLDER[test] / file.replace("_a.", "_b."), path.parent)
    else:
        shutil.copy(COURSE / FOLDER[test] / file.replace("_b.", "_a."), path.parent)
    assert message in grade(test)


@needs_solutions
@pytest.mark.parametrize("test,file", [("10b_evidence", "evidence_a.csv"), ("10c_timeline", "timeline_a.csv"), ("10d_risks", "risks_a.csv"), ("10e_report", "report_a.md"), ("10e_appendix", "appendix_a.md")])
def test_a_retake_with_b_counts(finished, test, file):
    shutil.copy(COURSE / FOLDER[test] / file, finished / FOLDER[test])     # A is empty again
    assert grade(test) == ""


@needs_solutions
def test_right_work_in_another_form(finished):
    """What a spreadsheet or another person's way of writing does, without being wrong."""
    path = finished / "10d_risks_and_fixes/risks_a.csv"
    path.write_text("\ufeff" + re.sub(r",(?=\d|\"|Page|likelihood|impact|score|place|finding)", ";", path.read_text(encoding="utf-8")), encoding="utf-8", newline="\r\n")
    assert grade("10d_risks") == ""
    path = finished / "10c_what_happened/timeline_a.csv"
    path.write_text(re.sub(r"(\d) (\d\d:\d\d:\d\d)", r"\1T\2Z", path.read_text(encoding="utf-8")), encoding="utf-8")
    assert grade("10c_timeline") == ""
    path = finished / "10e_report_and_talk/report_a.md"
    path.write_text(path.read_text(encoding="utf-8").replace("1912", "1,912").replace("don't know", "don\u2019t know").replace("- ", "* "), encoding="utf-8")
    assert grade("10e_report") == ""


@needs_solutions
def test_evidence_that_was_saved_again_is_noticed(finished):
    log = finished / "case-a/evidence/records-app.csv"
    log.write_bytes(log.read_bytes().replace(b",", b";"))
    for test in ("10b_evidence", "10b_questions", "10c_questions", "10c_timeline"):
        for b in (finished / FOLDER.get(test, "10b_evidence" if "10b" in test else "10c_what_happened")).glob("*_b.*"):
            shutil.copy(COURSE / b.parent.name / b.name, b)
        assert "Discard changes" in grade(test)
