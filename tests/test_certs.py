"""Tests of the exam markers: the checks in cert_report.problems, and the report. Run: python3 -m pytest tests"""
import copy
import subprocess
import sys
import tomllib
from datetime import date
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import cert_report  # noqa: E402
import recall  # noqa: E402

CERTS = tomllib.loads("""
[[exam]]
id = "net"
name = "Exam"
code = "X1"
url = "https://example.com/"
outline = "https://example.com/outline"
outline_version = "1"
checked = 2026-12-28
verified = true
domains = [{ id = "1", weight = 60, label = "One" }, { id = "2", weight = 40, label = "Two" }]
objectives = [
  { id = "1.1", study = "course", label = "Addresses" },
  { id = "1.2", study = "course", label = "Radio" },
  { id = "2.1", study = "outside", label = "Cables", why = "no hardware" },
]
""")
COURSES = tomllib.loads("""
[[course]]
id = "course0"
status = "ready"
  [[course.item]]
  id = "0a"
  title = "First"
  certs = ["net 1.1 IP", "net 2.1 I"]
  [[course.item]]
  id = "0b"
  title = "Assessment"
  recalls = ["0a"]
  certs = ["net 1.1 RA"]
[[course]]
id = "course9"
status = "planned"
  [[course.item]]
  id = "9a"
  title = "Later"
  certs = ["net 1.2 IP"]
  [[course.item]]
  id = "9b"
  title = "Even later"
""")["course"]


@pytest.fixture
def certs():
    return copy.deepcopy(CERTS)


@pytest.fixture
def courses():
    return copy.deepcopy(COURSES)


def errors(certs, courses):
    return cert_report.problems(certs, courses, pending={"course9"})[0]


def rows(certs, courses):
    return {row["id"]: row for exam in cert_report.coverage(certs, courses) for row in exam["rows"]}


# ---------------------------------------------------------------- the checks
def test_good_markers_pass(certs, courses):
    assert cert_report.problems(certs, courses, pending={"course9"}) == ([], [])


@pytest.mark.parametrize("marker, message", [
    ("web 1.1 I", "unknown exam 'web'"),
    ("net 9.9 I", "unknown objective net 9.9"),
    ("net 1.1 X", "unknown or repeated kind"),
    ("net 1.1 II", "unknown or repeated kind"),
    ("net 1.1", "should look like"),
    ("net 1.1 I P", "should look like"),
    (7, "should look like"),
    ("net 1.1 A", "only for a course's assessment"),
    ("net 1.1 R", "has no `recalls`"),
])
def test_a_wrong_marker_is_an_error(certs, courses, marker, message):
    courses[0]["item"][0]["certs"] = [marker]
    assert any("item 0a" in e and message in e for e in errors(certs, courses))


def test_the_same_objective_twice_is_an_error(certs, courses):
    courses[0]["item"][0]["certs"] = ["net 1.1 I", "net 1.1 P"]
    assert any("2 times" in e for e in errors(certs, courses))


def test_recall_needs_a_recalled_lesson_that_teaches_it(certs, courses):
    courses[0]["item"][0]["certs"] = []
    assert any("item 0b" in e and "none of its `recalls`" in e for e in errors(certs, courses))


def test_only_a_pending_course_may_lack_markers(certs, courses):
    del courses[0]["item"][0]["certs"]
    assert [e for e in errors(certs, courses) if "no `certs`" in e] == [
        "item 0a: no `certs`. Which exam objectives does it teach? None: certs = []"]
    courses[0]["item"][0]["certs"] = []
    assert not any("no `certs`" in e for e in errors(certs, courses))


@pytest.mark.parametrize("change, message", [
    ({"study": "maybe"}, "study must be"),
    ({"label": ""}, "missing `label`"),
    ({"id": "1.2"}, "there twice"),
    ({"id": "7.1"}, "no domain 7"),
])
def test_a_wrong_objective_is_an_error(certs, courses, change, message):
    certs["exam"][0]["objectives"][0].update(change)
    assert any(message in e for e in errors(certs, courses))


def test_an_exam_needs_its_source_and_date(certs, courses):
    del certs["exam"][0]["checked"], certs["exam"][0]["outline"]
    found = errors(certs, courses)
    assert any("`checked`" in e for e in found) and any("missing `outline`" in e for e in found)


