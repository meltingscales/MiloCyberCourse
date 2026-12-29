"""Tests for courses/course10-capstone. Two cases: A, and B for a retake. Tables and reports are read here; the questions are checked like everywhere else."""
import csv
import io
import re
from datetime import datetime

import pytest

from helpers import check_answers, check_assessment, either, learner, read_text_any, reference

C = "course10-capstone"
P = f"courses/{C}"


# ---------------------------------------------------------------- the client's files and the tables
def _untouched(name: str) -> None:
    """The evidence must be exactly what the client sent. A spreadsheet that saves a log changes it, and then every count can be wrong."""
    for folder in ("evidence", "evidence-again"):
        for ref in sorted(reference(f"{P}/case-{name}/{folder}").iterdir()):
            rel = f"case-{name}/{folder}/{ref.name}"
            mine = learner(f"{P}/{rel}")
            if not mine.is_file() or mine.read_bytes() != ref.read_bytes():
                pytest.fail(f"{rel} isn't the file that the client sent any more. Did a spreadsheet save it? "
                            "In GitHub Desktop: right-click it > Discard changes. Work on a copy.", pytrace=False)


def _table(path, header: list[str]) -> list[dict[str, str]]:
    text = read_text_any(path).strip("\n\r ")
    first = text.splitlines()[0] if text else ""
    lines = [[cell.strip() for cell in row] for row in csv.reader(io.StringIO(text), delimiter=";" if first.count(";") > first.count(",") else ",") if any(row)]
    assert lines and lines[0] == header, f"{path.name}: the first line has to stay exactly like this: {','.join(header)}"
    rows = []
    for number, row in enumerate(lines[1:], 2):
        row += [""] * (len(header) - len(row))
        extra = [cell for cell in row[len(header):] if cell]
        assert not extra, f"{path.name}, line {number}: too many commas. It needs {len(header)} columns, and a text with a comma in it needs \"quotes\""
        rows.append(dict(zip(header, row)))
    return rows


def _by(rows: list[dict], key: str, wanted: list[str], name: str) -> dict[str, dict]:
    found = [r[key] for r in rows]
    assert sorted(found) == sorted(wanted), (f"{name}: every {key} has to be there exactly once. Missing: {', '.join(sorted(set(wanted) - set(found))) or 'none'}. "
                                             f"Unknown or twice: {', '.join(sorted({f for f in found if found.count(f) > 1 or f not in wanted})) or 'none'}")
    return {r[key]: r for r in rows}


def _report_all(name: str, problems: list[str], total: int) -> None:
    if problems:
        pytest.fail(f"{name}: {len(problems)} of {total} to fix: " + "; ".join(problems), pytrace=False)


def _tables(rel: str, header: list[str], key: str):
    ref = _table(reference(rel), header)
    return _by(_table(learner(rel), header), key, [r[key] for r in ref], rel.rsplit("/", 1)[1]), {r[key]: r for r in ref}


def _case(rel: str) -> str:
    return rel.rsplit(".", 1)[0][-1]


# ---------------------------------------------------------------- the quizzes and the questions
@pytest.mark.item(C, "10a", "The assignment", files=[f"{P}/10a_assignment/quiz.txt"])
def test_10a_quiz(note):
    note(f"{check_answers(f'{P}/10a_assignment/quiz.txt')} answers right")


@pytest.mark.item(C, "10a", "The assignment", files=[f"{P}/10a_assignment/answers_a.txt"], retake=[f"{P}/10a_assignment/answers_b.txt"])
def test_10a_scope(note):
    either(note, check_assessment, f"{P}/10a_assignment/answers_a.txt", f"{P}/10a_assignment/answers_b.txt")


@pytest.mark.item(C, "10b", "Checking the evidence", files=[f"{P}/10b_evidence/quiz.txt"])
def test_10b_quiz(note):
    note(f"{check_answers(f'{P}/10b_evidence/quiz.txt')} answers right")


@pytest.mark.item(C, "10b", "Checking the evidence", files=[f"{P}/10b_evidence/answers_a.txt"], retake=[f"{P}/10b_evidence/answers_b.txt"])
def test_10b_questions(note):
    either(note, _with_evidence(check_assessment), f"{P}/10b_evidence/answers_a.txt", f"{P}/10b_evidence/answers_b.txt")


@pytest.mark.item(C, "10c", "What happened?", files=[f"{P}/10c_what_happened/quiz.txt"])
def test_10c_quiz(note):
    note(f"{check_answers(f'{P}/10c_what_happened/quiz.txt')} answers right")


