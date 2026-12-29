# G11: Project: the patch inventory

[README](../../../README.md) › [Courses](../../README.md) › [trackG](../README.md) › **G11: project: the patch inventory**

**Time:** 60–120 min · **Before you start:** [G10: the login audit](../G10_login_audit/README.md)

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From G10: how can a query compare rows of a table with other rows of the same table?
   <details><summary>Answer</summary>Join the table with itself, and give each copy its own name with <code>AS</code>.</details>
2. From G4: what happens when you join two tables without an `ON`?
   <details><summary>Answer</summary>Every row is paired with every row of the other table. In this lesson, that's exactly what you want.</details>
3. From 0c: where is it safe to get a program from, and where isn't it?
   <details><summary>Answer</summary>From the maker's own website or an app store. Not from a link in an unexpected email or a pop-up. An update is a program too, so the same goes for patches.</details>

## You will be able to
- find what *should* be there but isn't
- compare groups of different sizes fairly
- turn a table into a to-do list for the IT team

## New words
- **[patch](../../course0-computerFoundations/GLOSSARY.md#patch)**: an update that fixes a problem in a program, often a security hole.
- **[CROSS JOIN](../../course0-computerFoundations/GLOSSARY.md#cross-join)**: pair every row of one table with every row of another.

## The assignment

A **patch** closes a hole in a program. Once it's released, attackers can read what it fixes, and look for computers that don't have it yet. So every security team keeps asking: *which computers miss which patches?*

**1. The table only shows what's there.** `installed` has one row per patch that *is* on a computer. A missing patch has no row, so no `WHERE` can find it. You first need the list of what *should* be there:

![A grid of 3 computers and 2 patches: six boxes that should be filled, five are, and PC-2 with the mail patch is empty](cross-join.svg)

In words: with 3 computers and 2 patches there should be 6 rows. The grid shows 5 of them; the empty box, the mail fix on PC-2, is the one to find.

**2. New: `CROSS JOIN` makes that list.** It pairs every computer with every patch. In G4 that was an accident; here it's the plan. After that it's G5: `LEFT JOIN` what's installed, and keep the empty ones.

```mermaid
flowchart LR
    C["computers"] --> X["CROSS JOIN<br>every pair:<br>what should be there"]
    P["patches"] --> X
    X --> L["LEFT JOIN installed<br>what is there"]
    L --> W["WHERE ... IS NULL<br>the gaps"]
```

In words: make every computer + patch pair, attach the installed row where there is one, and keep the pairs without one.

The `LEFT JOIN` needs **two** conditions, because a row in `installed` belongs to one computer *and* one patch:
`ON installed.computer_id = computers.id AND installed.patch_id = patches.id`.

**3. Compare fairly.** A department with 40 computers misses more patches than one with 3, just because it's bigger. So divide: missing patches **per computer**.
Both counts are whole numbers, so multiply by `1.0` first, or `3 / 2` gives `1` (G7).

**4. "Today".** Your answers have to stay the same tomorrow, so the task pretends that today is 2026-12-01. In real life you'd write `julianday('now')`.

## More examples

Optional: other questions about the same tables. Use `py sql.py G11 "..."`.

**1. Count before you search.** How many rows *should* the Support department have in `installed`, and how many does it have?

```sql
SELECT COUNT(*) AS should_be
FROM computers
CROSS JOIN patches
WHERE department = 'Support';
```

```text
  should_be
  ---------
         18
  (1 row)
```

```sql
SELECT COUNT(*) AS there
FROM installed
JOIN computers ON installed.computer_id = computers.id
WHERE department = 'Support';
```

```text
  there
  -----
     11
  (1 row)
```

7 are missing. Now you know how long the list of gaps has to be, before you write the harder query that names them. If your list has 12 rows, look for the mistake first.

**2. The half `ON`.** One computer, PC-205, and the patches it should have. With both conditions after `ON`, that's 6 rows, one for each patch. With only the first one:

```sql
SELECT COUNT(*) AS row_count
FROM computers
CROSS JOIN patches
LEFT JOIN installed ON installed.computer_id = computers.id
WHERE computers.name = 'PC-205';
```

```text
  row_count
  ---------
         30
  (1 row)
```

Each of the 6 patches was paired with all 5 rows that this computer has in `installed`, whatever patch they're about. And no pair is empty any more, so the missing patch would never show up.

**3. An average that hides the worst.** How many days did it take to install each normal patch?

```sql
SELECT patches.name, COUNT(*) AS installs, ROUND(AVG(julianday(installed_on) - julianday(released)), 1) AS days
FROM installed
JOIN patches ON installed.patch_id = patches.id
WHERE LOWER(severity) = 'normal'
GROUP BY patches.id
ORDER BY patches.name;
```

```text
  name               | installs | days
  -------------------+----------+-----
  browser fix        |       10 |  8.5
  network driver fix |       10 |  9.2
  printing fix       |       12 |  7.5
  (3 rows)
```

About a week, that sounds good. But an average only knows the rows that are there. There are 13 computers, and the browser fix is on 10 of them. The other three are still waiting, and nobody counted their days. So always show the number of rows next to an average.

**4. Now you.** Two teams, made up. Team A misses 12 patches on 40 computers. Team B misses 4 patches on 5 computers. Which team needs help first? And what's wrong with the first column?

```sql
SELECT 12 / 40 AS a_try, 1.0 * 12 / 40 AS team_a, 1.0 * 4 / 5 AS team_b;
```

<details><summary>Answer</summary>

```text
  a_try | team_a | team_b
  ------+--------+-------
      0 |    0.3 |    0.8
  (1 row)
```

Team B: it misses 0.8 patches per computer, team A only 0.3. By the totals, 12 against 4, you'd have gone to the wrong team. The first column is a whole number divided by a whole number, so its decimals are gone, and 0 looks like "everything is fine".

</details>

## Try it

```powershell
py sql.py G11 --tables
py sql.py G11 "SELECT computers.name, patches.name FROM computers CROSS JOIN patches"
```

13 computers × 6 patches = 78 rows: that's the "should be there" list.

## Your turn

Open each file in this folder. The task is at the top; replace every `FILLMEIN` (it can stand for one word or for several lines), and save.

1. [`1_missing.sql`](1_missing.sql)
2. [`2_overdue.sql`](2_overdue.sql)
3. [`3_departments.sql`](3_departments.sql)
4. [`4_nobody.sql`](4_nobody.sql)

See your results with `py sql.py G11` (or only the first one: `py sql.py G11 1`). When they look right, check them: `py check.py G11`.

The grader also tries your query on *other* data, so typing in the values you see won't work.

## Common errors
| You see | It means | Fix |
|---|---|---|
| 0 rows | `severity = 'critical'` misses `Critical` and `CRITICAL`, or `= NULL` | `LOWER(severity) = 'critical'`, and `IS NULL` |
| far too many rows | one of the two conditions after `ON` is missing | match the computer *and* the patch |
| per computer is 0 or 1, without decimals | whole number / whole number | `1.0 * ... / ...` |
| a patch is overdue by a negative number | it still has time | keep only the ones released more than 14 days ago |

## Quick quiz

Use your four results to answer the questions in [`quiz.txt`](quiz.txt). Save, then check: `py check.py G11`.

## Stop point
✅ Good place to stop, or carry on with [G12: the assessment](../G12_assessment/README.md).

## Optional challenge
Write the to-do list for tomorrow: which 3 computers would you patch first, and why? Use overdue days, the department and whether there's an owner. Show it to your mentor. (Not graded.)

---
← [G10: project: the login audit](../G10_login_audit/README.md) · Next: **[G12: the assessment →](../G12_assessment/README.md)**