def test_a_chosen_objective_without_lesson_is_a_warning(certs, courses):
    courses[1]["item"][0]["certs"] = []
    found, warnings = cert_report.problems(certs, courses, pending={"course9"})
    assert found == [] and len(warnings) == 1 and "net 1.2" in warnings[0] and "no lesson" in warnings[0]


# ---------------------------------------------------------------- the report
def test_statuses(certs, courses):
    found = rows(certs, courses)
    assert {i: r["status"] for i, r in found.items()} == {"1.1": "assessed", "1.2": "planned", "2.1": "outside study"}
    assert found["1.2"]["planned"] == ["9a"] and not found["1.2"]["I"]  # planned is never coverage
    courses[1]["status"] = "ready"
    assert rows(certs, courses)["1.2"]["status"] == "practiced"
    courses[1]["item"][0]["certs"] = []
    assert rows(certs, courses)["1.2"]["status"] == "missing"


def test_the_learner_column_is_about_the_learner(tmp_path, certs, courses):
    page = tmp_path / "courses" / "course0-x" / "0b_y"
    page.mkdir(parents=True)
    (page / "README.md").write_text("## Remember?\n\n1. From 0a: why?\n   <details><summary>Answer</summary>Because.</details>\n\n## Next\n", encoding="utf-8")
    (page.parent / "0a_x").mkdir()
    (page.parent / "0a_x" / "README.md").write_text("# 0a\n", encoding="utf-8")
    (tmp_path / "curriculum.toml").write_text(
        '[[course]]\nid = "course0"\nfolder = "course0-x"\n[[course.item]]\nid = "0a"\ntitle = "a"\n[[course.item]]\nid = "0b"\ntitle = "b"\n', encoding="utf-8")

    def learner():
        exams = cert_report.coverage(certs, courses)
        cert_report.add_learner(exams, tmp_path)
        return {r["id"]: (r["status"], r["learner"]) for r in exams[0]["rows"]}

    assert learner() == {"1.1": ("assessed", "not started"), "1.2": ("planned", "-"), "2.1": ("outside study", "not started")}
    state = recall.empty_state()
    recall.record_passes(state, ["0a"], date(2026, 12, 28))
    recall.answer(state, "0b#1", "wrong", date(2026, 12, 28))
    recall.save(recall.state_path(tmp_path), state)
    assert learner()["1.1"] == ("assessed", "passed 1 of 2, last reviews right: 0 of 1")


# ---------------------------------------------------------------- the real files
def test_the_real_markers_have_no_errors():
    courses = cert_report.read_toml(ROOT / "curriculum.toml")["course"]
    assert cert_report.problems(cert_report.read_toml(ROOT / "certifications.toml"), courses)[0] == []


def test_every_objective_of_each_outline_is_there():
    # Counted in the official outlines on 2026-12-28. A new version of an exam changes this.
    exams = cert_report.read_toml(ROOT / "certifications.toml")["exam"]
    counts = {e["id"]: [sum(o["id"].startswith(d["id"] + ".") for o in e["objectives"]) for d in e["domains"]] for e in exams}
    assert counts == {"net": [8, 4, 5, 3, 5], "sec": [3, 6, 4, 8, 6], "cc": [5, 4, 2, 3, 5]}
    assert all(99.5 <= sum(d["weight"] for d in e["domains"]) <= 100.5 for e in exams)


def test_the_learner_page_has_the_right_numbers():
    page = (ROOT / "guide" / "CERTIFICATIONS.md").read_text(encoding="utf-8")
    for exam in cert_report.read_toml(ROOT / "certifications.toml")["exam"]:
        chosen = sum(o["study"] == "course" for o in exam["objectives"])
        assert f"{chosen} of {len(exam['objectives'])}" in page, exam["id"]


def test_the_program_prints_ascii_and_writes_markdown(tmp_path):
    run = [sys.executable, str(ROOT / "scripts" / "cert_report.py")]
    text = subprocess.run(run, capture_output=True, check=True, cwd=tmp_path).stdout.decode("ascii")
    assert "Setting up Wi-Fi" in text and "Not mapped: CompTIA A+" in text
    subprocess.run([*run, "--md", "report.md"], capture_output=True, check=True, cwd=tmp_path)
    page = (tmp_path / "report.md").read_text(encoding="utf-8")
    assert page.count("| Id |") == 3 and "| 1.7 |" in page and "| You |" not in page
