# G9: Project: fishery yields

[README](../../../README.md) › [Courses](../../README.md) › [trackG](../README.md) › **G9: project: fishery yields**

**Time:** 60–120 min · **Before you start:** [G8: the auto shop](../G8_auto_shop/README.md)

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From G8: a job used three parts, and you join `parts`. How many rows does that job get?
   <details><summary>Answer</summary>Three, one per part. That's fine for adding up the parts, but anything about the job itself is there three times.</details>
2. From G7: what does `CAST('1,250 kg' AS REAL)` give, and why?
   <details><summary>Answer</summary><code>1.0</code>: it reads until the first character that isn't part of a number, the comma.</details>
3. From G5: you want every species in the list, also one that nobody caught. Which join?
   <details><summary>Answer</summary><code>LEFT JOIN</code>, starting <code>FROM species</code>. <code>COALESCE</code> then turns the <code>NULL</code> into 0.</details>

## You will be able to
- split a hard question into two steps with `WITH`
- spot when a join makes a total too big
- say what missing reports do to your conclusions

## New words
- **[CTE (WITH)](../../course0-computerFoundations/GLOSSARY.md#cte-with)**: a named step at the start of a query, which the rest of the query can use like a table.

## The assignment

Six fishing boats share a **quota**: for each kind of fish, the number of kilos they may catch in a year. After each trip, a boat reports what it caught.
The harbor office asks: how much was caught, how close are we to the quota, which boat fishes best, and who didn't report?

```mermaid
erDiagram
    boats ||--o{ trips : "make"
    trips ||--o{ catches : "report"
    species ||--o{ catches : "are in"
    trips {
        int id PK
        int boat_id FK
        text season
        text departed
        text returned
    }
    catches {
        int id PK
        int trip_id FK
        int species_id FK
        text weight "like 1,250 kg"
    }
    species {
        int id PK
        text name
        int quota_kg
    }
```

In words: a boat makes trips. A trip reports one row in `catches` per species, with the weight typed in as text. Each species has a quota.

**1. The weights need cleaning.** This is G7 again: remove the comma, then cast. You can leave the `kg` where it is, because `CAST` stops there by itself.

**2. A join can make a total too big.** You need the hours of each trip and the kilos of each trip. But look what happens to the hours when you join `catches`:

![One trip of 10 hours joined with its 3 catches gives 3 rows, each with 10 hours. SUM of hours gives 30 instead of 10](fan-out.svg)

In words: the trip took 10 hours and has 3 catches. After the join there are 3 rows, and each says 10 hours. `SUM` of the hours gives 30, which is wrong.

This mistake gives no error, only a wrong number. So always ask: *what is one row now?*

**3. New: `WITH` splits a question into steps.** First make one row per trip, give that result a name, and then use it as if it were a table:

```sql
WITH per_trip AS (                       -- step 1: one row per trip
  SELECT trip_id, COUNT(*) AS kinds
  FROM catches
  GROUP BY trip_id
)
SELECT trips.id, season, kinds           -- step 2: use it like a table
FROM trips
JOIN per_trip ON per_trip.trip_id = trips.id;
```

```mermaid
flowchart LR
    C["catches<br>several rows per trip"] -->|"WITH: add up per trip"| P["per_trip<br>1 row per trip"]
    T["trips<br>1 row per trip"] --> J["JOIN<br>still 1 row per trip"]
    P --> J --> R["now SUM(hours)<br>is right"]
```

In words: `per_trip` has one row per trip, so joining it with `trips` doesn't repeat anything, and the hours are counted once.
The name `per_trip` only exists inside this query. Nothing is saved.

## Try it

```powershell
py sql.py G9 --tables
py sql.py G9 "SELECT trips.id, departed, weight FROM trips JOIN catches ON catches.trip_id = trips.id LIMIT 6"
```

In the second one, the same trip shows up on several rows. That's the trap from part 2, with your own eyes.

## Your turn

Open each file in this folder. The task is at the top; replace every `FILLMEIN` (it can stand for one word or for several lines), and save.

1. [`1_yields.sql`](1_yields.sql)
2. [`2_quota.sql`](2_quota.sql)
3. [`3_per_hour.sql`](3_per_hour.sql)
4. [`4_no_report.sql`](4_no_report.sql)

See your results with `py sql.py G9` (or only the first one: `py sql.py G9 1`). When they look right, check them: `py check.py G9`.

The grader also tries your query on *other* data, so typing in the values you see won't work.

## Common errors
| You see | It means | Fix |
|---|---|---|
| a yield of 1 or 2 kilos | the comma stopped the `CAST` | `REPLACE(weight, ',', '')` first |
| one species is missing from the quota list | nobody caught it, and a plain `JOIN` drops it | `FROM species LEFT JOIN catches ...` |
| the kilos per hour are much too low | the hours are counted once per catch | add up per trip first, in the `WITH` part |
| `SQL got confused at "SELECT"` | often a comma or bracket is missing around the `WITH` part | `WITH name AS ( ... )`, then the main `SELECT`, with one `;` at the very end |

## Quick quiz

Use your four results to answer the questions in [`quiz.txt`](quiz.txt). Save, then check: `py check.py G9`.

## Stop point
✅ Good place to stop, or carry on with [G10: project: the login audit](../G10_login_audit/README.md).

## Optional challenge
Write 5 sentences for the harbor office: how the quotas stand, what the missing reports mean for those numbers, and what you'd check next. Show it to your mentor. (Not graded.)

---
← [G8: project: the auto shop](../G8_auto_shop/README.md) · Next: **[G10: project: the login audit →](../G10_login_audit/README.md)**
