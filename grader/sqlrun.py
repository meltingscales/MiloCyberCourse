"""Run one SQL query on a fresh in-memory copy of a practice database, with beginner-readable errors.

Used by sql.py (the learner's command) and the trackG tests. Stdlib only.
"""
from __future__ import annotations

import re
import sqlite3
import time

LIMIT_SECONDS = 5


class SqlProblem(Exception):
    """The query can't run; the message says what to look at."""


def open_db(script: str) -> sqlite3.Connection:
    db = sqlite3.connect(":memory:")
    db.executescript(script)
    return db


def tables(db: sqlite3.Connection) -> dict[str, list[str]]:
    names = [r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type = 'table' ORDER BY rowid")]
    return {n: [c[1] for c in db.execute(f'PRAGMA table_info("{n}")')] for n in names}


def explain(message: str, db: sqlite3.Connection) -> str:
    known = tables(db)
    if m := re.search(r"no such table: (\S+)", message):
        return f"there's no table called {m.group(1)}. The tables are: {', '.join(known)}"
    if m := re.search(r"no such column: (\S+)", message):
        column = m.group(1).split(".")[-1]
        homes = [t for t, columns in known.items() if column in columns]
        if homes:
            return f"no such column: {m.group(1)}. The column {column} is in the table {' and '.join(homes)}: is that table in your FROM or JOIN?"
        return f"no such column: {m.group(1)}. Check the spelling (text values need 'single quotes'). To see every column, use --tables"
    if m := re.search(r"ambiguous column name: (\S+)", message):
        return f"more than one table has a column called {m.group(1)}. Say which one you mean, like people.{m.group(1)}"
    if m := re.search(r'near "(.*?)": syntax error', message):
        return f'SQL got confused at "{m.group(1)}". The mistake is there or just before it: a missing comma, quote, or word?'
    if "incomplete input" in message:
        return "the query stops too early: something is missing at the end, like a closing bracket"
    if "one statement at a time" in message:
        return "there's more than one query here. Keep one, with a single ; at the end"
    return message


def run(db: sqlite3.Connection, query: str) -> tuple[list[str], list[tuple]]:
    """(column names, rows)"""
    if "FILLMEIN" in query:
        raise SqlProblem("not finished yet: replace every FILLMEIN")
    deadline = time.monotonic() + LIMIT_SECONDS
    db.set_progress_handler(lambda: time.monotonic() > deadline, 100_000)
    try:
        cursor = db.execute(query)
        rows = cursor.fetchall()
    except sqlite3.Error as err:
        if "interrupted" in str(err):
            raise SqlProblem(f"stopped after {LIMIT_SECONDS} seconds. Is an ON missing after a JOIN?") from err
        raise SqlProblem(explain(str(err), db)) from err
    if cursor.description is None:
        raise SqlProblem("this doesn't give back any rows. A query here starts with SELECT")
    return [c[0] for c in cursor.description], rows
