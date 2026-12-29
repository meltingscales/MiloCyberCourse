"""Which exam objectives does the course touch, with which lessons, and what is missing?

    py scripts/cert_report.py                  # every objective of every exam, with its lessons
    py scripts/cert_report.py --milo           # ... and next to it, what YOU finished (from .milo/state.json)
    py scripts/cert_report.py --md report.md   # the same as a Markdown file

It reads certifications.toml (the objectives, and which ones we chose) and the `certs` markers in curriculum.toml.
A lesson counts only when its course is "ready": a planned lesson is shown as planned, and is never coverage.
"Covered by the course" isn't "known by the learner", so those are separate columns. Neither one says that you're ready for an exam.
check_curriculum.py uses `problems` from this file. Stdlib only.
"""
import argparse
import re
import sys
import textwrap
import tomllib
from collections import Counter
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KINDS = {"I": "introduction", "P": "practice", "R": "recall", "A": "assessment"}
REACHED = {"I": "introduced", "P": "practiced", "R": "recalled", "A": "assessed"}  # in this order: the last one found is the status
STATUSES = ["missing", "planned", *REACHED.values(), "outside study"]

# Courses whose lessons may still lack a `certs` field. Delete an id when its course has markers; when none is left, set this to set().
PENDING = {"course4", "course5", "course9", "course901", "course904", "trackC", "trackD"}

_MARKER = re.compile(r"(\S+) (\S+) (\S+)")


def read_toml(path: Path) -> dict:
    return tomllib.loads(path.read_text(encoding="utf-8"))


def markers(item: dict) -> list[tuple[str, str, str]]:
    """["net 1.7 IP"] -> [("net", "1.7", "IP")]. Raises ValueError for anything else."""
    found = []
    for text in item.get("certs", []):
        match = _MARKER.fullmatch(text) if isinstance(text, str) else None
        if not match:
            raise ValueError(f"certs: {text!r} should look like \"net 1.7 IP\" (exam, objective, kinds)")
        found.append(match.groups())
    return found


def problems(certs: dict, courses: list[dict], pending: set[str] = PENDING) -> tuple[list[str], list[str]]:
    """(errors, warnings) in certifications.toml and in the markers."""
    errors, warnings = [], []
    known: dict[str, set[str]] = {}
    for exam in certs.get("exam", []):
        eid = exam.get("id", "?")
        name = f"certifications.toml: {eid}"
        if eid in known:
            errors.append(f"{name}: this exam is there twice")
        for key in ("name", "code", "url", "outline", "outline_version"):
            if not exam.get(key):
                errors.append(f"{name}: missing `{key}`")
        if not isinstance(exam.get("checked"), date) or not isinstance(exam.get("verified"), bool):
            errors.append(f"{name}: needs `checked` (a date) and `verified` (true or false)")
        domains = {d["id"] for d in exam.get("domains", [])}
        known[eid] = set()
        for objective in exam.get("objectives", []):
            oid = objective.get("id", "?")
            if oid in known[eid]:
                errors.append(f"{name} {oid}: this objective is there twice")
            known[eid].add(oid)
            if oid.split(".")[0] not in domains:
                errors.append(f"{name} {oid}: no domain {oid.split('.')[0]}")
            if not objective.get("label"):
                errors.append(f"{name} {oid}: missing `label`")
            if objective.get("study") not in ("course", "outside"):
                errors.append(f"{name} {oid}: study must be \"course\" or \"outside\"")

    for course in courses:
        for item in course.get("item", []):
            iid = item["id"]
            if "certs" not in item:
                if course["id"] not in pending:
                    errors.append(f"item {iid}: no `certs`. Which exam objectives does it teach? None: certs = []")
                continue
            try:
                found = markers(item)
            except ValueError as err:
                errors.append(f"item {iid}: {err}")
                continue
            for (exam, oid), times in Counter((e, o) for e, o, _ in found).items():
                if times > 1:
                    errors.append(f"item {iid}: certs has {exam} {oid} {times} times")
            for exam, oid, kinds in found:
                if exam not in known:
                    errors.append(f"item {iid}: certs names unknown exam {exam!r} (certifications.toml has {', '.join(known)})")
                elif oid not in known[exam]:
                    errors.append(f"item {iid}: certs names unknown objective {exam} {oid}")
                if set(kinds) - KINDS.keys() or len(set(kinds)) != len(kinds):
                    errors.append(f"item {iid}: certs {exam} {oid}: unknown or repeated kind in {kinds!r} (use {', '.join(KINDS)}, each once)")
                if "A" in kinds and "assessment" not in item.get("title", "").lower():
                    errors.append(f"item {iid}: certs {exam} {oid}: A is only for a course's assessment")
                if "R" in kinds and not item.get("recalls"):
                    errors.append(f"item {iid}: certs {exam} {oid}: R, but the lesson has no `recalls`")
    if errors:
        return errors, warnings

    items = {i["id"]: i for c in courses for i in c.get("item", [])}
    for iid, item in items.items():
        recalled = [items[r] for r in item.get("recalls", []) if r in items]
        if any("certs" not in r for r in recalled):
            continue  # a pending course: can't tell yet
        taught = {(e, o) for r in recalled for e, o, kinds in markers(r) if set(kinds) & {"I", "P"}}
        errors += [f"item {iid}: certs {e} {o}: R, but none of its `recalls` ({', '.join(item['recalls'])}) introduces or practices that"
                   for e, o, kinds in markers(item) if "R" in kinds and (e, o) not in taught]

    for exam in coverage(certs, courses):
        for row in exam["rows"]:
            name = f"{exam['id']} {row['id']} ({row['label']})"
            if row["status"] == "missing":
                warnings.append(f"{name}: study = \"course\", but no lesson teaches it")
            elif row["study"] == "course" and row["status"] != "planned" and not row["I"]:
                warnings.append(f"{name}: lessons use it, but none introduces it")
    return errors, warnings


