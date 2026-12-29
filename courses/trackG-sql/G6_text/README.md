# G6: Cleaning up text

[README](../../../README.md) › [Courses](../../README.md) › [trackG](../README.md) › **G6: cleaning up text**

**Time:** 40–60 min · **Before you start:** [G5: finding what's missing](../G5_left_join/README.md)

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From G5: what does `COALESCE(x, 'none')` give when `x` is `NULL`?
   <details><summary>Answer</summary><code>none</code>: the first value that isn't <code>NULL</code>.</details>
2. From G3: what does `GROUP BY team` do with ' IT' and 'it'?
   <details><summary>Answer</summary>It makes two groups, because the texts are different. This lesson cleans them first.</details>
3. From 0b: which part of `report.final.docx` is the extension, and how did you find it?
   <details><summary>Answer</summary><code>.docx</code>: everything after the last dot. Cutting text at a certain character is what <code>INSTR</code> and <code>SUBSTR</code> do here.</details>

## You will be able to
- remove spaces and fix capitals
- search inside text with `LIKE`
- cut a piece out of a text

## New words
- **[string](../../course0-computerFoundations/GLOSSARY.md#string)**: a programmer's word for a piece of text.

## The idea

Data that people typed, or copied from a spreadsheet, is messy. The table `old_tickets` is like that. Look at it first: `py sql.py G6 "SELECT * FROM old_tickets"`.

**1. Functions that change text.**

| Function | Example | Gives |
|---|---|---|
| `TRIM(x)` | `TRIM('  IT ')` | `IT` (spaces around it are gone) |
| `UPPER(x)`, `LOWER(x)` | `UPPER('it')` | `IT` |
| `REPLACE(x, old, new)` | `REPLACE('PC_7', '_', '-')` | `PC-7` |
| `x \|\| y` | `'PC-' \|\| 7` | `PC-7` (glued together) |
| `LENGTH(x)` | `LENGTH('router')` | `6` |

You can put one inside the other. SQL works from the inside out:

```mermaid
flowchart LR
    A["'  sales '"] -->|"TRIM"| B["'sales'"] -->|"UPPER"| C["'SALES'"]
```

In words: `UPPER(TRIM('  sales '))` first removes the spaces, then makes the letters big. After that, every spelling of "sales" is the same text, so `GROUP BY` puts them in one group.

**2. `LIKE` searches with a pattern.** `%` stands for "any text, or nothing":

| Pattern | Finds |
|---|---|
| `LIKE 'Printer%'` | starts with Printer |
| `LIKE '%wifi'` | ends with wifi |
| `LIKE '%floor%'` | has floor anywhere |

In SQLite, `LIKE` ignores capitals: `'%wifi%'` also finds `WIFI`. (Some other databases don't.)

**3. Cutting out a piece.** `INSTR(text, '-')` gives the position of the first `-`. `SUBSTR(text, start)` gives everything from position `start` to the end:

![router-12: the dash is at position 7, so SUBSTR from position 8 gives 12](substr.svg)

In words: in `router-12` the dash is character number 7. `SUBSTR('router-12', 7 + 1)` starts one further and gives `12`.
So `SUBSTR(x, INSTR(x, '-') + 1)` means "everything after the dash", wherever the dash is.

## More examples

Optional. Two of these have no `FROM`: without a table, SQL just works out the values. Try them with `py sql.py G6 "..."`.

**1. Making a username.** The IT team turns "Ana Patel" into `ana.patel`, for every new person in the same way:

```sql
SELECT name, LOWER(REPLACE(name, ' ', '.')) AS username, 'Hello ' || name || '!' AS greeting
FROM people
WHERE team = 'IT';
```

```text
  name      | username  | greeting
  ----------+-----------+-----------------
  Ana Patel | ana.patel | Hello Ana Patel!
  Ben Berg  | ben.berg  | Hello Ben Berg!
  (2 rows)
```

The space in `'Hello '` is part of the text. Without it, you'd get `HelloAna Patel!`.

**2. No dash, no dot, no luck.** Everything after the dot in `os`:

```sql
SELECT DISTINCT os, INSTR(os, '.') AS dot, SUBSTR(os, INSTR(os, '.') + 1) AS after_dot
FROM computers
ORDER BY os;
```

```text
  os           | dot | after_dot
  -------------+-----+-----------
  Ubuntu 24.04 |  10 | 04
  Windows 10   |   0 | Windows 10
  Windows 11   |   0 | Windows 11
  (3 rows)
```

`Windows 10` has no dot, so `INSTR` gives 0. Then `SUBSTR` starts at 0 + 1, the first character, and gives the whole text back. It looks like an answer, and it isn't one. A `WHERE os LIKE '%.%'` keeps only the rows that have a dot.

**3. Is this address one of ours?** Real addresses end with `@example.com`. The `LIKE` gives 1 for yes and 0 for no:

```sql
SELECT 'kim@example.com.login.test' LIKE '%example.com%' AS has_it,
       'kim@example.com.login.test' LIKE '%@example.com' AS ends_with_it;
```

```text
  has_it | ends_with_it
  -------+-------------
       1 |            0
  (1 row)
```

The address belongs to `login.test`, and has our name in the middle to look familiar. With a `%` on both sides, it slips through. Ask for the end of the text, not for "somewhere in it".

**4. Now you.** What does this give? Count the characters.

```sql
SELECT LENGTH(TRIM('  two words ')) AS characters;
```

<details><summary>Answer</summary>

```text
  characters
  ----------
           9
  (1 row)
```

`TRIM` only removes the spaces *around* the text. The one between `two` and `words` stays, and it's a character too: 3 + 1 + 5.

</details>

## Try it

```powershell
py sql.py G6 "SELECT team, TRIM(team), LENGTH(team), LENGTH(TRIM(team)) FROM old_tickets LIMIT 5"
py sql.py G6 "SELECT name, SUBSTR(name, INSTR(name, '-') + 1) FROM computers LIMIT 3"
```

## Your turn

Open each file in this folder. The task is at the top; replace every `FILLMEIN` (it can stand for one word or for several lines), and save.

1. [`1_clean_teams.sql`](1_clean_teams.sql)
2. [`2_password_tickets.sql`](2_password_tickets.sql)
3. [`3_domains.sql`](3_domains.sql)

See your results with `py sql.py G6` (or only the first one: `py sql.py G6 1`). When they look right, check them: `py check.py G6`.

The grader also tries your query on *other* data, so typing in the values you see won't work.

## Common errors
| You see | It means | Fix |
|---|---|---|
| the same team is there twice | spaces or capitals still differ | `UPPER(TRIM(team))`, and group by the clean version |
| the result still has the `@` | `SUBSTR` starts *at* the `@` | start one later: `+ 1` |
| `LIKE` finds nothing | the `%` is missing: `LIKE 'password'` means exactly that | `LIKE '%password%'` |

## Quick quiz

Close the lesson in your mind, and answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check: `py check.py G6`.

## Stop point
✅ Good place to stop, or carry on with [G7: casts and dates](../G7_casts/README.md).

## Optional challenge
Show each email's user name only (the part before the `@`). `SUBSTR(x, 1, n)` gives the first `n` characters. (Not graded.)

---
← [G5: finding what's missing](../G5_left_join/README.md) · Next: **[G7: casts and dates →](../G7_casts/README.md)**
