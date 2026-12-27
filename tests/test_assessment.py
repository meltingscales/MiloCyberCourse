"""trackG's projects catch the usual mistakes, and an assessment part passes with version A or version B."""
import pytest

import helpers
import sqlrun
import test_trackG_sql as t
import trackg_data

CLEAN = "CAST(REPLACE(weight, ',', '') AS REAL)"
MISSING = ("SELECT computers.name, patches.name FROM computers CROSS JOIN patches LEFT JOIN installed ON installed.computer_id = computers.id "
           "{on} WHERE {severity} = 'critical' AND installed.patch_id IS NULL")
PAIR = "AND installed.patch_id = patches.id"
GUESSED = ("SELECT good.id, good.logged_at, good.source, COUNT(*) FROM logins good JOIN logins bad ON {on} WHERE good.result = 'ok' AND bad.result = 'failed' "
           "AND bad.logged_at < good.logged_at {window} GROUP BY good.id HAVING COUNT(*) >= 5")
SAME, HOUR = "LOWER(bad.username) = LOWER(good.username)", "AND (julianday(good.logged_at) - julianday(bad.logged_at)) * 24 < 1"
RATE = ("SELECT boats.name, ROUND(SUM({kg}) / SUM((julianday(returned) - julianday(departed)) * 24), 1) AS r FROM trips "
        "{join} JOIN boats ON trips.boat_id = boats.id GROUP BY boats.id ORDER BY r DESC")
LEFT = ("SELECT name, logged_at, source FROM logins JOIN accounts ON {on} JOIN staff ON staff_id = staff.id "
        "WHERE result = 'ok' AND {when}")


def differs(db, right, wrong):
    """The wrong query must be caught on at least one of the grader's databases."""
    for seed in t.SEEDS:
        script = trackg_data.build(db, seed)
        ref, mine = (sqlrun.run(sqlrun.open_db(script), q)[1] for q in (right, wrong))
        if t.compare(mine, ref, ordered=False):
            return True
    return False


@pytest.mark.parametrize("db, right, wrong", [
    ("fishery", RATE.format(kg="kg", join=f"JOIN (SELECT trip_id, SUM({CLEAN}) AS kg FROM catches GROUP BY trip_id) p ON p.trip_id = trips.id"),
     RATE.format(kg=CLEAN, join="JOIN catches ON catches.trip_id = trips.id")),
    ("fishery", f"SELECT SUM({CLEAN}) FROM catches", "SELECT SUM(CAST(weight AS REAL)) FROM catches"),
    ("logins", GUESSED.format(on=SAME, window=HOUR), GUESSED.format(on=SAME, window="")),
    ("logins", GUESSED.format(on=SAME, window=HOUR), GUESSED.format(on="bad.username = good.username", window=HOUR)),
    ("logins", LEFT.format(on="LOWER(logins.username) = accounts.username", when="SUBSTR(logged_at, 1, 10) > left_on"),
     LEFT.format(on="LOWER(logins.username) = accounts.username", when="left_on IS NOT NULL")),
    ("logins", LEFT.format(on="LOWER(logins.username) = accounts.username", when="SUBSTR(logged_at, 1, 10) > left_on"),
     LEFT.format(on="logins.username = accounts.username", when="SUBSTR(logged_at, 1, 10) > left_on")),
    ("patches", MISSING.format(on=PAIR, severity="LOWER(severity)"), MISSING.format(on=PAIR, severity="severity")),
    ("patches", MISSING.format(on=PAIR, severity="LOWER(severity)"), MISSING.format(on="", severity="LOWER(severity)")),
], ids=["hours counted per catch", "comma left in", "no time window", "guess: capitals", "login before leaving", "left: capitals", "severity capitals", "half an ON"])
def test_usual_mistake_is_caught(db, right, wrong):
    assert differs(db, right, wrong)


def either(monkeypatch, tmp_path, a: str, b: str):
    files = {"a": a, "b": b}
    for name, text in files.items():
        (tmp_path / name).write_text(text)
    monkeypatch.setattr(helpers, "STRICT", False)
    monkeypatch.setattr(helpers, "learner", lambda rel: tmp_path / rel)
    monkeypatch.setattr(helpers, "has_fillmein", lambda rel: "FILLMEIN" in (tmp_path / rel).read_text())
    notes = []

    def grade(rel):
        assert files[rel] == "right", f"{rel} is {files[rel]}"

    helpers.either(notes.append, grade, "a", "b")
    return notes


def test_one_version_is_enough(monkeypatch, tmp_path):
    assert either(monkeypatch, tmp_path, "right", "FILLMEIN") == ["version A is right"]
    assert either(monkeypatch, tmp_path, "wrong", "right") == ["version B is right"]
    assert either(monkeypatch, tmp_path, "FILLMEIN", "right") == ["version B is right"]
    assert either(monkeypatch, tmp_path, "right", "wrong") == ["version A is right"]


def test_the_version_in_progress_is_the_one_explained(monkeypatch, tmp_path):
    with pytest.raises(AssertionError, match="a is wrong"):
        either(monkeypatch, tmp_path, "wrong", "FILLMEIN")
    with pytest.raises(AssertionError, match="b is bad"):
        either(monkeypatch, tmp_path, "wrong", "bad")