def coverage(certs: dict, courses: list[dict]) -> list[dict]:
    """The exams, each with `rows`: an objective plus its lessons per kind (I, P, R, A), `planned` lessons and `status`."""
    rows = {}
    exams = []
    for exam in certs["exam"]:
        mine = [dict(o, I=[], P=[], R=[], A=[], planned=[]) for o in exam["objectives"]]
        rows.update({(exam["id"], row["id"]): row for row in mine})
        exams.append({**exam, "rows": mine})
    for course in courses:
        for item in course.get("item", []):
            for exam_id, oid, kinds in markers(item):
                row = rows[exam_id, oid]
                if course["status"] == "ready":
                    for kind in kinds:
                        row[kind].append(item["id"])
                else:
                    row["planned"].append(item["id"])
    for row in rows.values():
        reached = [name for kind, name in REACHED.items() if row[kind]]
        if row["study"] == "outside":
            row["status"] = "outside study"
        else:
            row["status"] = reached[-1] if reached else "planned" if row["planned"] else "missing"
    return exams


def add_learner(exams: list[dict], root: Path) -> None:
    """`learner`: what this learner finished, from the state file. Passing a lesson isn't the same as knowing the objective."""
    sys.path.insert(0, str(ROOT / "grader"))
    import recall
    state = recall.load(recall.state_path(root))
    questions, _ = recall.load_course(root)
    for exam in exams:
        for row in exam["rows"]:
            lessons = {i for kind in "IPA" for i in row[kind]}
            if not lessons:
                row["learner"] = "-"
                continue
            passed = lessons & state["lessons"].keys()
            row["learner"] = f"passed {len(passed)} of {len(lessons)}" if passed else "not started"
            teaching = set(row["I"] + row["P"])
            results = [state["reviews"][q.id]["result"] for q in questions if q.source in teaching and q.id in state["reviews"]]
            if results:
                row["learner"] += f", last reviews right: {results.count('correct')} of {len(results)}"


def summary(exam: dict) -> str:
    counts = Counter(row["status"] for row in exam["rows"])
    chosen = len(exam["rows"]) - counts["outside study"]
    return (f"{len(exam['rows'])} objectives, {chosen} chosen for this course: "
            + ", ".join(f"{counts[s]} {s}" for s in STATUSES if counts[s]))


def exam_facts(exam: dict) -> list[str]:
    facts = [f"Outline: version {exam['outline_version']}, "
             + ("from the issuer itself" if exam["verified"] else "NOT VERIFIED: not from the issuer")
             + f", compared on {exam['checked']}. {exam['url']}"]
    facts += [f"{name}: {exam[key]}" for key, name in (("launched", "Launched"), ("retires", "Retires"), ("next", "Good to know")) if exam.get(key)]
    return facts


