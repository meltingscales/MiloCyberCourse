# G7: Casts and dates

[README](../../../README.md) › [Courses](../../README.md) › [trackG](../README.md) › **G7: casts and dates**

**Time:** 40–60 min · **Before you start:** [G6: cleaning up text](../G6_text/README.md)

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From G6: how do you remove every `$` from a text?
   <details><summary>Answer</summary><code>REPLACE(x, '$', '')</code>: replace it with nothing.</details>
2. From G2: how do you sort with the biggest first?
   <details><summary>Answer</summary><code>ORDER BY column DESC</code></details>
3. From G3: which function adds up a column?
   <details><summary>Answer</summary><code>SUM</code>. It needs real numbers, which is what this lesson is about.</details>

## You will be able to
- explain why text and numbers sort differently
- turn text into numbers with `CAST`
- work out the time between two dates

## New words
- **[data type](../../course0-computerFoundations/GLOSSARY.md#data-type)**: what kind of value something is: whole number, decimal number, text.
- **[cast](../../course0-computerFoundations/GLOSSARY.md#cast)**: turn a value into another data type.

## The idea

**1. `'10'` and `10` aren't the same.** `'10'` is text; `10` is a number. Text is sorted character by character, like words in a dictionary, and `1` comes before `9`:

![Sorted as text: 10, 24, 9. Sorted as numbers: 9, 10, 24](text-vs-number.svg)

In words: as text, `10` comes before `9`, because the first characters are compared first and `1` is smaller than `9`. As numbers, `9` comes first.

`CAST` turns text into a number: `CAST('10' AS INTEGER)` gives the whole number 10, and `CAST('2.5' AS REAL)` gives the decimal number 2.5.

**2. Clean first, then cast.** SQLite doesn't complain about bad text. It reads as far as it can and stops, so `CAST('$50' AS REAL)` quietly gives `0.0`, and `CAST('1,250' AS REAL)` gives `1.0`. Wrong totals without any error!

```mermaid
flowchart LR
    A["'$1,250.00'<br>text"] -->|"REPLACE $ with nothing"| B["'1,250.00'<br>text"] -->|"REPLACE , with nothing"| C["'1250.00'<br>text"] -->|"CAST AS REAL"| D["1250.0<br>number"]
```

In words: remove the dollar sign, remove the comma, and only then turn the text into a number.

**3. Whole numbers stay whole.** `7 / 2` gives `3`, because both sides are whole numbers. Make one of them decimal to get `3.5`: `7 / 2.0`, or `CAST(x AS REAL) / 2`.
`ROUND(3.14159, 2)` gives `3.14`.

**4. Time between two dates.** `julianday('2026-11-02 08:00')` turns a date into a number of days. Subtract two of them and you get the days in between, with decimals. Times 24 gives hours:

```sql
SELECT (julianday('2026-11-02 14:00') - julianday('2026-11-02 08:00')) * 24;     -- 6.0 (about: round it)
```

This works because the dates are written as year-month-day. That style also sorts correctly as text; `02/11/2026` does neither.
(`julianday` is SQLite's own function. Other databases have the same idea under another name.)

## More examples

A few more, all optional. The ones without `FROM` only calculate. Try them with `py sql.py G7 "..."`.

**1. Text also spoils a `WHERE`.** Which different values of `hours` are more than 10?

```sql
SELECT DISTINCT hours
FROM old_tickets
WHERE hours > '10'
ORDER BY hours;
```

```text
  hours
  -----
  12
  24
  9
  (3 rows)
```

9 isn't more than 10, but the text `'9'` comes after the text `'10'`. With numbers on both sides, it's right:

```sql
SELECT DISTINCT hours
FROM old_tickets
WHERE CAST(hours AS REAL) > 10
ORDER BY hours;
```

```text
  hours
  -----
  12
  24
  (2 rows)
```

**2. A percentage of 0.** 3 of 8 laptops are encrypted. How many percent is that?

```sql
SELECT 3 / 8 * 100 AS first_try, 100 * 3 / 8 AS second_try, 100.0 * 3 / 8 AS third_try;
```

```text
  first_try | second_try | third_try
  ----------+------------+----------
          0 |         37 |      37.5
  (1 row)
```

SQL works from left to right. In the first try, `3 / 8` is already 0, and 0 times 100 stays 0. The second one loses its decimals at the end. With `100.0`, there's a decimal number from the start.

**3. How long is the license still valid?** The license of the antivirus program ends on 24 December 2026, and today is 1 December. The second column has the same date in another style:

```sql
SELECT julianday('2026-12-24') - julianday('2026-12-01') AS days_left,
       julianday('24/12/2026') AS other_style;
```

```text
  days_left | other_style
  ----------+------------
       23.0 |        NULL
  (1 row)
```

23 days: put it on somebody's list. `julianday` can't read the other style, and gives `NULL` instead of an error. So an empty column of days often means that the dates are written in the wrong way.

**4. Now you.** The text is `2.9 GB`. What do these two give?

```sql
SELECT CAST('2.9 GB' AS INTEGER) AS whole, ROUND(CAST('2.9 GB' AS REAL), 0) AS rounded;
```

<details><summary>Answer</summary>

```text
  whole | rounded
  ------+--------
      2 |     3.0
  (1 row)
```

`AS INTEGER` reads up to the dot, and cuts off the rest. It doesn't round. `ROUND` does, and gives a decimal number, so there's a `.0` behind it. Neither of them minds the `GB`: reading stops there.

</details>

## Try it

```powershell
py sql.py G7 "SELECT hours FROM old_tickets ORDER BY hours"
py sql.py G7 "SELECT cost, CAST(cost AS REAL) FROM old_tickets LIMIT 3"
```

In the first one, look where `9` ends up. In the second, every cost turns into `0.0`: that's the trap from part 2.
(If PowerShell gets in the way of a `$` in quotes, put the query in a file and run that: PowerShell uses `$` for its own variables.)

## Your turn

Open each file in this folder. The task is at the top; replace every `FILLMEIN` (it can stand for one word or for several lines), and save.

1. [`1_longest_first.sql`](1_longest_first.sql)
2. [`2_total_cost.sql`](2_total_cost.sql)
3. [`3_hours_open.sql`](3_hours_open.sql)

See your results with `py sql.py G7` (or only the first one: `py sql.py G7 1`). When they look right, check them: `py check.py G7`.

The grader also tries your query on *other* data, so typing in the values you see won't work.

## Common errors
| You see | It means | Fix |
|---|---|---|
| 9 comes before 24 in the list | sorted as text | sort by the `CAST` version |
| the total is 0.0, or far too low | a `$` or `,` stopped the `CAST` | two `REPLACE`s first |
| 0.5 where you expected 12 | the difference is in days | multiply by 24 |
| `SQL got confused at ")"` | the brackets don't match | count them: every `(` needs a `)` |

## Quick quiz

Close the lesson in your mind, and answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check: `py check.py G7`.

## Stop point
✅ Good place to stop, or carry on with [G8: project: the auto shop](../G8_auto_shop/README.md).

## Optional challenge
What does one hour of work cost on average, per ticket? (cost divided by hours, rounded to 2 decimals) (Not graded.)

---
← [G6: cleaning up text](../G6_text/README.md) · Next: **[G8: project: the auto shop →](../G8_auto_shop/README.md)**
