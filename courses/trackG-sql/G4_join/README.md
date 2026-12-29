# G4: Joining tables

[README](../../../README.md) › [Courses](../../README.md) › [trackG](../README.md) › **G4: joining tables**

**Time:** 45–60 min · **Before you start:** [G3: counting and grouping](../G3_group/README.md)

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From G3: what's the difference between `WHERE` and `HAVING`?
   <details><summary>Answer</summary><code>WHERE</code> filters rows before grouping; <code>HAVING</code> filters groups afterwards.</details>
2. From G1: which columns does the table `computers` have to say who uses the computer?
   <details><summary>Answer</summary>Only <code>owner_id</code>: a number. The name is in another table, and this lesson brings them together.</details>
3. From 0d: what is a PID for?
   <details><summary>Answer</summary>It's a number that points at exactly one process, even when names repeat. An <code>id</code> column does the same for rows.</details>

## You will be able to
- explain what keys are for
- combine two tables with `JOIN ... ON`
- go through three tables

## New words
- **[key](../../course0-computerFoundations/GLOSSARY.md#key)**: a column that identifies rows. A **primary key** is different for every row; a **foreign key** holds the primary key of a row in another table.
- **[JOIN](../../course0-computerFoundations/GLOSSARY.md#join)**: combine rows of two tables that belong together.

## The idea

**1. Tables point at each other with ids.** The table `computers` doesn't repeat its owner's name, team and email. It only stores `owner_id`, the `id` of a row in `people`.
If Dev Sato changes teams, that's *one* change in *one* place, not one per computer.

```mermaid
erDiagram
    people ||--o{ computers : "owns"
    computers ||--o{ tickets : "has"
    people {
        int id PK
        text name
        text team
    }
    computers {
        int id PK
        text name
        int owner_id FK
    }
    tickets {
        int id PK
        int computer_id FK
        text category
    }
```

In words: a person can own several computers, and a computer can have several tickets. The forked end of a line means "many", the end with two bars means "one". PK (primary key) marks the column that is different for every row.
FK (foreign key) marks a column that holds the id of a row in another table: `owner_id` points at `people.id`, and `computer_id` points at `computers.id`.

**2. `JOIN` follows that pointer.** `ON` says which columns must match:

```sql
SELECT computers.name, people.team
FROM computers
JOIN people ON computers.owner_id = people.id;
```

![Lines connect each computer's owner_id to the person with that id; the computer without an owner has no line and isn't in the result](join.svg)

In words: the database puts each computer next to the person whose `id` equals its `owner_id`. PC-102 has no owner, so it matches nobody and isn't in the result.

Both tables have a column called `name`, so you say which one you mean: `computers.name`. Read the dot as "from the table".

**3. A plain `JOIN` drops rows without a match.** That's often what you want, and sometimes a trap: "all our computers" would quietly miss the ones without an owner. G5 fixes that.

**4. Three tables: join twice.** Follow the arrows in the diagram, one `JOIN` per step. After that it's one big table, so `WHERE`, `GROUP BY` and `ORDER BY` work as before:

```sql
SELECT people.name, COUNT(*)
FROM tickets
JOIN computers ON tickets.computer_id = computers.id
JOIN people ON computers.owner_id = people.id
GROUP BY people.id;
```

## More examples

Optional: four more joins, for `py sql.py G4 "..."`.

**1. A join, and then a filter.** Which computers does the Support team use?

```sql
SELECT people.name, computers.name, os
FROM people
JOIN computers ON computers.owner_id = people.id
WHERE team = 'Support'
ORDER BY people.name;
```

```text
  name        | name   | os
  ------------+--------+-------------
  Chloe Lopez | PC-106 | Ubuntu 24.04
  Grace Lopez | PC-103 | Ubuntu 24.04
  Iris Novak  | PC-111 | Windows 10
  (3 rows)
```

`os` and `team` have no table's name in front. That's fine, because only one of the two tables has such a column. This time `people` comes after `FROM`; for a plain `JOIN` that makes no difference.

**2. Five rows aren't five people.** The same question for Finance:

```sql
SELECT people.name, computers.name
FROM people
JOIN computers ON computers.owner_id = people.id
WHERE team = 'Finance'
ORDER BY people.name, computers.name;
```

```text
  name         | name
  -------------+-------
  Elif Yilmaz  | PC-110
  Finn Berg    | PC-101
  Finn Berg    | PC-113
  Jonas Okafor | PC-107
  Liam Novak   | PC-105
  (5 rows)
```

Finn Berg has two computers, so he's there twice. And Finance has six people, but Omar and Priya have no computer, so they aren't there at all. If you count these rows, you count computers, not people.

**3. Whom do we call about the malware?** That takes all three tables:

```sql
SELECT tickets.id, computers.name, people.name
FROM tickets
JOIN computers ON tickets.computer_id = computers.id
JOIN people ON computers.owner_id = people.id
WHERE category = 'malware'
ORDER BY tickets.id;
```

```text
  id | name   | name
  ---+--------+-----------
   4 | PC-105 | Liam Novak
  20 | PC-113 | Finn Berg
  26 | PC-113 | Finn Berg
  (3 rows)
```

Looks complete. But there are **four** malware tickets: number 15 is about PC-102, which has no owner, so the second `JOIN` dropped it. Count before and after a join, and you notice such things.

**4. Now you.** There are 30 tickets and 13 computers, and every ticket has a computer. How many rows do you get when you join them? 13, 30, or 13 × 30 = 390?

<details><summary>Answer</summary>

```sql
SELECT COUNT(*)
FROM tickets
JOIN computers ON tickets.computer_id = computers.id;
```

```text
  COUNT(*)
  --------
        30
  (1 row)
```

30. Each ticket finds exactly one computer, so there's one row for each ticket. 390 is what you'd get without the `ON`.

</details>

## Try it

```powershell
py sql.py G4 "SELECT computers.name, people.team FROM computers JOIN people ON computers.owner_id = people.id"
```

Now leave out everything from `ON`, and look at the number of rows. Without `ON`, every computer is paired with every person: 13 × 12 = 156 rows of nonsense.
A result that's far too big usually means a missing or wrong `ON`.

## Your turn

Open each file in this folder. The task is at the top; replace every `FILLMEIN` (it can stand for one word or for several lines), and save.

1. [`1_owners.sql`](1_owners.sql)
2. [`2_ticket_computers.sql`](2_ticket_computers.sql)
3. [`3_team_hours.sql`](3_team_hours.sql)

See your results with `py sql.py G4` (or only the first one: `py sql.py G4 1`). When they look right, check them: `py check.py G4`.

The grader also tries your query on *other* data, so typing in the values you see won't work.

## Common errors
| You see | It means | Fix |
|---|---|---|
| `more than one table has a column called name` | SQL can't tell which `name` you mean | write `people.name` or `computers.name` |
| far too many rows | the `ON` is missing, or compares the wrong columns | match the foreign key with the other table's `id` |
| 0 rows, or strange pairs | `ON computers.id = people.id` compares two unrelated ids | `ON computers.owner_id = people.id` |

## Quick quiz

Close the lesson in your mind, and answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check: `py check.py G4`.

## Stop point
✅ Good place to stop, or carry on with [G5: finding what's missing](../G5_left_join/README.md).

## Optional challenge
Which person's computers cost the helpdesk the most hours? Show only the top one. (Not graded.)

---
← [G3: counting and grouping](../G3_group/README.md) · Next: **[G5: finding what's missing →](../G5_left_join/README.md)**
