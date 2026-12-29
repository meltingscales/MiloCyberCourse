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

**4. A query finds something to look into. It doesn't prove who did it.** Perhaps someone was on a night shift with a broken keyboard. A good analyst says "this looks like a guessed password, because...", and then checks.

> Only look through logs that you're allowed to see: these practice ones, your own, or your employer's when it's your job.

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
