# G2: Choosing and sorting rows

[README](../../../README.md) › [Courses](../../README.md) › [trackG](../README.md) › **G2: choosing and sorting rows**

**Time:** 30–45 min · **Before you start:** [G1: tables and SELECT](../G1_select/README.md)

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From G1: what do `SELECT` and `FROM` each decide?
   <details><summary>Answer</summary><code>SELECT</code>: which columns. <code>FROM</code>: which table.</details>
2. From G1: what does `DISTINCT` do?
   <details><summary>Answer</summary>It shows each different value once, without repeats.</details>
3. From 0f: what are the four kinds of problem behind most error messages?
   <details><summary>Answer</summary>Setup, folder, typo and permission. SQL errors are nearly always typos.</details>

## You will be able to
- keep only the rows that match a condition
- sort the result
- find rows where a value is missing

## New words
- **[NULL](../../course0-computerFoundations/GLOSSARY.md#null)**: the database's way of saying "no value here": unknown or missing.

## The idea

**1. `WHERE` keeps the rows that pass a test.** The database checks the condition for every row and keeps the ones where it's true:

```mermaid
flowchart LR
    T["every row of<br>computers"] --> W{"WHERE<br>disk_free_gb > 100 ?"}
    W -->|"true"| K["in the result"]
    W -->|"false"| X["left out"]
```

In words: each row goes through the test. If the test is true, the row is in your result; otherwise it's left out. The table itself never changes.

| Condition | Meaning |
|---|---|
| `disk_free_gb > 100` | more than 100 (also `<`, `>=`, `<=`) |
| `os = 'Windows 10'` | exactly this text. Text goes in **single** quotes, and capitals count |
| `os <> 'Windows 10'` | anything except this |
| `a AND b` | both must be true |
| `a OR b` | at least one must be true |

**2. `ORDER BY` sorts.** Smallest first is the default; add `DESC` ("descending") for biggest first. With two columns, the second one decides ties:

```sql
SELECT name, disk_free_gb
FROM computers
WHERE os = 'Windows 11'
ORDER BY disk_free_gb DESC, name;
```

The parts always go in this order: `SELECT`, `FROM`, `WHERE`, `ORDER BY`, `LIMIT`. Without `ORDER BY`, a database may give rows in any order.

**3. `NULL` means "no value", and it isn't equal to anything.** Some computers have no owner, so their `owner_id` is `NULL`.
`owner_id = NULL` never finds them: "is unknown the same as unknown?" has no yes or no. Ask it like this instead: `owner_id IS NULL`, or `IS NOT NULL`.

For a security team this matters: a computer nobody owns is a computer nobody updates.

## More examples

Skip these if you like. Each one is a query for `py sql.py G2 "..."`.

**1. Two conditions, two kinds of value.** Which malware tickets took more than one hour?

```sql
SELECT id, hours
FROM tickets
WHERE category = 'malware' AND hours > 1
ORDER BY hours DESC;
```

```text
  id | hours
  ---+------
  20 |   3.0
  26 |   1.5
  (2 rows)
```

The text has quotes, and the number has none. Tickets of exactly one hour aren't there: 1 isn't more than 1.

**2. `AND` goes before `OR`.** You want the printer and malware tickets that took 3 hours or more:

```sql
SELECT id, category, hours
FROM tickets
WHERE category = 'printer' OR category = 'malware' AND hours >= 3;
```

```text
  id | category | hours
  ---+----------+------
  10 | printer  |   2.0
  20 | malware  |   3.0
  (2 rows)
```

Why is there a printer ticket of 2 hours? SQL reads `AND` first, like × before + in a calculation: "malware with 3 hours or more, or any printer ticket". Brackets say what you mean:

```sql
SELECT id, category, hours
FROM tickets
WHERE (category = 'printer' OR category = 'malware') AND hours >= 3;
```

```text
  id | category | hours
  ---+----------+------
  20 | malware  |   3.0
  (1 row)
```

**3. The rows that disappear on both sides.** There are three computers with Windows 11. One belongs to person 5, and two have no owner. Which ones are *not* person 5's?

```sql
SELECT name, owner_id
FROM computers
WHERE os = 'Windows 11' AND owner_id <> 5;
```

```text
  name | owner_id
  -----+---------
  (0 rows)
```

None? "Is unknown different from 5?" has no yes or no either, so `<>` drops the `NULL` rows, just like `=` does. If you want them, ask for them: `(owner_id <> 5 OR owner_id IS NULL)`. In a security report, the forgotten computers are the ones you don't want to lose.

**4. Now you.** All these tickets took 3 hours. In which order will `high`, `medium` and `low` come?

```sql
SELECT DISTINCT priority
FROM tickets
WHERE hours = 3
ORDER BY priority;
```

<details><summary>Answer</summary>

```text
  priority
  --------
  high
  low
  medium
  (3 rows)
```

It's text, so it's sorted A to Z: h, l, m. SQL doesn't know that medium lies between low and high.

</details>

## Try it

```powershell
py sql.py G2 "SELECT name, os FROM computers WHERE os = 'Windows 10'"
py sql.py G2 "SELECT name, owner_id FROM computers WHERE owner_id = NULL"
```

The second one gives `(0 rows)`, and no error. That's the `NULL` trap from part 3.

## Your turn

Open each file in this folder. The task is at the top; replace every `FILLMEIN` (it can stand for one word or for several lines), and save.

1. [`1_low_disk.sql`](1_low_disk.sql)
2. [`2_high_priority.sql`](2_high_priority.sql)
3. [`3_no_owner.sql`](3_no_owner.sql)

See your results with `py sql.py G2` (or only the first one: `py sql.py G2 1`). When they look right, check them: `py check.py G2`.

The grader also tries your query on *other* data, so typing in the values you see won't work.

## Common errors
| You see | It means | Fix |
|---|---|---|
| `(0 rows)` when you expected some | the text doesn't match exactly, or you wrote `= NULL` | check capitals and spelling with `--tables`; use `IS NULL` |
| `no such column: high` | text without quotes looks like a column name | `'high'`, in single quotes |
| the right rows, in the wrong order | `DESC` is missing, or on the wrong column | `ORDER BY hours DESC, id`: `DESC` belongs to the column just before it |

## Quick quiz

Close the lesson in your mind, and answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check: `py check.py G2`.

## Stop point
✅ Good place to stop, or carry on with [G3: counting and grouping](../G3_group/README.md).

## Optional challenge
Which Windows computers have less than 20 GB free *and* an owner? (Hint: `AND`, twice.) (Not graded.)

---
← [G1: tables and SELECT](../G1_select/README.md) · Next: **[G3: counting and grouping →](../G3_group/README.md)**
