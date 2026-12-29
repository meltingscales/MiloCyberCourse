# G3: Counting and grouping

[README](../../../README.md) › [Courses](../../README.md) › [trackG](../README.md) › **G3: counting and grouping**

**Time:** 40–60 min · **Before you start:** [G2: choosing and sorting rows](../G2_where_order/README.md)

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From G2: how do you find rows where `owner_id` is missing?
   <details><summary>Answer</summary><code>WHERE owner_id IS NULL</code>. <code>= NULL</code> never matches.</details>
2. From G1: what is one row in the table `tickets`?
   <details><summary>Answer</summary>One ticket. Each column is one fact about it.</details>
3. From 0d: why might you count processes per program name?
   <details><summary>Answer</summary>Many processes can belong to one program, and an unusual name or number stands out. Counting per group is this lesson.</details>

## You will be able to
- count rows and add up a column
- get one result row per group
- filter groups with `HAVING`

## New words
- **[GROUP BY](../../course0-computerFoundations/GLOSSARY.md#group-by)**: put rows with the same value together, to get one result row per group.

## The idea

**1. Functions that squeeze many rows into one number.**

| Function | Gives |
|---|---|
| `COUNT(*)` | how many rows |
| `SUM(hours)` | the total |
| `AVG(hours)` | the average |
| `MIN(hours)`, `MAX(hours)` | the smallest, the largest |

`SELECT COUNT(*), SUM(hours) FROM tickets;` gives **one** row about all tickets together. To count only some rows, add a `WHERE`.

**2. `GROUP BY` does that per group.** "How many tickets *per priority*?" becomes:

```sql
SELECT priority, COUNT(*) AS how_many
FROM tickets
GROUP BY priority;
```

![Six rows sorted into three piles by priority; each pile becomes one result row with its count](group-by.svg)

In words: the rows are sorted into piles, one pile per priority. Then each pile becomes one row, with the priority and the number of tickets in it.

`AS how_many` gives the column a name of your choice. You can use that name in `ORDER BY how_many DESC`.
If you know Excel, this is a pivot table: the `GROUP BY` column goes in "Rows", `COUNT` or `SUM` in "Values".

**3. `WHERE` filters rows, `HAVING` filters groups.** `WHERE` runs *before* the piles are made, so it can't know a pile's total. `HAVING` runs *after*:

```mermaid
flowchart LR
    F["FROM<br>all rows"] --> W["WHERE<br>keep some rows"] --> G["GROUP BY<br>make piles"] --> H["HAVING<br>keep some piles"] --> S["SELECT<br>one row per pile"] --> O["ORDER BY<br>sort"]
```

In words: the database takes the rows, drops the ones that fail `WHERE`, makes piles, drops the piles that fail `HAVING`, makes one row per pile, and sorts them last.

```sql
SELECT priority, COUNT(*)
FROM tickets
WHERE category = 'network'       -- only network tickets
GROUP BY priority
HAVING COUNT(*) > 2;             -- only priorities with more than 2 of them
```

## More examples

More piles, if you want them. Try them with `py sql.py G3 "..."`.

**1. One row about some of the rows.** How many computers still have Windows 10, and how much space is free on them, at least and at most?

```sql
SELECT COUNT(*) AS computers, MIN(disk_free_gb) AS least, MAX(disk_free_gb) AS most
FROM computers
WHERE os = 'Windows 10';
```

```text
  computers | least | most
  ----------+-------+-----
          4 |    20 |  120
  (1 row)
```

There's no `GROUP BY`, so it's one row. The `WHERE` did its work before the counting.

**2. The same number in `WHERE` and in `HAVING`.** The two queries look alike, but they answer different questions. First: how many *long tickets* does each priority have?

```sql
SELECT priority, COUNT(*) AS how_many
FROM tickets
WHERE hours > 2
GROUP BY priority;
```

```text
  priority | how_many
  ---------+---------
  high     |        1
  low      |        1
  medium   |        8
  (3 rows)
```

And now: which priorities had at least one long ticket, and how many tickets, *long or short*, do they have?

```sql
SELECT priority, COUNT(*) AS how_many
FROM tickets
GROUP BY priority
HAVING MAX(hours) > 2;
```

```text
  priority | how_many
  ---------+---------
  high     |        4
  low      |        1
  medium   |       25
  (3 rows)
```

In the first, the short tickets never got into a pile. In the second, all of them are in the piles, and the question is asked about each finished pile.

**3. The computer that keeps getting infected.** One malware ticket is bad luck. Two on the same computer means that somebody should look closer:

```sql
SELECT computer_id, COUNT(*) AS infections, SUM(hours) AS total_hours
FROM tickets
WHERE category = 'malware'
GROUP BY computer_id
HAVING COUNT(*) >= 2;
```

```text
  computer_id | infections | total_hours
  ------------+------------+------------
           13 |          2 |         4.5
  (1 row)
```

Perhaps the first cleaning missed something, or the person got the same bad file again. The query can't say which.

**4. Now you.** There are five categories of tickets, and only one ticket has a low priority. How many rows does this give? One, or five with four zeros?

```sql
SELECT category, COUNT(*) AS low_ones
FROM tickets
WHERE priority = 'low'
GROUP BY category;
```

<details><summary>Answer</summary>

```text
  category | low_ones
  ---------+---------
  password |        1
  (1 row)
```

One. `WHERE` left only one row, so there's only one pile. A category without low tickets has no pile, and so no 0 either. Keep that in mind when you read a report: "not in the list" can mean zero. (G5 shows how to get the zeros.)

</details>

## Try it

```powershell
py sql.py G3 "SELECT priority, COUNT(*) AS how_many FROM tickets GROUP BY priority"
py sql.py G3 "SELECT os, AVG(disk_free_gb) FROM computers GROUP BY os"
```

## Your turn

Open each file in this folder. The task is at the top; replace every `FILLMEIN` (it can stand for one word or for several lines), and save.

1. [`1_totals.sql`](1_totals.sql)
2. [`2_per_category.sql`](2_per_category.sql)
3. [`3_time_eaters.sql`](3_time_eaters.sql)

See your results with `py sql.py G3` (or only the first one: `py sql.py G3 1`). When they look right, check them: `py check.py G3`.

The grader also tries your query on *other* data, so typing in the values you see won't work.

## Common errors
| You see | It means | Fix |
|---|---|---|
| only 1 row, when you wanted one per category | there's no `GROUP BY` | add `GROUP BY category` |
| `misuse of aggregate` | `SUM` or `COUNT` in a `WHERE` | move that condition to `HAVING`, after `GROUP BY` |
| a group with exactly 10 is there, or missing | `>=` is not the same as `>` | "more than 10" is `> 10` |

## Quick quiz

Close the lesson in your mind, and answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check: `py check.py G3`.

## Stop point
✅ Good place to stop, or carry on with [G4: joining tables](../G4_join/README.md).

## Optional challenge
Which day had the most tickets? `SUBSTR(opened, 1, 10)` cuts the day out of `opened` (G6 explains it), and you can group by it. (Not graded.)

---
← [G2: choosing and sorting rows](../G2_where_order/README.md) · Next: **[G4: joining tables →](../G4_join/README.md)**
