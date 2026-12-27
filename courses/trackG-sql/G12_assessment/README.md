# G12: The assessment

[README](../../../README.md) › [Courses](../../README.md) › [trackG](../README.md) › **G12: the assessment**

**Time:** 60–120 min, in one or two sessions · **Before you start:** [G11: the patch inventory](../G11_patches/README.md), and ideally a day or more after it

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From G11: how do you find something that has no row anywhere?
   <details><summary>Answer</summary>Make the list of everything that should be there, <code>LEFT JOIN</code> what is there, and keep the rows with <code>NULL</code>.</details>
2. From G9: why can a `SUM` be too big after a join?
   <details><summary>Answer</summary>Rows repeat: a trip with three catches is there three times, and so are its hours.</details>
3. From G3: `WHERE` or `HAVING` for "only groups with more than 3 rows"?
   <details><summary>Answer</summary><code>HAVING</code>: the count exists only after grouping.</details>

## You will be able to
- show that you can choose the right SQL yourself, on a database you've never seen
- know which lessons to look at again

## How it works

This is the check at the end of trackG: 6 queries and 20 questions, about everything from G1 to G11, plus a few from course0 and course1.
There's no time limit and nothing to lose: a wrong answer only tells you what to reread.

**The rules**
* Try it without the lessons first. Looking something up is fine afterwards; that's what people do at work.
* The tasks don't say which tables or which commands you need. Choosing them is the test.
* The database is new: a small library.

```mermaid
erDiagram
    members ||--o{ loans : "borrow"
    books ||--o{ loans : "are lent in"
    members {
        int id PK
        text name
        text city
        text joined
    }
    loans {
        int id PK
        int book_id FK
        int member_id FK
        text borrowed
        text returned "NULL: not back yet"
    }
    books {
        int id PK
        text title
        text genre
        int pages
    }
    old_fines {
        int id PK
        text member "messy"
        text amount "messy"
        text note
    }
```

In words: members borrow books, and every time is one row in `loans`. `old_fines` isn't connected to the rest: it's an old spreadsheet, where everything is text.

**Two versions.** Do the files that start with **`a`** and `quiz_a.txt`. If something doesn't work out, reread the lesson the grader names, and take the **`b`** version of that part, a day later if you can: other questions, same ideas.
Each part counts as passed when either version is right, so you never have to do both.

```mermaid
flowchart LR
    A["version A"] --> Q{"right?"}
    Q -->|"yes"| D["part passed"]
    Q -->|"no"| R["reread the lesson<br>the grader names"] --> V["fix A, or do<br>version B"] --> Q
```

In words: do version A. If a part isn't right, reread the lesson that the grader names, then fix it or do version B of that part.

## Try it

```powershell
py sql.py G12 --tables
```

## Your turn

Open each file in this folder. The task is at the top; replace every `FILLMEIN` (it can stand for one word or for several lines), and save.

1. [`a1_long_books.sql`](a1_long_books.sql)
2. [`a2_big_genres.sql`](a2_big_genres.sql)
3. [`a3_loans_per_genre.sql`](a3_loans_per_genre.sql)
4. [`a4_never_borrowed.sql`](a4_never_borrowed.sql)
5. [`a5_fines_per_member.sql`](a5_fines_per_member.sql)
6. [`a6_reading_time.sql`](a6_reading_time.sql)

See your results with `py sql.py G12 a` (or only the first one: `py sql.py G12 a1`; version B: `py sql.py G12 b`). When they look right, check them: `py check.py G12`.

The grader also tries your query on *other* data, so typing in the values you see won't work.

## Common errors
| You see | It means | Fix |
|---|---|---|
| you don't know where to start | that's normal with a new database | one row per what? Which tables have those columns? Start with a small `SELECT`, and build up as in G8 |
| the grader names a lesson | that part isn't right yet | reread that lesson's "The idea", then try again |
| `b` files still say `FILLMEIN` | nothing is wrong | they're only for a retake |

## The questions

Answer the questions in [`quiz_a.txt`](quiz_a.txt) without looking back. (For a retake: [`quiz_b.txt`](quiz_b.txt).) Save, then check: `py check.py G12`.

## Stop point
🎉 **That's the whole SQL track.** Show your mentor one query you're proud of and one that was hard, and explain both line by line. Then talk about what to do next.

## Optional challenge
Think of a question *you'd* like to ask the library, and write the query for it. (Not graded.)

---
← [G11: project: the patch inventory](../G11_patches/README.md) · Back to **[trackG](../README.md)**