NOTE = ("A taste, not exam preparation. The status is the furthest that a lesson goes with an objective, and most lessons teach "
        "only a part of it: see what isn't taught. Lessons that start with a letter (E4) are in optional tracks.")


def notes(certs: dict, courses: list[dict]) -> list[str]:
    lines = [f"Not mapped: {n['name']}. {n['why']}" for n in certs.get("not_mapped", [])]
    unmarked = [c["id"] for c in courses if any("certs" not in i for i in c.get("item", []))]
    if unmarked:
        lines.append(f"Not looked at yet (no markers): {', '.join(unmarked)}.")
    return lines


def as_text(certs: dict, courses: list[dict], exams: list[dict]) -> str:
    out = []

    def add(text: str, indent: int = 0) -> None:
        out.append(textwrap.fill(text, 110, initial_indent=" " * indent, subsequent_indent=" " * (indent + 2),
                                 break_long_words=False, break_on_hyphens=False))

    add(NOTE)
    for exam in exams:
        out += ["", "=" * 110, f"{exam['name']} {exam['code']}", "=" * 110]
        for fact in exam_facts(exam):
            add(fact)
        add(summary(exam))
        for domain in exam["domains"]:
            out += ["", f"-- {domain['id']}. {domain['label']} ({domain['weight']}% of the exam)"]
            for row in (r for r in exam["rows"] if r["id"].split(".")[0] == domain["id"]):
                out.append(f"{row['id']:<5}{row['label']:<60}{row['status']}")
                for kind, name in (*REACHED.items(), ("planned", "planned")):
                    if row[kind]:
                        add(f"{name + ':':<12}{' '.join(row[kind])}", 5)
                for key, name in (("gaps", "not taught"), ("why", "why not"), ("learner", "you")):
                    if row.get(key, "-") != "-":
                        add(f"{name + ':':<12}{row[key]}", 5)
    out.append("")
    for line in notes(certs, courses):
        add(line)
    return "\n".join(out)


def as_markdown(certs: dict, courses: list[dict], exams: list[dict]) -> str:
    learner = "learner" in exams[0]["rows"][0]
    out = ["# Exam objectives and lessons", "", "Made by `scripts/cert_report.py`. Don't edit it by hand.", "", NOTE]
    for exam in exams:
        out += ["", f"## {exam['name']} {exam['code']}", ""]
        out += [f"* {fact}" for fact in exam_facts(exam)]
        out += ["", f"**{summary(exam)}**", ""]
        head = ["Id", "Objective (our words)", "Status", *(n.capitalize() for n in REACHED.values()), "Planned", "Not taught, or why not"]
        head += ["You"] if learner else []
        out += ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
        for row in exam["rows"]:
            cells = [row["id"], row["label"], row["status"], *(" ".join(row[k]) for k in (*REACHED, "planned")),
                     row.get("gaps") or row.get("why", "")]
            cells += [row["learner"]] if learner else []
            out.append("| " + " | ".join(c.replace("|", "\\|") for c in cells) + " |")
    out += ["", "## Not in this report", ""]
    out += [f"* {line}" for line in notes(certs, courses)]
    return "\n".join(out)


def main(argv: list[str] | None = None, root: Path = ROOT) -> int:
    parser = argparse.ArgumentParser(description="Which exam objectives does the course touch, and what is missing?")
    parser.add_argument("--milo", action="store_true", help="also show what you finished yourself, from .milo/state.json")
    parser.add_argument("--md", metavar="FILE", help="write a Markdown file. With --milo it has your own progress in it: don't commit that")
    args = parser.parse_args(argv)
    certs = read_toml(root / "certifications.toml")
    courses = read_toml(root / "curriculum.toml")["course"]
    errors, _ = problems(certs, courses)
    if errors:
        print("The markers have problems. Run scripts/check_curriculum.py. The first one:", errors[0], sep="\n  ")
        return 1
    exams = coverage(certs, courses)
    if args.milo:
        try:
            add_learner(exams, root)
        except ValueError as err:  # recall.StateError
            print(err)
            return 1
    if args.md:
        Path(args.md).write_text(as_markdown(certs, courses, exams) + "\n", encoding="utf-8")
        for exam in exams:
            print(f"{exam['name']}: {summary(exam)}")
        print(f"Written to {args.md}")
    else:
        print(as_text(certs, courses, exams))
    return 0


if __name__ == "__main__":
    sys.exit(main())
