# 7l: The assessment

[README](../../../README.md) › [Courses](../../README.md) › [course7](../README.md) › **7l: the assessment**

**Time:** 50–80 min · **Before you start:** [7k: the project](../7k_project/README.md), and ideally a day or more after it

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 7k: how did the attacker get in, and which measure would have stopped them?
   <details><summary>Answer</summary>With a password from a false login page. MFA would have stopped them.</details>
2. From 7g: what does password spraying look like in a log?
   <details><summary>Answer</summary>One address, one failed login on each of many accounts, minutes apart.</details>
3. From 7c: what makes a password strong?
   <details><summary>Answer</summary>That it's long, chosen by chance, and used only once.</details>

## Why it matters
Bringing it all back, a while later and without looking, is what makes it stay. The result tells you which lessons to visit again.

## You will be able to
- use the whole course on new data
- know which lessons to look at again

## How it works

There's a case with new logs (11 questions), and 17 questions about everything from 7a to 7k. There's no time limit, and nothing to lose: a wrong answer only tells you what to reread.

* Use a spreadsheet and the terminal, as you would at work. Try it without the lessons first.
* There are **two versions**. Do version A: `case_a.txt` and `quiz_a.txt`. If a part doesn't work out, reread the lessons the grader names, and do version B of that part, a day later if you can.
* Each part counts as passed when either version is right, so you never have to do both.

```mermaid
flowchart LR
    A["version A"] --> Q{"right?"}
    Q -->|"yes"| D["part passed"]
    Q -->|"no"| R["reread the lessons<br>the grader names"] --> V["fix A, or do<br>version B"] --> Q
```

In words: do version A. If a part isn't right, reread the lessons that the grader names, then fix it or do version B of that part.

## Your turn

1. **The case:** look at [`logins-a.csv`](logins-a.csv) and [`hashes-a.txt`](hashes-a.txt), then answer [`case_a.txt`](case_a.txt). (For a retake: [`logins-b.csv`](logins-b.csv), [`hashes-b.txt`](hashes-b.txt) and [`case_b.txt`](case_b.txt).)
2. **The questions:** [`quiz_a.txt`](quiz_a.txt). (For a retake: [`quiz_b.txt`](quiz_b.txt).)

Save, then check: `py check.py 7l`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| the grader names a lesson | that part isn't right yet | reread that lesson's "The idea", then try again |
| the B files still say `FILLMEIN` | nothing is wrong | they're only for a retake |

## Explain it back
Which of these things could you do for a small company tomorrow?

<details><summary>One good answer</summary>There's no single right answer. Good ones: look at who can change which folder (7f), turn on MFA for the mail (7c), make an inventory (7i), or read a week of logins (7g).</details>

## Stop point
🎉 **That's course7.** You've done the work of a junior analyst: links, mails, logs, hashes, permissions, and a whole case. Time for a **mentor checkpoint**: show your report from 7k, and talk about what was hard.

## Optional challenge
Take one lesson of this course, and explain it to somebody in your family with an example from their own phone. (Not graded.)

---
← [7k: project: the wrong bank account](../7k_project/README.md) · Back to **[course7](../README.md)**
