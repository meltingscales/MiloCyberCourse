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

## More examples

Optional warm-ups, with other questions than your four tasks. Use `py sql.py G9 "..."`.

**1. An average of counts.** How many trips does a boat make? First count for each boat, then take the average of those counts. That's two steps, so it's a job for `WITH`:

```sql
WITH per_boat AS (
  SELECT boat_id, COUNT(*) AS trip_count
  FROM trips
  GROUP BY boat_id
)
SELECT MIN(trip_count), AVG(trip_count), MAX(trip_count)
FROM per_boat;
```

```text
  MIN(trip_count) | AVG(trip_count) | MAX(trip_count)
  ----------------+-----------------+----------------
                2 |             4.0 |               7
  (1 row)
```

If you're lost in a query like this, run the part between the brackets alone, and look at it.

**2. "What is one row now?"** Say it after every join:

| After | One row is | Rows |
|---|---|---|
| `FROM boats` | a boat | 6 |
| `JOIN trips ON trips.boat_id = boats.id` | a trip, with its boat | 24 |
| `JOIN catches ON catches.trip_id = trips.id` | one kind of fish on a trip | 55 |

In words: with each step, one row means something smaller. A `COUNT(*)` counts trips after the second step, and catches after the third.

**3. A harbor that grows.** How many boats does each harbor have?

```sql
SELECT harbor, COUNT(*) AS boats
FROM boats
JOIN trips ON trips.boat_id = boats.id
GROUP BY harbor
ORDER BY harbor;
```

```text
  harbor    | boats
  ----------+------
  Eastbay   |    10
  Northport |     6
  Skerry    |     8
  (3 rows)
```

There are only six boats in the whole table! After the join, one row is a trip, so these are the trips of each harbor. The question doesn't need `trips` at all:

```sql
SELECT harbor, COUNT(*) AS boats
FROM boats
GROUP BY harbor
ORDER BY harbor;
```

```text
  harbor    | boats
  ----------+------
  Eastbay   |     2
  Northport |     2
  Skerry    |     2
  (3 rows)
```

Join only the tables that the question needs.

**4. Now you.** On how many trips did a boat report four kinds of fish? Count them for each season. Start with the `per_trip` step from the page.

<details><summary>Answer</summary>

```sql
WITH per_trip AS (
  SELECT trip_id, COUNT(*) AS kinds
  FROM catches
  GROUP BY trip_id
)
SELECT season, COUNT(*) AS trips
FROM trips
JOIN per_trip ON per_trip.trip_id = trips.id
WHERE kinds = 4
GROUP BY season
ORDER BY season;
```

```text
  season | trips
  -------+------
  autumn |     1
  spring |     3
  summer |     1
  winter |     1
  (4 rows)
```

In the main query, one row is a trip again, so `COUNT(*)` counts trips. `kinds` was made by the step above, so an ordinary `WHERE` can use it.

</details>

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
