# G5: Finding what's missing

[README](../../../README.md) › [Courses](../../README.md) › [trackG](../README.md) › **G5: finding what's missing**

**Time:** 40–60 min · **Before you start:** [G4: joining tables](../G4_join/README.md)

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From G4: a computer has no owner. Is it in the result of a plain `JOIN` with `people`?
   <details><summary>Answer</summary>No. A plain <code>JOIN</code> only keeps rows that have a match.</details>
2. From G2: how do you test for a missing value?
   <details><summary>Answer</summary><code>IS NULL</code></details>
3. From 0e: why does a security team want to know who owns every computer?
   <details><summary>Answer</summary>Someone has to be responsible for it: updates, access rights, and taking it back when that person leaves.</details>

## You will be able to
- keep rows without a match, with `LEFT JOIN`
- find what's missing
- show something readable instead of `NULL`

## New words
- **[LEFT JOIN](../../course0-computerFoundations/GLOSSARY.md#left-join)**: a join that keeps every row of the first table, with `NULL` where the second table has no match.

## The idea

**1. `LEFT JOIN` keeps every row of the first table.** The "left" table is the one after `FROM`. Where the second table has no match, its columns are filled with `NULL`:

![JOIN gives two rows and drops PC-102; LEFT JOIN gives three rows, with NULL as PC-102's owner](left-join.svg)

In words: with `JOIN`, the computer without an owner is missing from the result. With `LEFT JOIN` it's there, and the owner's name is `NULL`.

**2. So the gaps are easy to find.** Do a `LEFT JOIN`, then keep only the rows where the other side is empty:

```sql
SELECT computers.name
FROM computers
LEFT JOIN tickets ON tickets.computer_id = computers.id
WHERE tickets.id IS NULL;            -- computers that never had a ticket
```

"What's missing?" is one of the most useful questions in security: computers without updates, accounts without an owner, servers without a backup.

**3. `COALESCE` replaces `NULL`.** `COALESCE(people.name, 'nobody')` gives the first value that isn't `NULL`: the name if there is one, otherwise `nobody`.

**4. Counting with a `LEFT JOIN`: count the right thing.** A computer without tickets still has *one* row in the result, half empty. So:

```mermaid
flowchart LR
    R["PC-101, no tickets:<br>one row, tickets.id is NULL"] --> A["COUNT(*)<br>counts the row: 1"]
    R --> B["COUNT(tickets.id)<br>skips NULL: 0"]
```

In words: `COUNT(*)` counts rows, so it says 1, which is wrong here. `COUNT(tickets.id)` only counts rows where there really is a ticket, so it says 0.

## More examples

If one more round helps, try these with `py sql.py G5 "..."`.

**1. The lost ticket comes back.** In G4, a plain `JOIN` with `people` loses tickets about computers without an owner. Here are the malware tickets with a `LEFT JOIN`:

```sql
SELECT tickets.id, computers.name, people.name
FROM tickets
JOIN computers ON tickets.computer_id = computers.id
LEFT JOIN people ON computers.owner_id = people.id
WHERE category = 'malware'
ORDER BY tickets.id;
```

```text
  id | name   | name
  ---+--------+-----------
   4 | PC-105 | Liam Novak
  15 | PC-102 | NULL
  20 | PC-113 | Finn Berg
  26 | PC-113 | Finn Berg
  (4 rows)
```

Now all four are there. Each join has its own kind: every ticket has a computer, so the first one can stay a plain `JOIN`.

**2. Who wrote to us from an unknown address?** The old tickets have an email address. Which ones don't belong to anybody in `people`?

```sql
SELECT old_tickets.id, old_tickets.email
FROM old_tickets
LEFT JOIN people ON old_tickets.email = people.email
WHERE people.id IS NULL AND note = 'Forgot password';
```

```text
  id | email
  ---+------------------------
   6 | finn.berg@example.org
   9 | grace.lopez@Example.org
  (2 rows)
```

Look closely: Finn's and Grace's real addresses end in `example.com`, and these end in `example.org`. Perhaps it's an old address. Perhaps somebody pretends to be them and wants a new password. A help desk should check that *before* it resets anything.

**3. The `WHERE` that spoils it.** All computers with Windows 11, and their low-priority tickets if they have any:

```sql
SELECT computers.name, tickets.id
FROM computers
LEFT JOIN tickets ON tickets.computer_id = computers.id
WHERE os = 'Windows 11' AND priority = 'low';
```

```text
  name   | id
  -------+---
  PC-102 | 16
  (1 row)
```

Where are the other two computers? Their ticket columns are `NULL`, and `NULL = 'low'` is never true, so `WHERE` throws them out again. A condition on the *second* table belongs to the `ON`, where it decides what is attached:

```sql
SELECT computers.name, tickets.id
FROM computers
LEFT JOIN tickets ON tickets.computer_id = computers.id AND priority = 'low'
WHERE os = 'Windows 11';
```

```text
  name   |   id
  -------+-----
  PC-101 | NULL
  PC-102 |   16
  PC-108 | NULL
  (3 rows)
```

**4. Now you.** PC-101 and PC-108 have no tickets, and PC-102 has four. How many rows does the last query give *without* the `AND priority = 'low'`?

<details><summary>Answer</summary>

```sql
SELECT computers.name, tickets.id
FROM computers
LEFT JOIN tickets ON tickets.computer_id = computers.id
WHERE os = 'Windows 11';
```

```text
  name   |   id
  -------+-----
  PC-101 | NULL
  PC-102 |    9
  PC-102 |   15
  PC-102 |   16
  PC-102 |   21
  PC-108 | NULL
  (6 rows)
```

Six: one half-empty row for each computer without tickets, and four for PC-102.

</details>

## Try it

Run these two, and compare the number of rows:

```powershell
py sql.py G5 "SELECT computers.name, people.name FROM computers JOIN people ON computers.owner_id = people.id"
py sql.py G5 "SELECT computers.name, people.name FROM computers LEFT JOIN people ON computers.owner_id = people.id"
```

## Your turn

Open each file in this folder. The task is at the top; replace every `FILLMEIN` (it can stand for one word or for several lines), and save.

1. [`1_all_computers.sql`](1_all_computers.sql)
2. [`2_no_computer.sql`](2_no_computer.sql)
3. [`3_tickets_per_computer.sql`](3_tickets_per_computer.sql)

See your results with `py sql.py G5` (or only the first one: `py sql.py G5 1`). When they look right, check them: `py check.py G5`.

The grader also tries your query on *other* data, so typing in the values you see won't work.

## Common errors
| You see | It means | Fix |
|---|---|---|
| computers without an owner are still missing | a plain `JOIN`, or the tables are the wrong way round | `FROM` the table you want to keep completely, then `LEFT JOIN` the other |
| a computer without tickets shows 1 | `COUNT(*)` counts the half-empty row | `COUNT(tickets.id)` |
| `wrong number of arguments to function COALESCE()` | it got only one value | give it two: the column, and what to show instead |

## Quick quiz

Close the lesson in your mind, and answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check: `py check.py G5`.

## Stop point
✅ Good place to stop, or carry on with [G6: cleaning up text](../G6_text/README.md).

## Optional challenge
Which *teams* have someone without a computer? Each team once. (Not graded.)

---
← [G4: joining tables](../G4_join/README.md) · Next: **[G6: cleaning up text →](../G6_text/README.md)**
