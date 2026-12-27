"""Tests of trackG's tools: the practice databases, sql.py, and how the grader compares rows."""
import subprocess
import sys
from pathlib import Path

import pytest

import sqlrun
import trackg_data
from test_trackG_sql import compare

ROOT = Path(__file__).resolve().parent.parent


def sql(*args):
    return subprocess.run([sys.executable, ROOT / "sql.py", *args], capture_output=True, text=True, encoding="utf-8", timeout=60)


@pytest.mark.parametrize("name", trackg_data.SHIPPED)
def test_shipped_database_is_seed_0(name):
    shipped = (ROOT / trackg_data.SHIPPED[name]).read_text(encoding="utf-8")
    assert shipped == trackg_data.build(name, 0), "run: python3 grader/trackg_data.py"


def test_sql_command_shows_a_table():
    out = sql("G1", "SELECT id, name FROM people LIMIT 2")
    assert out.returncode == 0 and "Ana Patel" in out.stdout and "(2 rows)" in out.stdout


def test_sql_command_shows_every_lesson():
    for lesson in sorted((ROOT / "courses/trackG-sql").glob("G*_*")):
        out = sql(lesson.name.split("_")[0], "--tables")
        assert out.returncode == 0 and "id" in out.stdout, lesson.name


@pytest.mark.parametrize("query, hint", [
    ("SELECT nam FROM people", "no such column: nam"),
    ("SELECT team FROM computers", "is in the table people"),
    ("SELECT * FROM person", "people, computers"),
    ("SELECT name FROM computers JOIN people ON owner_id = people.id", "people.name"),
    ("SELECT name, FROM people", 'confused at "FROM"'),
    ("SELECT FILLMEIN", "replace every FILLMEIN"),
    ("SELECT 1; SELECT 2", "more than one query"),
    ("DELETE FROM people", "starts with SELECT"),
    ("SELECT COUNT(*) FROM tickets a, tickets b, tickets c, tickets d, tickets e, tickets f", "seconds"),
])
def test_errors_say_what_to_look_at(query, hint, monkeypatch):
    monkeypatch.setattr(sqlrun, "LIMIT_SECONDS", 0.2)
    with pytest.raises(sqlrun.SqlProblem) as problem:
        sqlrun.run(sqlrun.open_db(trackg_data.build("helpdesk", 0)), query)
    assert hint in str(problem.value)


def test_compare():
    ref = [("a", 1), ("b", 2.04), ("b", 2.04)]
    assert compare(ref[::-1], ref, ordered=False) is None
    assert "order" in compare(ref[::-1], ref, ordered=True)
    assert "missing" in compare(ref[:2], ref, ordered=False)
    assert "missing" in compare([], ref, ordered=False)
    assert "shouldn't be there" in compare([*ref, ("c", 3)], ref, ordered=False)
    assert "column" in compare([("a",)], ref, ordered=False)
    assert compare([("a", 1), ("b", 2.0), ("b", 2.04)], ref, ordered=False) is None, "a forgotten ROUND is fine"
    assert compare([("a", "1")], [("a", 1)], ordered=False), "text isn't a number"
