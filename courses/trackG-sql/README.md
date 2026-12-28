# trackG: SQL, asking questions of a database

[README](../../README.md) › [Courses](../README.md) › **trackG: SQL**

> **Later track (optional).** This one opens early: right after [course1](../course1-terminal/README.md). It needs no Python.
> Do it alongside the core path, or save it for later.

Behind almost every website, shop, bank and security tool is a database, and **[SQL](../course0-computerFoundations/GLOSSARY.md#sql)** is how you ask it questions:
which computers miss an update? Who logged in at night? Which jobs lose money? If you've ever filtered a spreadsheet or made a pivot table, you already think this way.

**Before you start:** [course1](../course1-terminal/README.md), especially [1a (commands and arguments)](../course1-terminal/1a_meet_the_terminal/README.md)
and [1e (running programs)](../course1-terminal/1e_run_programs/README.md).
**Total time:** about 10–17 hours, over several sessions.

## Setup

Nothing to install. Python comes with a small database called **SQLite**, and the course has a command that uses it. From the main course folder:

```powershell
py sql.py G1 --tables      # look at the tables of lesson G1
py sql.py G1               # run your queries for G1 and show the results
```

You can't break anything: every query gets a fresh copy of the practice data. All people, computers and cars in it are made up.

## The lessons

```mermaid
flowchart LR
    G1["G1<br>SELECT"] --> G2["G2<br>WHERE"] --> G3["G3<br>GROUP BY"] --> G4["G4<br>JOIN"] --> G5["G5<br>LEFT JOIN"] --> G6["G6<br>text"] --> G7["G7<br>casts, dates"] --> G8["G8<br>auto shop"] --> G9["G9<br>fishery"] --> G10["G10<br>login audit"] --> G11["G11<br>patches"] --> G12["G12<br>assessment"]
```

In words: do them in order. G1 to G7 each teach one part of SQL, G8 to G11 are projects that use all of it (and add one new trick each), and G12 checks what stuck.

| # | Lesson | You'll learn | Time |
|---|--------|--------------|------|
| G1 | [Tables and SELECT](G1_select/README.md) | `SELECT`, `FROM`, `LIMIT`, `DISTINCT` | 30–45 min |
| G2 | [Choosing and sorting rows](G2_where_order/README.md) | `WHERE`, `ORDER BY`, `NULL` | 30–45 min |
| G3 | [Counting and grouping](G3_group/README.md) | `COUNT`, `SUM`, `GROUP BY`, `HAVING` | 40–60 min |
| G4 | [Joining tables](G4_join/README.md) | keys, `JOIN`, three tables | 45–60 min |
| G5 | [Finding what's missing](G5_left_join/README.md) | `LEFT JOIN`, `COALESCE` | 40–60 min |
| G6 | [Cleaning up text](G6_text/README.md) | `TRIM`, `LIKE`, `SUBSTR` | 40–60 min |
| G7 | [Casts and dates](G7_casts/README.md) | `CAST`, rounding, time between dates | 40–60 min |
| G8 | [Project: the auto shop](G8_auto_shop/README.md) | wait times, profit, unpaid bills | 60–120 min |
| G9 | [Project: fishery yields](G9_fishery/README.md) | `WITH`, totals that come out too big, missing reports | 60–120 min |
| G10 | [Project: the login audit](G10_login_audit/README.md) | a table joined with itself, guessed passwords | 60–120 min |
| G11 | [Project: the patch inventory](G11_patches/README.md) | `CROSS JOIN`, what should be there but isn't | 60–120 min |
| G12 | [The assessment](G12_assessment/README.md) | 6 queries and 20 questions on a new database | 60–120 min |

## How it's graded

Each lesson has a few `.sql` files and a short `quiz.txt`. (The assessment has two versions of everything; one is enough.) Check them from the main course folder: `py check.py G1`.
The grader runs your query on the practice data and then on *other* made-up data, and compares the rows with the reference.
Column names don't matter, and the order of the rows only matters if the task asks for one.

**Mentor checkpoint (suggested):** after G8, explain your profit query line by line. After G12, talk about what was hard and what comes next.

## Connects to

* **[trackF (PowerShell)](../trackF-powershell/README.md):** F4 filters a spreadsheet and F5 groups one. `WHERE` and `GROUP BY` are the same ideas. F6 hunts for guessed passwords in a text log, G10 in a table.
* **course9 (data automation)** and the parked [course904](../course904-pythonExcel/README.md): grouping and joining tables in Python.
* **[course7 (practical security)](../course7-practicalSecurity/README.md):** security tools search their logs with SQL, or with a language very much like it.
* **trackD (web security):** SQL *injection* is an attack that sneaks extra SQL into someone else's query. It makes sense once you can write SQL yourself.
* The [concept map](../../docs/CONCEPT-MAP.md) shows every link between courses.