@pytest.mark.item(C, "10c", "What happened?", files=[f"{P}/10c_what_happened/answers_a.txt"], retake=[f"{P}/10c_what_happened/answers_b.txt"])
def test_10c_questions(note):
    either(note, _with_evidence(check_assessment), f"{P}/10c_what_happened/answers_a.txt", f"{P}/10c_what_happened/answers_b.txt")


@pytest.mark.item(C, "10d", "Risks, fixes and proof", files=[f"{P}/10d_risks_and_fixes/quiz.txt"])
def test_10d_quiz(note):
    note(f"{check_answers(f'{P}/10d_risks_and_fixes/quiz.txt')} answers right")


@pytest.mark.item(C, "10d", "Risks, fixes and proof", files=[f"{P}/10d_risks_and_fixes/answers_a.txt"], retake=[f"{P}/10d_risks_and_fixes/answers_b.txt"])
def test_10d_questions(note):
    either(note, check_assessment, f"{P}/10d_risks_and_fixes/answers_a.txt", f"{P}/10d_risks_and_fixes/answers_b.txt")


@pytest.mark.item(C, "10e", "The report and the talk", files=[f"{P}/10e_report_and_talk/quiz.txt"])
def test_10e_quiz(note):
    note(f"{check_answers(f'{P}/10e_report_and_talk/quiz.txt')} answers right")


def _with_evidence(grade):
    def graded(rel):
        _untouched(_case(rel))
        grade(rel)
    return graded


# ---------------------------------------------------------------- 10b: the list of files
def _evidence(rel: str) -> None:
    mine, ref = _tables(rel, ["file", "status"], "file")
    allowed = ("ok", "changed", "missing", "extra")
    problems = []
    for file, row in ref.items():
        status = mine[file]["status"].lower()
        if status not in allowed:
            problems.append(f"{file}: write {', '.join(allowed[:-1])} or {allowed[-1]}" + (f", not {status!r}" if status else ""))
        elif status != row["status"]:
            problems.append(f"{file}: not {status}. Is it in the folder evidence? Is it in manifest.csv? Are the two hashes the same?")
    _report_all(rel.rsplit("/", 1)[1], problems, len(ref))


@pytest.mark.item(C, "10b", "Checking the evidence", files=[f"{P}/10b_evidence/evidence_a.csv"], retake=[f"{P}/10b_evidence/evidence_b.csv"])
def test_10b_evidence(note):
    either(note, _with_evidence(_evidence), f"{P}/10b_evidence/evidence_a.csv", f"{P}/10b_evidence/evidence_b.csv")


# ---------------------------------------------------------------- 10c: the timeline
STAMP = "%Y-%m-%d %H:%M:%S"


def _time(text: str) -> datetime | None:
    try:
        return datetime.strptime(text.replace("T", " ").removesuffix("Z").strip(), STAMP)
    except ValueError:
        return None


def _timeline(rel: str) -> None:
    mine, ref = _tables(rel, ["time_utc", "system", "account", "event"], "event")
    problems = []
    for event, right in ref.items():
        row, when = mine[event], _time(mine[event]["time_utc"])
        if when is None:
            problems.append(f"{event}: write the time like 2026-05-04 07:58:10, with the seconds" + (f", not {row['time_utc']!r}. (A spreadsheet changes times when it saves: use VS Code)" if row["time_utc"] else ""))
        elif when != (wanted := _time(right["time_utc"])):
            off = (when - wanted).total_seconds() / 60
            clocks = off == int(off) and abs(off) in (5, 7, 12, 53, 60, 67, 74, 120, 127, 134, 24, 288, 300, 312, 600)
            problems.append(f"{event}: " + (f"that line is right, but its time isn't in UTC yet (it's {abs(int(off))} minutes {'late' if off > 0 else 'early'}). See your answers of 10b" if clocks else
                                            "that isn't the time of this event. Look for the FIRST or LAST line that the page describes, and turn its time into UTC"))
        if row["system"].upper() != right["system"].upper():
            problems.append(f"{event}: which system wrote that line? (WEB01, REMOTE01, REC01 or phone)")
        if row["account"].lower().strip() != right["account"]:
            problems.append(f"{event}: which account? (a - if the source doesn't name one)")
    _report_all(rel.rsplit("/", 1)[1], problems, len(ref) * 3)
    times = [_time(r["time_utc"]) for r in mine.values()]
    assert times == sorted(times), f"{rel.rsplit('/', 1)[1]}: every line is right. Now put them in the order of time, the earliest first"


