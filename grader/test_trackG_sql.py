"""trackG-sql: asking questions of a database.

Each query runs on the shipped practice database and on made-up variants (trackg_data.py), and its rows are compared with the reference
query's. Column names don't matter; the order of the rows only matters when the task asks for one.
"""
import pytest

import sqlrun
import trackg_data as data
from helpers import GRADED, STRICT, check_answers, has_fillmein, learner, read_text_any, reference

C = "trackG-sql"
P = f"courses/{C}"
SEEDS = range(6)  # 0 is the shipped data


def same(mine, ref) -> bool:
    """Equal values. Decimals may be off by a rounding: forgetting ROUND isn't what these lessons are about."""
    if isinstance(mine, (int, float)) and isinstance(ref, (int, float)):
        return abs(mine - ref) <= (0.051 if isinstance(ref, float) else 0)
    return type(mine) is type(ref) and mine == ref


def same_row(mine: tuple, ref: tuple) -> bool:
    return len(mine) == len(ref) and all(map(same, mine, ref))


def compare(mine: list[tuple], ref: list[tuple], ordered: bool) -> str | None:
    """What's wrong, or None. Never shows a row the learner didn't find."""
    if mine and len(mine[0]) != len(ref[0]):
        return f"your result has {len(mine[0])} column(s), the task asks for {len(ref[0])}"
    left, extra = list(ref), []
    for row in mine:
        match = next((r for r in left if same_row(row, r)), None)
        left.remove(match) if match else extra.append(row)
    if extra:
        return f"{len(mine)} row(s), expected {len(ref)}; this one shouldn't be there, or has a wrong value: {extra[0]}"
    if left:
        return f"{len(mine)} row(s), expected {len(ref)}: some are missing"
    if ordered and not all(map(same_row, mine, ref)):
        return "the right rows, but in the wrong order: check ORDER BY"
    return None


def check(folder: str, name: str, db: str = "helpdesk", ordered: bool = False):
    rel = f"{P}/{folder}/{name}.sql"
    query, ref_query = read_text_any(learner(rel)), read_text_any(reference(rel))
    for seed in SEEDS:
        script = data.build(db, seed)
        _, ref = sqlrun.run(sqlrun.open_db(script), ref_query)
        try:
            _, mine = sqlrun.run(sqlrun.open_db(script), query)
        except sqlrun.SqlProblem as problem:
            pytest.fail(f"{name}.sql: {problem}", pytrace=False)
        wrong = compare(mine, ref, ordered)
        if wrong and seed:
            wrong = f"right for the practice data, but not when the data changes (did you type in a value you saw?): {wrong}"
        assert not wrong, f"{name}.sql: {wrong}"


# ---------- G1 ----------
@pytest.mark.item(C, "G1", "tables and SELECT", files=[f"{P}/G1_select/1_people.sql"])
def test_G1_1_people():
    check("G1_select", "1_people")


@pytest.mark.item(C, "G1", "tables and SELECT", files=[f"{P}/G1_select/2_first_computers.sql"])
def test_G1_2_first_computers():
    check("G1_select", "2_first_computers")


@pytest.mark.item(C, "G1", "tables and SELECT", files=[f"{P}/G1_select/3_teams.sql"])
def test_G1_3_teams():
    check("G1_select", "3_teams")


@pytest.mark.item(C, "G1", "tables and SELECT", files=[f"{P}/G1_select/quiz.txt"])
def test_G1_quiz(note):
    note(f"{check_answers(f'{P}/G1_select/quiz.txt')} answers correct")


# ---------- G2 ----------
@pytest.mark.item(C, "G2", "WHERE and ORDER BY", files=[f"{P}/G2_where_order/1_low_disk.sql"])
def test_G2_1_low_disk():
    check("G2_where_order", "1_low_disk")


@pytest.mark.item(C, "G2", "WHERE and ORDER BY", files=[f"{P}/G2_where_order/2_high_priority.sql"])
def test_G2_2_high_priority():
    check("G2_where_order", "2_high_priority", ordered=True)


