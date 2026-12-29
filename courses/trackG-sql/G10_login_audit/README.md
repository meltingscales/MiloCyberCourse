# G10: Project: the login audit

[README](../../../README.md) › [Courses](../../README.md) › [trackG](../README.md) › **G10: project: the login audit**

**Time:** 60–120 min · **Before you start:** [G9: fishery yields](../G9_fishery/README.md)

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From G9: what does `WITH per_trip AS (...)` do?
   <details><summary>Answer</summary>It names the result of a step, so the rest of the query can use it like a table. Nothing is saved.</details>
2. From G6: how do you make sure that `A.Lopez` and `a.lopez` count as one username?
   <details><summary>Answer</summary>Make them the same first: <code>LOWER(username)</code>, also inside <code>GROUP BY</code>.</details>
3. From 0e: what can somebody do with an administrator account that a standard account can't?
   <details><summary>Answer</summary>Change things for everybody: install programs, turn security off, read other people's files. So a guessed administrator password is the worst one.</details>

## You will be able to
- find password guessing in a login table
- join a table with itself
- tell a suspicion from a proof

## New words
- **[brute-force attack](../../course0-computerFoundations/GLOSSARY.md#brute-force-attack)**: trying many passwords until one works.
- **[password spraying](../../course0-computerFoundations/GLOSSARY.md#password-spraying)**: trying one common password on many accounts.

## The assignment

You're the security person for a small company. The table `logins` has every attempt to log in during November, good and bad. Did anything strange happen?
All of it is made up, but the patterns are real: this is what security teams look for every day.

| Pattern | Looks like | Your query |
|---|---|---|
| **Guessing** (brute force) | many failures on one username | `1_most_failed.sql` |
| **Guessing that worked** | many failures, and then a success | `2_guessed.sql` |
| **A forgotten account** | a login by somebody who already left | `3_left.sql` |
| **Password spraying** | one address, one failure each on many usernames | `4_one_source.sql` |

**1. Not every failure is an attack.** People mistype their password. Compare these three:

```mermaid
flowchart TB
    A["2 failures, then ok<br>within a minute"] --> A2["a typo: normal"]
    B["6 failures<br>in 3 weeks"] --> B2["a clumsy typist: normal"]
    C["12 failures in half an hour,<br>then ok, at 2 a.m."] --> C2["guessed password?<br>investigate now"]
```

In words: a few failures and then a success is a typo, and failures spread over weeks are normal too. Many failures in a short time followed by a success is the one to worry about.
So `2_guessed.sql` has to look at the *time* between them.

**2. New: a table joined with itself.** You want to compare rows of `logins` with *other rows of `logins`*. Use the table twice, and give each copy its own name with `AS`:

```sql
FROM logins AS good
JOIN logins AS bad ON LOWER(bad.username) = LOWER(good.username)
```

![The successful login is linked to each failed login of the same username in the hour before it; an older failure is not linked](self-join.svg)

In words: for each successful login (`good`), the join finds the failed logins (`bad`) of the same username. The conditions in `WHERE` keep only the failures in the hour before.
Then `COUNT(*)` per good login says how many there were.

**3. Counting different values.** `COUNT(DISTINCT source)` counts each value once: how many *different* addresses, not how many rows.
And `SUBSTR` from G6 can take a third value: how many characters you want. `SUBSTR(logged_at, 12, 5)` starts at character 12 and takes 5, so `2026-11-02 08:51` becomes `08:51`.

**4. A query finds something to look into. It doesn't prove who did it.** Perhaps someone was on a night shift with a broken keyboard. A good analyst says "this looks like a guessed password, because...", and then checks.

> Only look through logs that you're allowed to see: these practice ones, your own, or your employer's when it's your job.

## More examples

Optional: a warm-up on the same tables, and a bit of judging. Use `py sql.py G10 "..."`.

**1. A story in three lines.** All logins with the username `o.novak` on one morning:

```sql
SELECT SUBSTR(logged_at, 12, 5) AS time, source, result
FROM logins
WHERE LOWER(username) = 'o.novak' AND logged_at LIKE '2026-11-09%'
ORDER BY logged_at;
```

```text
  time  | source    | result
  ------+-----------+-------
  09:23 | 10.0.0.27 | failed
  09:25 | 10.0.0.27 | failed
  09:27 | 10.0.0.27 | ok
  (3 rows)
```

Two failures, then it works, all from the same address inside the company, within four minutes, at the start of a working day. That looks like somebody who isn't quite awake yet. (`LIKE '2026-11-09%'` is G6: the text starts with that day.)

**2. Office hours?** At which hours of the day does somebody log in from one computer?

```sql
SELECT COUNT(*) AS attempts,
       COUNT(DISTINCT SUBSTR(logged_at, 12, 2)) AS different_hours,
       MIN(SUBSTR(logged_at, 12, 2)) AS first_hour,
       MAX(SUBSTR(logged_at, 12, 2)) AS last_hour
FROM logins
WHERE source = '10.0.0.24';
```

```text
  attempts | different_hours | first_hour | last_hour
  ---------+-----------------+------------+----------
         8 |               4 | 08         | 16
  (1 row)
```

Two characters from position 12 on are the hour. `COUNT(*)` counts all 8 rows, and `COUNT(DISTINCT ...)` counts each hour once, however often somebody tried in it. Never before 8, never after 5 in the afternoon: this computer looks normal.

**3. A row that meets itself.** People with the same last name sometimes get each other's mail. Who are they? Compare the table `staff` with itself:

```sql
SELECT one.name, two.name
FROM staff AS one
JOIN staff AS two ON SUBSTR(one.name, INSTR(one.name, ' ') + 1) = SUBSTR(two.name, INSTR(two.name, ' ') + 1)
WHERE one.id < two.id
ORDER BY one.id, two.id;
```

```text
  name       | name
  -----------+-----------
  Finn Novak | Omar Novak
  Chloe Kim  | Kira Kim
  Chloe Kim  | Elif Kim
  Kira Kim   | Elif Kim
  Ana Lopez  | Noor Lopez
  (5 rows)
```

The last condition does a lot. Without it, there are 20 rows: everybody is also paired with themselves (Finn Novak with Finn Novak), and each real pair is there twice, once in each order.

**4. Now you.** Three short stories from another company, made up. Which one would you look at first?

| | What the log says |
|---|---|
| A | `t.moss`: 9 failures in 2 minutes at 14:10, from a computer inside the office. No success afterwards. |
| B | `j.ward`: one login at 03:12, right at the first try, from an address abroad that nobody has used before. |
| C | `backup`: one failure every night at 02:00, for a week. |

<details><summary>Answer</summary>

B. There's no failure at all, so a query that counts failures never finds it. But somebody who already *has* the password doesn't need to guess. Perhaps `j.ward` is on holiday: ask, today, by phone.

A comes next: ask at the desk of that computer. It may be a forgotten password, but it's fast. C is probably a program with an old password. It has to be repaired (is there a backup at all?), but it isn't an attack at first sight.

These are good guesses, not proof. Another order can be right if you know more about the company.

</details>

## Try it

```powershell
py sql.py G10 --tables
py sql.py G10 "SELECT * FROM logins WHERE source = '203.0.113.77'"
```

Read the second result from top to bottom, like a story. What happened there?

## Your turn

Open each file in this folder. The task is at the top; replace every `FILLMEIN` (it can stand for one word or for several lines), and save.

1. [`1_most_failed.sql`](1_most_failed.sql)
2. [`2_guessed.sql`](2_guessed.sql)
3. [`3_left.sql`](3_left.sql)
4. [`4_one_source.sql`](4_one_source.sql)

See your results with `py sql.py G10` (or only the first one: `py sql.py G10 1`). When they look right, check them: `py check.py G10`.

The grader also tries your query on *other* data, so typing in the values you see won't work.

## Common errors
| You see | It means | Fix |
|---|---|---|
| the same username is there twice | `A.Lopez` and `a.lopez` are different texts | `LOWER(username)`, and group by that |
| `2_guessed.sql` finds too many logins | failures from days earlier are counted too | the difference in days `* 24` must be less than 1 hour |
| `3_left.sql` finds nothing | `A.Lopez` in the log doesn't match `a.lopez` in `accounts` | `LOWER(logins.username) = accounts.username` |
| `4_one_source.sql` lists too many addresses | `COUNT(*)` counts failures, not usernames | `COUNT(DISTINCT LOWER(username))` |

## Quick quiz

Use your four results to answer the questions in [`quiz.txt`](quiz.txt). Save, then check: `py check.py G10`.

## Stop point
✅ Good place to stop, or carry on with [G11: project: the patch inventory](../G11_patches/README.md).

## Optional challenge
Write an incident note of 5 sentences: what happened, when, how you know, what you're not sure about, and what should happen now. Show it to your mentor. (PowerShell's [F6](../../trackF-powershell/F6_logs/README.md) hunts for the same thing in a text log.) (Not graded.)

---
← [G9: project: fishery yields](../G9_fishery/README.md) · Next: **[G11: project: the patch inventory →](../G11_patches/README.md)**