@pytest.mark.item(C, "10c", "What happened?", files=[f"{P}/10c_what_happened/timeline_a.csv"], retake=[f"{P}/10c_what_happened/timeline_b.csv"])
def test_10c_timeline(note):
    either(note, _with_evidence(_timeline), f"{P}/10c_what_happened/timeline_a.csv", f"{P}/10c_what_happened/timeline_b.csv")


# ---------------------------------------------------------------- 10d: the risks
def _risks(rel: str) -> None:
    mine, ref = _tables(rel, ["id", "likelihood", "impact", "score", "place", "finding"], "id")
    problems = []
    for rid, right in ref.items():
        row = mine[rid]
        wrong = [what for what in ("likelihood", "impact") if row[what] != right[what]]
        for what in wrong:
            problems.append(f"{rid}: the {what} doesn't fit the evidence. Go down its list in rating-guide.txt, and take the FIRST line that's true")
        if row["likelihood"].isdigit() and row["impact"].isdigit() and row["score"] != str(int(row["likelihood"]) * int(row["impact"])):
            problems.append(f"{rid}: the score isn't {row['likelihood']} x {row['impact']}")
    if not problems:
        problems = [f"{rid}: not on place {mine[rid]['place'] or '(empty)'}. See THE ORDER in rating-guide.txt" for rid in ref if mine[rid]["place"].rstrip(".") != ref[rid]["place"]]
    _report_all(rel.rsplit("/", 1)[1], problems, len(ref) * 3)


@pytest.mark.item(C, "10d", "Risks, fixes and proof", files=[f"{P}/10d_risks_and_fixes/risks_a.csv"], retake=[f"{P}/10d_risks_and_fixes/risks_b.csv"])
def test_10d_risks(note):
    either(note, _risks, f"{P}/10d_risks_and_fixes/risks_a.csv", f"{P}/10d_risks_and_fixes/risks_b.csv")


# ---------------------------------------------------------------- 10e: what a program can see of a report. The rest is for the mentor.
REPORT = ["In short", "What this means for you", "What to do", "What we don't know", "What is already good"]
APPENDIX = ["Scope and method", "The evidence", "Timeline", "Findings", "Fixes and proof"]
TECHNICAL = ["SSH", "IP", "UTC", "hash", "hashes", "404", "port", "WEB01", "REMOTE01", "REC01"]
MOST_WORDS, SHORT_WORDS = 450, 90
STEP = re.compile(r"\(owner: *[^,()]+, *by: *\d{4}-\d\d-\d\d\)", re.I)


def _sections(rel: str, wanted: list[str]) -> dict[str, str]:
    text = read_text_any(learner(rel)).replace("\r\n", "\n").replace("\u2019", "'")
    file = rel.rsplit("/", 1)[1]
    assert "FILLMEIN" not in text, f"{file}: some parts are still empty"
    found = re.findall(r"^## +(.+?) *$", text, re.M)
    assert found == wanted, f"{file}: it needs exactly these headings, in this order: {', '.join('## ' + w for w in wanted)}"
    parts = re.split(r"^## .+$", text, flags=re.M)
    return {"all": text, "top": parts[0]} | dict(zip(wanted, (p.strip() for p in parts[1:])))


def _bullets(text: str) -> list[str]:
    """Every point of a list, with the lines that belong to it."""
    return [" ".join(b.split()) for b in re.split(r"^[-*] +", text, flags=re.M)[1:]]


def _facts(rel: str) -> dict:
    """What the two texts have to say, from the references of 10c."""
    name = _case(rel)
    answers = dict(re.findall(r"^(q\d+): (.+)$", reference(f"{P}/10c_what_happened/answers_{name}.txt").read_text(encoding="utf-8"), re.M))
    script = reference(f"{P}/case-{name}/evidence/nightly-copy.sh").read_text(encoding="utf-8")
    timeline = _table(reference(f"{P}/10c_what_happened/timeline_{name}.csv"), ["time_utc", "system", "account", "event"])
    return {"rows": answers["q9"].split("|")[0].strip(), "pages": answers["q10"], "account": answers["q5"], "address": answers["q6"],
            "password": re.search(r'COPY_PASS="(.+?)"', script).group(1), "times": [r["time_utc"] for r in timeline]}


def _both_texts(part: dict[str, str], facts: dict) -> list[str]:
    problems = []
    if facts["password"].lower() in part["all"].lower():
        problems.append("the password from nightly-copy.sh is in it. Write where you found it, never the password itself")
    if re.search(r"https?://", part["all"], re.I):
        problems.append("there's a link that somebody could click. Write it as in 7a, or leave it out")
    if "made-up" not in part["top"].lower() and "made up" not in part["top"].lower():
        problems.append("the line that says that the company is made up is gone. Keep it: you're going to show this to people")
    return problems