@pytest.mark.item(C, "G2", "WHERE and ORDER BY", files=[f"{P}/G2_where_order/3_no_owner.sql"])
def test_G2_3_no_owner():
    check("G2_where_order", "3_no_owner")


@pytest.mark.item(C, "G2", "WHERE and ORDER BY", files=[f"{P}/G2_where_order/quiz.txt"])
def test_G2_quiz(note):
    note(f"{check_answers(f'{P}/G2_where_order/quiz.txt')} answers correct")


# ---------- G3 ----------
@pytest.mark.item(C, "G3", "counting and GROUP BY", files=[f"{P}/G3_group/1_totals.sql"])
def test_G3_1_totals():
    check("G3_group", "1_totals")


@pytest.mark.item(C, "G3", "counting and GROUP BY", files=[f"{P}/G3_group/2_per_category.sql"])
def test_G3_2_per_category():
    check("G3_group", "2_per_category", ordered=True)


@pytest.mark.item(C, "G3", "counting and GROUP BY", files=[f"{P}/G3_group/3_time_eaters.sql"])
def test_G3_3_time_eaters():
    check("G3_group", "3_time_eaters")


@pytest.mark.item(C, "G3", "counting and GROUP BY", files=[f"{P}/G3_group/quiz.txt"])
def test_G3_quiz(note):
    note(f"{check_answers(f'{P}/G3_group/quiz.txt')} answers correct")


# ---------- G4 ----------
@pytest.mark.item(C, "G4", "JOIN", files=[f"{P}/G4_join/1_owners.sql"])
def test_G4_1_owners():
    check("G4_join", "1_owners")


@pytest.mark.item(C, "G4", "JOIN", files=[f"{P}/G4_join/2_ticket_computers.sql"])
def test_G4_2_ticket_computers():
    check("G4_join", "2_ticket_computers")


@pytest.mark.item(C, "G4", "JOIN", files=[f"{P}/G4_join/3_team_hours.sql"])
def test_G4_3_team_hours():
    check("G4_join", "3_team_hours")


@pytest.mark.item(C, "G4", "JOIN", files=[f"{P}/G4_join/quiz.txt"])
def test_G4_quiz(note):
    note(f"{check_answers(f'{P}/G4_join/quiz.txt')} answers correct")


# ---------- G5 ----------
@pytest.mark.item(C, "G5", "LEFT JOIN", files=[f"{P}/G5_left_join/1_all_computers.sql"])
def test_G5_1_all_computers():
    check("G5_left_join", "1_all_computers")


@pytest.mark.item(C, "G5", "LEFT JOIN", files=[f"{P}/G5_left_join/2_no_computer.sql"])
def test_G5_2_no_computer():
    check("G5_left_join", "2_no_computer")


@pytest.mark.item(C, "G5", "LEFT JOIN", files=[f"{P}/G5_left_join/3_tickets_per_computer.sql"])
def test_G5_3_tickets_per_computer():
    check("G5_left_join", "3_tickets_per_computer")


@pytest.mark.item(C, "G5", "LEFT JOIN", files=[f"{P}/G5_left_join/quiz.txt"])
def test_G5_quiz(note):
    note(f"{check_answers(f'{P}/G5_left_join/quiz.txt')} answers correct")


# ---------- G6 ----------
@pytest.mark.item(C, "G6", "cleaning up text", files=[f"{P}/G6_text/1_clean_teams.sql"])
def test_G6_1_clean_teams():
    check("G6_text", "1_clean_teams")


@pytest.mark.item(C, "G6", "cleaning up text", files=[f"{P}/G6_text/2_password_tickets.sql"])
def test_G6_2_password_tickets():
    check("G6_text", "2_password_tickets")


@pytest.mark.item(C, "G6", "cleaning up text", files=[f"{P}/G6_text/3_domains.sql"])
def test_G6_3_domains():
    check("G6_text", "3_domains")


@pytest.mark.item(C, "G6", "cleaning up text", files=[f"{P}/G6_text/quiz.txt"])
def test_G6_quiz(note):
    note(f"{check_answers(f'{P}/G6_text/quiz.txt')} answers correct")


