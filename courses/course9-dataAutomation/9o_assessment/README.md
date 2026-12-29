# 9o: The assessment

[README](../../../README.md) › [Courses](../../README.md) › [course9](../README.md) › **9o: the assessment**

**Time:** 90–150 min, in one or two sessions · **Before you start:** all the lessons from [9a](../9a_apples/README.md) to [9n](../9n_monthly_report/README.md) (9k is optional), and ideally a day or more after the last one

**Ready?** Can you open one of your own programs from this course, and explain every line of one function? If not, do that first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 9n: which three parts does every alarm rule have?
   <details><summary>Answer</summary>What you count, for how long, and from which number on.</details>
2. From 9m: what's the difference between <code>replace(tzinfo=...)</code> and <code>astimezone(...)</code>?
   <details><summary>Answer</summary>replace only puts a zone on a time that has none. astimezone calculates the same moment in another zone.</details>
3. From 9j: what does a good cleaning function give back, if it can't know the right value?
   <details><summary>Answer</summary>None. A guess would look like a real value later.</details>
4. From 5x: what do you do before you write the first line of a bigger program?
   <details><summary>Answer</summary>A plan: which steps are there, and which function does each one?</details>

## Why it matters
A log that you've never seen, a question, and an empty function: that's how such a job looks in real life. Here you find out what already works without the lesson next to you.

## You will be able to
- write a small analysis from a description
- find guessed passwords in a log that's new to you
- know which lessons to look at again

## The idea

There are three parts: two programs to write, and 18 questions about the whole course, plus a few from earlier ones. There's no time limit, and nothing to lose: a wrong answer only tells you what to reread.

**The rules**
* Try it without the lessons first. Afterwards, looking something up is fine; that's what people do at work.
* Your own programs from 9a to 9n are allowed all the time. They're your toolbox now.

**Two versions.** Do the files that start with **`a`**, and `quiz_a.txt`. If something doesn't work out, reread the lessons that the grader names, and take the **`b`** version of that part, a day later if you can: another task, same ideas.
Each part counts as passed when either version is right, so you never have to do both.

```mermaid
flowchart LR
    A["version A"] --> Q{"right?"}
    Q -->|"yes"| D["part passed"]
    Q -->|"no"| R["reread the lessons<br>the grader names"] --> V["fix A, or do<br>version B"] --> Q
```

In words: do version A. If a part isn't right, reread the lessons that the grader names, then fix it or do version B of that part.

## Your turn

| | Version A | Version B (for a retake) |
|---|---|---|
| **1. Count and rank** | [`a1_firewall.py`](a1_firewall.py) with [`a1_firewall.csv`](a1_firewall.csv): who knocks at the firewall? | [`b1_printer.py`](b1_printer.py) with [`b1_printer.csv`](b1_printer.csv): who uses the printers? |
| **2. Read a log** | [`a2_guessed.py`](a2_guessed.py) with [`a2_logins.log`](a2_logins.log): which passwords were guessed? | [`b2_door.py`](b2_door.py) with [`b2_door.log`](b2_door.log): who tried the doors until one opened? |
| **3. The questions** | [`quiz_a.txt`](quiz_a.txt) | [`quiz_b.txt`](quiz_b.txt) |

The full task of each program is at the top of its file, with the output that you should get. Check from the main course folder: `py check.py 9o`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| "I don't know how to begin" | the task is still too big | write down the three steps in words, then only the first function |
| the numbers are right, but the order isn't | there's a tie | look at the key for `sorted` again (9b) |
| the times are one hour off | they're still in local time | bring them to UTC (9m) |
| your count goes on after a success | "in a row" means that a success starts at 0 again | set the count back in that case |
| the grader's data isn't in the file | it also tries your functions with other data | don't write numbers from the file into your code |
| the `b` files still say `FILLMEIN` | nothing is wrong | they're only for a retake |

If you've been at one part for more than 90 minutes, stop and ask your mentor; that's information, not failure.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

You get a log from a machine that you don't know. What do you do in the first ten minutes?

<details><summary>One good answer</summary>I look at it with my own eyes: how is a line built, which time zone does it use, are there broken lines? I keep the original as it is, and work with a copy. Then I write down one question that I want to answer, and only after that I write the first function: one line in, one dictionary out.</details>

## Stop point
🎉 **That's course9.** You came with "how do I print something?", and now your programs find break-ins. Show your mentor the report from 9n and one program from here.

From here, the [lettered tracks](../../README.md) are open: [trackG](../../trackG-sql/README.md) if you like tables, [trackF](../../trackF-powershell/README.md) if you like Windows, [trackC](../../README.md) if you like taking things apart.

## Optional challenge
Your program from part 2 counts per user. Change it so that it counts per address. Which attacks does it find now, and which ones does it lose? (Not graded.)

---
← [9n: project: the monthly security report](../9n_monthly_report/README.md) · Back to **[course9](../README.md)**
