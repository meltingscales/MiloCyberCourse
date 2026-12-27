# G8: Project: the auto shop

[README](../../../README.md) › [Courses](../../README.md) › [trackG](../README.md) › **G8: project: the auto shop**

**Time:** 60–120 min · **Before you start:** [G7: casts and dates](../G7_casts/README.md)

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From G7: `julianday(b) - julianday(a)` gives 1.5. How many hours is that?
   <details><summary>Answer</summary>36: it's in days, so times 24.</details>
2. From G5: when do you need a `LEFT JOIN`?
   <details><summary>Answer</summary>When rows without a match must stay in the result.</details>
3. From G4: how do you know which columns to put after `ON`?
   <details><summary>Answer</summary>The foreign key of one table and the primary key of the other: <code>jobs.car_id = cars.id</code>.</details>

## You will be able to
- read a new database and find your way around
- combine joins, groups, dates and `NULL` in one query
- explain what the numbers do and don't say

## The assignment

You get a new database and a worried owner: *"Customers complain about waiting, and I don't know if we make any money."* Nothing in this project is new. You choose which tools to use.

```mermaid
erDiagram
    customers ||--o{ cars : "own"
    cars ||--o{ jobs : "come in for"
    mechanics ||--o{ jobs : "do"
    jobs ||--o{ parts : "use"
    jobs {
        int id PK
        int car_id FK
        int mechanic_id FK
        text kind
        text dropped_off
        text picked_up "NULL: still here"
        real hours
        real price
        text paid_on "NULL: not paid"
    }
    parts {
        int id PK
        int job_id FK
        text name
        real cost
    }
    mechanics {
        int id PK
        text name
        real hourly_cost
    }
```

In words: customers own cars, and a car comes in for jobs. Each job is done by one mechanic and uses zero, one or several parts.
A job has the time the car was dropped off and picked up, the hours of work, the price, and the day it was paid. `NULL` in `picked_up` means the car is still in the shop, and `NULL` in `paid_on` means nobody has paid yet.

**What is profit?** What's left of the price after the costs. For one brake job:

![Price 340 minus labor 3 hours at 35, 105, minus parts 85 and 120, leaves a profit of 30](profit.svg)

In words: the customer pays 340. Three hours of work at 35 an hour cost 105, and the parts cost 85 and 120. 340 − 105 − 205 leaves 30.

**How to tackle a big query.** Build it in small steps, and run it after every step:

1. Which tables do I need? Join them, `SELECT` a few columns, and look.
2. Keep the right rows (`WHERE`).
3. One row per what? That's your `GROUP BY`.
4. Add the calculation, then sort.

**One trap.** Joining `parts` gives a job with three parts three rows. `SUM(parts.cost)` is right, because each part is counted once.
But `SUM(jobs.hours)` would count the same hours three times, so in `2_profit.sql` use `jobs.hours` without `SUM`.

## Try it

```powershell
py sql.py G8 --tables
py sql.py G8 "SELECT kind, dropped_off, picked_up FROM jobs LIMIT 5"
```

## Your turn

Open each file in this folder. The task is at the top; replace every `FILLMEIN` (it can stand for one word or for several lines), and save.

1. [`1_wait_times.sql`](1_wait_times.sql)
2. [`2_profit.sql`](2_profit.sql)
3. [`3_busiest.sql`](3_busiest.sql)
4. [`4_unpaid.sql`](4_unpaid.sql)

See your results with `py sql.py G8` (or only the first one: `py sql.py G8 1`). When they look right, check them: `py check.py G8`.

The grader also tries your query on *other* data, so typing in the values you see won't work.

## Common errors
| You see | It means | Fix |
|---|---|---|
| jobs are missing from the profit list | a plain `JOIN` with `parts` drops jobs without parts | `LEFT JOIN parts`, and `COALESCE(SUM(parts.cost), 0)` |
| a profit is empty (`NULL`) | a number minus `NULL` is `NULL` | `COALESCE(..., 0)` around the sum |
| `more than one table has a column called name` | customers, mechanics and parts all have a `name` | write `customers.name` |
| the average wait is about 1 instead of about 20 | that's in days | times 24 |

## Quick quiz

Use your four results to answer the questions in [`quiz.txt`](quiz.txt). Save, then check: `py check.py G8`.

## Stop point
✅ Good place to stop, and a good moment to **show your mentor** your profit query and explain it line by line. Or carry on with [G9: project: fishery yields](../G9_fishery/README.md).

## Optional challenge
The owner wants a one-page answer. Write 5 sentences: what you found, the numbers behind it, and one thing you'd want to know before changing anything. Show it to your mentor. (Not graded.)

---
← [G7: casts and dates](../G7_casts/README.md) · Next: **[G9: project: fishery yields →](../G9_fishery/README.md)**