# ---------- G7 ----------
@pytest.mark.item(C, "G7", "casts and dates", files=[f"{P}/G7_casts/1_longest_first.sql"])
def test_G7_1_longest_first():
    check("G7_casts", "1_longest_first", ordered=True)


@pytest.mark.item(C, "G7", "casts and dates", files=[f"{P}/G7_casts/2_total_cost.sql"])
def test_G7_2_total_cost():
    check("G7_casts", "2_total_cost")


@pytest.mark.item(C, "G7", "casts and dates", files=[f"{P}/G7_casts/3_hours_open.sql"])
def test_G7_3_hours_open():
    check("G7_casts", "3_hours_open")


@pytest.mark.item(C, "G7", "casts and dates", files=[f"{P}/G7_casts/quiz.txt"])
def test_G7_quiz(note):
    note(f"{check_answers(f'{P}/G7_casts/quiz.txt')} answers correct")


# ---------- G8 ----------
@pytest.mark.item(C, "G8", "project: auto shop", files=[f"{P}/G8_auto_shop/1_wait_times.sql"])
def test_G8_1_wait_times():
    check("G8_auto_shop", "1_wait_times", "shop", ordered=True)


@pytest.mark.item(C, "G8", "project: auto shop", files=[f"{P}/G8_auto_shop/2_profit.sql"])
def test_G8_2_profit():
    check("G8_auto_shop", "2_profit", "shop", ordered=True)


@pytest.mark.item(C, "G8", "project: auto shop", files=[f"{P}/G8_auto_shop/3_busiest.sql"])
def test_G8_3_busiest():
    check("G8_auto_shop", "3_busiest", "shop", ordered=True)


@pytest.mark.item(C, "G8", "project: auto shop", files=[f"{P}/G8_auto_shop/4_unpaid.sql"])
def test_G8_4_unpaid():
    check("G8_auto_shop", "4_unpaid", "shop", ordered=True)


@pytest.mark.item(C, "G8", "project: auto shop", files=[f"{P}/G8_auto_shop/quiz.txt"])
def test_G8_quiz(note):
    note(f"{check_answers(f'{P}/G8_auto_shop/quiz.txt')} answers correct")


# ---------- G9 ----------
@pytest.mark.item(C, "G9", "project: fishery yields", files=[f"{P}/G9_fishery/1_yields.sql"])
def test_G9_1_yields():
    check("G9_fishery", "1_yields", "fishery", ordered=True)


@pytest.mark.item(C, "G9", "project: fishery yields", files=[f"{P}/G9_fishery/2_quota.sql"])
def test_G9_2_quota():
    check("G9_fishery", "2_quota", "fishery", ordered=True)


@pytest.mark.item(C, "G9", "project: fishery yields", files=[f"{P}/G9_fishery/3_per_hour.sql"])
def test_G9_3_per_hour():
    check("G9_fishery", "3_per_hour", "fishery", ordered=True)


@pytest.mark.item(C, "G9", "project: fishery yields", files=[f"{P}/G9_fishery/4_no_report.sql"])
def test_G9_4_no_report():
    check("G9_fishery", "4_no_report", "fishery", ordered=True)


@pytest.mark.item(C, "G9", "project: fishery yields", files=[f"{P}/G9_fishery/quiz.txt"])
def test_G9_quiz(note):
    note(f"{check_answers(f'{P}/G9_fishery/quiz.txt')} answers correct")



# ---------- G10 ----------
@pytest.mark.item(C, "G10", "project: login audit", files=[f"{P}/G10_login_audit/1_most_failed.sql"])
def test_G10_1_most_failed():
    check("G10_login_audit", "1_most_failed", "logins", ordered=True)


@pytest.mark.item(C, "G10", "project: login audit", files=[f"{P}/G10_login_audit/2_guessed.sql"])
def test_G10_2_guessed():
    check("G10_login_audit", "2_guessed", "logins")


@pytest.mark.item(C, "G10", "project: login audit", files=[f"{P}/G10_login_audit/3_left.sql"])
def test_G10_3_left():
    check("G10_login_audit", "3_left", "logins")


@pytest.mark.item(C, "G10", "project: login audit", files=[f"{P}/G10_login_audit/4_one_source.sql"])
def test_G10_4_one_source():
    check("G10_login_audit", "4_one_source", "logins", ordered=True)


