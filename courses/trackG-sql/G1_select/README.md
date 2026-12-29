# G1: Tables and SELECT

[README](../../../README.md) › [Courses](../../README.md) › [trackG](../README.md) › **G1: tables and SELECT**

**Time:** 30–45 min · **Before you start:** [course1: the terminal](../../course1-terminal/README.md)

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 1a: in `py sql.py G1`, which part is the command and which are the arguments?
   <details><summary>Answer</summary><code>py</code> is the command; <code>sql.py</code> and <code>G1</code> are its arguments.</details>
2. From 1e: why do you run `py sql.py G1` from the main course folder?
   <details><summary>Answer</summary>The shell looks for <code>sql.py</code> in the current folder, and that's where it is.</details>
3. From 0c: your bank's list of customers is in a database on the bank's server. Is that local or remote for you?
   <details><summary>Answer</summary>Remote: it's on another computer, and your app or browser only shows you a part of it.</details>

## You will be able to
- say what a table, a row and a column are
- read chosen columns from a table with `SELECT` and `FROM`
- keep the first few rows, and remove repeats

## New words
- **[database](../../course0-computerFoundations/GLOSSARY.md#database)**: an organized collection of tables that programs can search quickly.
- **[table, row and column](../../course0-computerFoundations/GLOSSARY.md#table-row-and-column)**: a table is like one spreadsheet sheet: a row is one thing, a column is one fact about every thing.
- **[SQL](../../course0-computerFoundations/GLOSSARY.md#sql)**: the language for asking a database questions. One question is a **query**.

## The idea

**1. A database is a set of tables.** You know spreadsheets, so you know most of this already. One table holds one kind of thing.
Every **row** is one of those things, and every **column** is one fact about it. This track uses a small, made-up helpdesk database:

```mermaid
flowchart LR
    subgraph D["helpdesk database"]
        P["people<br>id, name, team, email"]
        C["computers<br>id, name, os, disk_free_gb, owner_id"]
        K["tickets<br>id, computer_id, category, priority, hours, opened"]
    end
```

In words: the database has a table of people, a table of computers and a table of helpdesk tickets. Under each name are its columns.
(There's a fourth, messy one, `old_tickets`, for lessons G6 and G7.)

The difference with a spreadsheet: you don't scroll and click. You *describe* the rows you want, and the database finds them, just as fast in a million rows.
Nearly every website, app and security tool keeps its data this way.

**2. `SELECT` says which columns, `FROM` says which table.**

```sql
SELECT name, os
FROM computers;
```

![SELECT keeps two columns of the table; every row stays](select-columns.svg)

In words: the query keeps the columns `name` and `os` and leaves out the others. Every row is still there.

* Put a comma *between* columns, but not after the last one. The columns come out in the order you write them.
* `SELECT *` means "every column". It's handy for a first look.
* A `;` ends the query. Lines starting with `--` are notes for people; SQL skips them.
* Capital letters don't matter for `SELECT` and `FROM`. People write them big so they stand out.

**3. Two extras.** `LIMIT 3` at the end keeps only the first 3 rows. `SELECT DISTINCT os FROM computers` shows each *different* value once.

## More examples

These are optional. To try one, put it between the double quotes of `py sql.py G1 "..."`. (That works with several lines, too.)

**1. You choose the order of the columns.** In the table `tickets`, `id` is the first column and `priority` the fourth. That doesn't matter:

```sql
SELECT priority, id, opened
FROM tickets
LIMIT 3;
```

```text
  priority | id | opened
  ---------+----+-----------------
  medium   |  1 | 2026-11-02 13:30
  medium   |  2 | 2026-11-02 16:30
  medium   |  3 | 2026-11-02 19:00
  (3 rows)
```

**2. The comma that isn't there.** You want the id and the category of each ticket:

```sql
SELECT id category
FROM tickets
LIMIT 3;
```

```text
  category
  --------
         1
         2
         3
  (3 rows)
```

One column instead of two, and no error. Without the comma, SQL reads: "show `id`, and call it `category`". So look at the result before you trust it: are the columns the ones you asked for? With `SELECT id, category` they are.

**3. `DISTINCT` looks at the whole row.** With two columns, it shows each different *pair* once:

```sql
SELECT DISTINCT category, priority
FROM tickets;
```

```text
  category | priority
  ---------+---------
  password | medium
  network  | medium
  software | medium
  malware  | medium
  network  | high
  password | high
  printer  | medium
  password | low
  (8 rows)
```

`password` is there three times, and that's right: each time with another priority. A row is only left out if *everything* in it is a repeat.

**4. Now you.** The first five tickets have the priorities medium, medium, medium, medium, high. How many rows does this give?

```sql
SELECT DISTINCT priority
FROM tickets
LIMIT 2;
```

<details><summary>Answer</summary>

```text
  priority
  --------
  medium
  high
  (2 rows)
```

Two, and they're different. `LIMIT` stands at the end and works at the end: first the repeats go, and then the first two of the rest are kept.

</details>

## Try it

Look at the tables first, then try a query. Nothing can break: every query gets a fresh copy of the data.

```powershell
py sql.py G1 --tables
py sql.py G1 "SELECT * FROM people LIMIT 3"
```

The second one prints:

```
  id | name        | team    | email
  ---+-------------+---------+------------------------
   1 | Ana Patel   | IT      | ana.patel@example.com
   2 | Dev Sato    | Sales   | dev.sato@example.com
   3 | Grace Lopez | Support | grace.lopez@example.com
  (3 rows)
```

## Your turn

Open each file in this folder. The task is at the top; replace every `FILLMEIN` (it can stand for one word or for several lines), and save.

1. [`1_people.sql`](1_people.sql)
2. [`2_first_computers.sql`](2_first_computers.sql)
3. [`3_teams.sql`](3_teams.sql)

See your results with `py sql.py G1` (or only the first one: `py sql.py G1 1`). When they look right, check them: `py check.py G1`.

The grader also tries your query on *other* data, so typing in the values you see won't work.

## Common errors
| You see | It means | Fix |
|---|---|---|
| `no such column: nam` | a typo in a column name | check it with `--tables` |
| `SQL got confused at "FROM"` | usually a comma after the last column | remove that comma |
| `there's no table called person` | a typo in the table's name | the message lists the real names |

## Quick quiz

Close the lesson in your mind, and answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check: `py check.py G1`.

## Stop point
✅ Good place to stop, or carry on with [G2: choosing and sorting rows](../G2_where_order/README.md).

## Optional challenge
How many different operating systems (`os`) are there? One query, no counting by hand in a long list. (Not graded.)

---
← [trackG](../README.md) · Next: **[G2: choosing and sorting rows →](../G2_where_order/README.md)**