def _has_number(text: str, number: str) -> bool:
    return bool(re.search(rf"(?<![\d.]){number}(?![\d])", re.sub(r"(?<=\d)[,. ](?=\d{3}\b)", "", text)))


def _report(rel: str) -> None:
    part, facts = _sections(rel, REPORT), _facts(rel)
    problems = _both_texts(part, facts)
    if (words := len(part["all"].split())) > MOST_WORDS:
        problems.append(f"{words} words. A page has at most {MOST_WORDS}: what can go to the appendix?")
    if (words := len(part["In short"].split())) > SHORT_WORDS:
        problems.append(f"\"In short\" has {words} words, and {SHORT_WORDS} is the most: some people read only this")
    if used := [w for w in TECHNICAL if re.search(rf"\b{w}\b", part["all"], re.I)]:
        problems.append(f"words that the owner doesn't know: {', '.join(used)}. Say what it means for the company")
    for what, number in (("people were in the list that was copied", facts["rows"]), ("different pages were opened on the website", facts["pages"])):
        if not _has_number(part["all"], number):
            problems.append(f"the number that says how many {what} isn't in it, or isn't right (10c)")
    steps = _bullets(part["What to do"])
    if len(steps) < 3:
        problems.append(f"\"What to do\" needs at least 3 steps, each starting with \"- \" (found {len(steps)})")
    if without := [s[:40] for s in steps if not STEP.search(s)]:
        problems.append(f"a step needs a person and a day at the end, like (owner: Sam, by: 2026-05-04). Missing at: {without[0]}...")
    if len(_bullets(part["What we don't know"])) < 2:
        problems.append("\"What we don't know\" needs at least 2 points, each starting with \"- \". There's always something")
    if not part["What this means for you"] or not part["What is already good"].strip("- *\n"):
        problems.append("a section is empty")
    _report_all(rel.rsplit("/", 1)[1], problems, 10)


def _appendix(rel: str) -> None:
    part, facts = _sections(rel, APPENDIX), _facts(rel)
    problems = _both_texts(part, facts)
    if empty := [w for w in APPENDIX if len(part[w].split()) < 8]:
        problems.append(f"almost nothing in: {', '.join(empty)}")
    lines = [[c.strip() for c in line.strip().strip("|").split("|")] for line in part["Timeline"].splitlines() if line.strip().startswith("|")][2:]
    times = [_time(line[0]) for line in lines]
    if None in times:
        problems.append(f"line {times.index(None) + 1} of the timeline needs a time like 2026-05-04 07:58:10 in the first column")
    elif times != sorted(times):
        problems.append("the timeline isn't in the order of time")
    elif (right := sum(_time(x) in times for x in facts["times"])) < 6:
        problems.append(f"only {right} of the events of 10c are in the timeline with the right time in UTC. At least 6 have to be")
    if any(len(line) != 3 or not all(line) for line in lines):
        problems.append("every line of the timeline needs three things: the time, what happened, and the source")
    for what, word in (("account that was used", facts["account"]), ("address that they came from", facts["address"])):
        if not re.search(rf"(?<![\w.]){re.escape(word)}(?![\w]|\.\d)", part["all"]):
            problems.append(f"the {what} isn't in it")
    if len(set(re.findall(r"\bR\d\b", part["Findings"]))) < 3:
        problems.append("\"Findings\" needs at least three of your risks from 10d, with their number (R1, R2 ...)")
    if len(set(re.findall(r"\bT\d\b", part["Fixes and proof"]))) < 3:
        problems.append("\"Fixes and proof\" needs at least three of the checks from 10d, with their number (T1, T2 ...)")
    _report_all(rel.rsplit("/", 1)[1], problems, 11)


@pytest.mark.item(C, "10e", "The report and the talk", files=[f"{P}/10e_report_and_talk/report_a.md"], retake=[f"{P}/10e_report_and_talk/report_b.md"])
def test_10e_report(note):
    either(note, _report, f"{P}/10e_report_and_talk/report_a.md", f"{P}/10e_report_and_talk/report_b.md")


@pytest.mark.item(C, "10e", "The report and the talk", files=[f"{P}/10e_report_and_talk/appendix_a.md"], retake=[f"{P}/10e_report_and_talk/appendix_b.md"])
def test_10e_appendix(note):
    either(note, _appendix, f"{P}/10e_report_and_talk/appendix_a.md", f"{P}/10e_report_and_talk/appendix_b.md")