@pytest.mark.item(C, "G10", "project: login audit", files=[f"{P}/G10_login_audit/quiz.txt"])
def test_G10_quiz(note):
    note(f"{check_answers(f'{P}/G10_login_audit/quiz.txt')} answers correct")



# ---------- G11 ----------
@pytest.mark.item(C, "G11", "project: patch inventory", files=[f"{P}/G11_patches/1_missing.sql"])
def test_G11_1_missing():
    check("G11_patches", "1_missing", "patches")


@pytest.mark.item(C, "G11", "project: patch inventory", files=[f"{P}/G11_patches/2_overdue.sql"])
def test_G11_2_overdue():
    check("G11_patches", "2_overdue", "patches", ordered=True)


@pytest.mark.item(C, "G11", "project: patch inventory", files=[f"{P}/G11_patches/3_departments.sql"])
def test_G11_3_departments():
    check("G11_patches", "3_departments", "patches", ordered=True)


@pytest.mark.item(C, "G11", "project: patch inventory", files=[f"{P}/G11_patches/4_nobody.sql"])
def test_G11_4_nobody():
    check("G11_patches", "4_nobody", "patches", ordered=True)


@pytest.mark.item(C, "G11", "project: patch inventory", files=[f"{P}/G11_patches/quiz.txt"])
def test_G11_quiz(note):
    note(f"{check_answers(f'{P}/G11_patches/quiz.txt')} answers correct")



# ---------- G12: the assessment ----------
# Every part has a version A and a version B (for a retake). One of them is enough.
A12 = f"{P}/G12_assessment"
PARTS = [("a1_long_books", "b1_new_members", True, "G1, G2"), ("a2_big_genres", "b2_big_cities", False, "G3"),
         ("a3_loans_per_genre", "b3_loans_per_city", False, "G4"), ("a4_never_borrowed", "b4_dusty_books", False, "G5"),
         ("a5_fines_per_member", "b5_lost_books", False, "G6, G7"), ("a6_reading_time", "b6_long_loans", True, "G4, G7")]


def either(note, grade, a: str, b: str):
    """Pass when version A or version B is right. B only counts once it's finished; then its problem is the one shown."""
    if STRICT:  # the reference: both must be right
        grade(a)
        return grade(b)
    versions = [("A", a)] if has_fillmein(b) or not learner(b).exists() else [("B", b), ("A", a)]
    problem = None
    for version, rel in versions:
        try:
            grade(rel)
            return note(f"version {version} is right")
        except (AssertionError, pytest.fail.Exception) as err:
            problem = problem or err
    raise problem


@pytest.mark.parametrize("a, b, ordered, lessons", [
    pytest.param(a, b, ordered, lessons, id=a.split("_")[0][1:], marks=pytest.mark.item(
        C, "G12", "assessment", files=[f"{A12}/{a}.sql"], retake=[f"{A12}/{b}.sql"])) for a, b, ordered, lessons in PARTS])
def test_G12_query(note, a, b, ordered, lessons):
    def grade(rel):
        try:
            check("G12_assessment", rel.split("/")[-1].removesuffix(".sql"), "library", ordered)
        except (AssertionError, pytest.fail.Exception) as err:
            pytest.fail(("" if has_fillmein(rel) else f"Worth rereading: {lessons}. ") + str(err), pytrace=False)
    either(note, grade, f"{A12}/{a}.sql", f"{A12}/{b}.sql")


@pytest.mark.item(C, "G12", "assessment", files=[f"{A12}/quiz_a.txt"], retake=[f"{A12}/quiz_b.txt"])
def test_G12_quiz(note):
    def grade(rel):
        try:
            check_answers(rel)
        except AssertionError as err:
            lessons = dict.fromkeys(a.hint.split(":")[0] for a in GRADED[rel] if a.status == "wrong")
            pytest.fail((f"Worth rereading: {', '.join(lessons)}. " if lessons else "") + str(err), pytrace=False)
    either(note, grade, f"{A12}/quiz_a.txt", f"{A12}/quiz_b.txt")
