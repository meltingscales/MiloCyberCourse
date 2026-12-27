"""Run your SQL from trackG and see the result as a table. Run it from the main course folder:

    py sql.py G1                           run every query of lesson G1
    py sql.py G1 2                         run only the file that starts with 2
    py sql.py G1 --tables                  show the tables, with their first rows
    py sql.py G1 "SELECT * FROM people"    try something out

(On macOS / Linux, type python3 instead of py.) Every query gets a fresh copy of the practice data, so you can't break anything.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TRACK = ROOT / "courses" / "trackG-sql"
sys.path.insert(0, str(ROOT / "grader"))
import sqlrun  # noqa: E402

MAX_ROWS = 40


def table(columns: list[str], rows: list[tuple], limit: int = MAX_ROWS) -> str:
    def cell(value) -> str:
        return "NULL" if value is None else str(value)
    shown = [[cell(v) for v in row] for row in rows[:limit]]
    widths = [max(map(len, column)) for column in zip(columns, *shown)]
    numeric = [all(isinstance(r[i], (int, float)) or r[i] is None for r in rows) for i in range(len(columns))]
    def line(cells):
        return "  " + " | ".join(c.rjust(w) if n else c.ljust(w) for c, w, n in zip(cells, widths, numeric)).rstrip()
    out = [line(columns), "  " + "-+-".join("-" * w for w in widths), *map(line, shown)]
    out.append(f"  ({len(rows)} row{'' if len(rows) == 1 else 's'}" + (f", showing the first {limit})" if len(rows) > limit else ")"))
    return "\n".join(out)


def main(args: list[str]) -> int:
    sys.stdout.reconfigure(errors="replace")
    if not args or args[0].startswith("-"):
        print(__doc__)
        return 0
    lesson = next((d for d in sorted(TRACK.iterdir()) if d.name.lower().startswith(args[0].lower() + "_")), None)
    if lesson is None:
        print(f"There's no lesson called {args[0]} in trackG. Lessons look like G1.")
        return 1
    script = (*lesson.glob("*.db.sql"), *TRACK.glob("*.db.sql"))[0].read_text(encoding="utf-8")
    what = " ".join(args[1:])
    if what == "--tables":
        db = sqlrun.open_db(script)
        for name in sqlrun.tables(db):
            print(f"\n{name}\n" + table(*sqlrun.run(db, f"SELECT * FROM {name}"), limit=3))
        return 0
    if " " in what.strip():
        queries = {"your query": what}
    else:
        queries = {f.name: f.read_text(encoding="utf-8-sig") for f in sorted(lesson.glob(f"{what}*.sql")) if not f.name.endswith(".db.sql")}
        if not queries:
            print(f"No query file in {lesson.relative_to(ROOT).as_posix()} starts with {what!r}.")
            return 1
    failed = False
    for name, query in queries.items():
        print(f"\n{name}")
        try:
            print(table(*sqlrun.run(sqlrun.open_db(script), query)))
        except sqlrun.SqlProblem as problem:
            print(f"  {problem}")
            failed = True
    return int(failed)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
