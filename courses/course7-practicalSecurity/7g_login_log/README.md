# 7g: A week of logins

[README](../../../README.md) › [Courses](../../README.md) › [course7](../README.md) › **7g: a week of logins**

**Time:** 45–70 min · **Before you start:** [7f: who can open what?](../7f_permissions/README.md)

**Ready?** Can you find who, what, when and from where in a line of a log? If not, reread [3j](../../course3-securityFoundations/3j_logs/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 7f: many "access denied" lines for one account: what could that be?
   <details><summary>Answer</summary>Somebody is logged in and looking around in places where they shouldn't be.</details>
2. From 3j: which line is the most important one, after a row of failed logins?
   <details><summary>Answer</summary>The next one: did a login work?</details>
3. From 2b: how do you see that an address is from inside the office?
   <details><summary>Answer</summary>It's a private address, for example one that starts with 10.</details>

## Why it matters
In course3 you read a log of seventeen lines. This one has 248, a whole week, and most of it is noise. That's what the real job looks like: finding the few lines that matter.

## You will be able to
- count and filter a log with a spreadsheet or one command
- tell guessing, spraying, typos and broken programs apart
- decide what to do first

## New words
- **[password spraying](../../course0-computerFoundations/GLOSSARY.md#password-spraying)**: trying one password on many accounts.
- **[false alarm](../../course0-computerFoundations/GLOSSARY.md#false-alarm)**: something that looks like an attack, and isn't.

## The idea

> 🎫 **From Omar, the administrator:** "The server says there were a lot of failed logins last week. Is that bad?"

**1. Start with counting.** Nobody reads 248 lines from top to bottom. You ask questions: how many failed? Which accounts? From where? When? Every answer makes the pile smaller.

**2. Four patterns.** This is the same week as in your exercise. Every dot is a failed login, and every row is an account:

![A chart with one row for each account and the five days from left to right. Three kinds of dots: scattered single dots in the office rows, a long regular row for one account, a dense clump for another one, and one evening with a dot on nearly every account.](week.svg)

In words: the picture shows four different things. Single dots here and there. One long, perfectly regular row. One thick clump, with dozens of dots on top of each other. And one evening where nearly *every* account has a dot. (The names are left out: finding them is your job.)

| Pattern | How it looks | What it probably is |
|---|---|---|
| a few, spread out, then a good one | office address, in the morning | **typos** |
| exactly every hour, always the same account | office address, day and night | **a program with an old password**: a false alarm, but somebody has to repair it |
| many, seconds apart, one account | strange address | **guessing** (brute force) |
| one per account, minutes apart, many accounts | strange address | **spraying** |

The biggest number isn't the biggest problem. In this log, the account with the *most* failures is harmless.

**3. Why spraying is dangerous.** Accounts are often locked after five or ten wrong passwords. So attackers turn it around: one common password, like `Winter2026!`, on *every* account. Each account fails only once, and that looks like a typo. You only see it if you sort by **address** and not by account.

And with enough people, one of them has that password.

```mermaid
flowchart LR
    C["count per<br>account"] --> A["filter on addresses<br>from outside"] --> O{"a line with ok<br>from there?"}
    O -->|"yes"| X["that account is<br>probably stolen:<br>block it"]
    O -->|"no"| B["block the address,<br>keep watching"]
```

In words: count per account, then look at the addresses from outside. If one of them has a login that worked, treat that account as stolen. If not, block the address and keep an eye on it.

## More examples

Four short pieces of a made-up log from another office. Its own addresses start with `10.8.1.`, and the columns are the same as in the exercise. Skip them if you'd rather start with the real thing.

**1. Monday morning.**

```
2026-03-09 08:02:11,ines,failed,wrong password,10.8.1.14
2026-03-09 08:02:19,ines,failed,wrong password,10.8.1.14
2026-03-09 08:02:41,ines,ok,,10.8.1.14
```

Her own desk, a few seconds between the tries like a person who types, and then it works. A typo. Nothing to do.

**2. An address from outside, and it worked.**

```
2026-03-10 19:47:30,karl,ok,,192.0.2.77
```

Not an office address, in the evening. Stolen? Not enough to say so. There are no failures before it, and Karl is at a trade fair this week. Ask him: "Did you log in from your hotel at about a quarter to eight?" If yes: a false alarm. If no: block the account. One question to the right person is often faster than an hour in the log.

**3. The trap in counting.** You want Ines's failures and search for `ines`. You get 9 lines, and one of them is this:

```
2026-03-11 10:15:00,karl,failed,account locked: ask ines,10.8.1.20
```

Her name is in the *reason*, and the account is Karl's. Two of the other lines say `ok`. Search for `,ines,failed` with the commas, and you get only the right column, and only the failures.

**4. Now you.** What's your first idea, what speaks against it, and what do you check?

```
2026-03-12 08:00:03,ines,failed,password expired,10.8.1.14
2026-03-12 08:00:09,karl,failed,password expired,10.8.1.20
2026-03-12 08:01:15,nadia,failed,password expired,10.8.1.17
2026-03-12 08:01:52,omid,failed,password expired,10.8.1.11
```

<details><summary>Answer</summary>

First idea: spraying, because it's many accounts with one failure each. But every line comes from another address, and all of them are desks in the office. And the reason isn't "wrong password": it's "password expired", for everybody on the same morning. So it looks like a rule that ran out for all accounts at once, and people starting work at eight. Check when the passwords were last set, and help them choose new ones. The *reason* column told you more than the count.

</details>

## Try it

**With a spreadsheet.** Open [`logins.csv`](logins.csv) in Excel or LibreOffice. Click somewhere in the table and turn on the filter: `Ctrl+Shift+L`. Every column now has a small arrow. In the column **result**, choose only *failed*. At the bottom of the window you see how many lines are left. Sort or filter the other columns in the same way.

**With one command.** `Select-String` shows the lines that contain a text, and `.Count` counts them:

```powershell
cd courses\course7-practicalSecurity
Select-String "wrong password" 7g_login_log\logins.csv | Select-Object -First 5
(Select-String "wrong password" 7g_login_log\logins.csv).Count
(Select-String ",mia,failed" 7g_login_log\logins.csv).Count
```

The last one works because the account and the result stand next to each other in the file. (On a Mac or Linux: `grep -c ",mia,failed" 7g_login_log/logins.csv`.)

Close the spreadsheet without saving.

## Your turn

Work through [`logins.csv`](logins.csv), and answer the questions in [`answers.txt`](answers.txt). Save, and check from the main course folder: `py check.py 7g`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| "this account has the most failures, so that's the attack" | you stopped after the first count | look at the address and the rhythm |
| counting a few lines too many | the word you searched for is also in another column | search for more of the line, like `,mia,failed` |
| not finding the second attack | every account has only one line | filter on the address, not on the account |

## Explain it back
Why is one failed login on eight accounts worse than eight on one account?

<details><summary>One good answer</summary>If they come from the same address, somebody is trying one password on everybody. That stays below the limit that locks accounts, so no alarm goes off.</details>

## Stop point
✅ Good place to stop, or carry on with [7h: watching the network](../7h_dns_and_http/README.md).

## Optional challenge
Did [trackF](../../trackF-powershell/README.md)'s F5? Then let PowerShell do it: `Import-Csv 7g_login_log\logins.csv | Where-Object result -eq failed | Group-Object from | Sort-Object Count -Descending`. (Not graded.)

---
← [7f: who can open what?](../7f_permissions/README.md) · Next: **[7h: watching the network →](../7h_dns_and_http/README.md)**
